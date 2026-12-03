"""Original typed answer conversion; no semantic repair or prompt modification."""

def convert(x):
    a=x['answer'];f=x['response_format'];s=dict(x['scoring'])
    if f in ['single_choice','missing_component']:key=a['selected_ids'][0] if len(a['selected_ids'])==1 else a['selected_ids']
    elif f=='multiple_select':key=a['selected_ids']
    elif f=='ranking':key=[g['ids'] for g in a['rank_groups']]
    elif f=='ordering':key=a['rank_groups'][0]['ids'] if a['rank_groups'] else []
    elif f=='matching':key={v['row_id']:v['candidate_id'] for v in a['mappings']};s['response_ids']=[r['id'] for r in x['response_rows']]
    elif f=='true_false_matrix':key={v['id']:v['value'] for v in a['truth_values']}
    else:key={v['field_id']:v['accepted_strings'] for v in a['completions']};s['fields']=list(key)
    s['accepted_orders']=[o['ids'] for o in s['accepted_orders']]
    return {**{k:v for k,v in x.items() if k!='answer'},'answer_key':key,'scoring':s,'serialization_version':'v2','normalisation_record':'Typed answer fields converted to runtime representation, no answer inference.'}
