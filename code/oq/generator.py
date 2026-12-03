"""Original request construction, with explicit execution and no automatic retries."""
import json
import os
from pathlib import Path
import time
import urllib.request

from .contracts import convert
from .validation import validate

PROTOCOL=Path(__file__).resolve().parents[2]/'prompt-protocol.json'

def prepare_request(payload,method,protocol=None):
    """Mirror the saved AI workflow and target-only study request bodies."""
    protocol=protocol or json.loads(PROTOCOL.read_text(encoding='utf-8'))
    outcome=payload.get('approved_learning_outcome',{})
    if not outcome.get('target_en','').strip():
        raise ValueError('approved_learning_outcome.target_en is required')
    body=dict(protocol['model_settings'])
    if method=='baseline':
        prompt='Assessment target: '+outcome['target_en']+'\n\nPlease generate one objective question for this assessment target.'
        body['messages']=[dict(role='user',content=prompt)]
    elif method=='workflow':
        for key in ['learner_level','course_sources']:
            if not payload.get(key):raise ValueError(key+' is required for the workflow')
        if not outcome.get('relations'):raise ValueError('Course-grounded relations are required for the workflow')
        spec=protocol['generation']['workflow_ai']
        supplied={key:payload[key] for key in spec['user_payload_fields']}
        body['messages']=[dict(role='system',content=spec['system_prompt']),
            dict(role='user',content=json.dumps(supplied,ensure_ascii=False))]
        body['response_format']=spec['response_format']
    else:raise ValueError('Unknown method: '+str(method))
    return body

def check_output(result):
    if result['choices'][0]['finish_reason']!='stop':
        return dict(structural_pass=False,errors=['Incomplete first output retained'],semantic_validity='not established')
    try:
        item=json.loads(result['choices'][0]['message']['content'])['item']
        checks=validate(convert(item))
        words=len(' '.join([item['question']]+[x['text'] for x in item['candidate_options']+item['response_rows']]).split())
        checks['english_words']=words
        if words>160:checks['errors'].append('English learner text exceeds the 160-word study cap')
        count=len(item['candidate_options']);fmt=item['response_format']
        if fmt=='single_choice' and count!=4:checks['errors'].append('Single choice requires four options')
        if fmt=='multiple_select' and not (3<=count<=5 and 2<=len(item['answer']['selected_ids'])<count):checks['errors'].append('Multiple-select option/key bounds')
        if fmt=='matching' and not (2<=len(item['response_rows'])<=4 and 3<=count<=5):checks['errors'].append('Matching row/choice bounds')
        if fmt=='true_false_matrix' and not 2<=count<=4:checks['errors'].append('True/false statement bounds')
        if fmt=='ordering' and not 3<=count<=5:checks['errors'].append('Ordering step bounds')
        checks['structural_pass']=not checks['errors']
        return checks
    except (KeyError,TypeError,ValueError,IndexError) as exc:
        return dict(structural_pass=False,errors=['Cannot parse structured output: '+type(exc).__name__],semantic_validity='not established')

def save(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')

def run(payload,methods,output,execute=False):
    """At most one request per selected method. No retry, regeneration or scoring."""
    requests={method:prepare_request(payload,method) for method in methods}
    if execute and not (os.getenv('OPENAI_API_KEY') or os.getenv('STE_API_KEY')):
        raise ValueError('Set OPENAI_API_KEY or STE_API_KEY in the environment')
    output=Path(output)
    if any((output/m/'request.json').exists() for m in methods):
        raise ValueError('Output already contains requests; choose a fresh directory to avoid overwriting an attempt')
    for method,body in requests.items():
        folder=output/method;folder.mkdir(parents=True,exist_ok=True)
        save(folder/'request.json',body)
        if not execute:
            print(method+': request exported; no API call')
            continue
        endpoint=os.getenv('OPENAI_BASE_URL','https://api.openai.com/v1').rstrip('/')+'/chat/completions'
        key=os.getenv('OPENAI_API_KEY') or os.getenv('STE_API_KEY')
        req=urllib.request.Request(endpoint,data=json.dumps(body,ensure_ascii=False).encode(),
            headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
        start=time.perf_counter()
        try:
            with urllib.request.urlopen(req,timeout=240) as response:result=json.load(response)
        except Exception as exc:
            save(folder/'failure.json',dict(type=type(exc).__name__,http_status=getattr(exc,'code',None),automatic_retry=False))
            raise RuntimeError(method+': request failed; no retry and no further methods executed') from None
        save(folder/'response.json',result)
        first=result['choices'][0]
        (folder/'output.txt').write_text(first['message'].get('content') or '',encoding='utf-8')
        save(folder/'usage.json',dict(response_id=result.get('id'),model=result.get('model'),
            usage=result.get('usage'),finish_reason=first['finish_reason'],elapsed_seconds=round(time.perf_counter()-start,3)))
        if method=='workflow':save(folder/'structural_checks.json',check_output(result))
        print(method+': first output retained ('+str(first['finish_reason'])+')')
