"""Bounded, opt-in replication of frozen AI authoring requests. No retries or scoring."""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
from pathlib import Path
import threading
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent
OLD = ROOT / 'workspaces/relation_study_20261028'
OUT = ROOT / 'workspaces/repeated_generation_20261202'
STOP = threading.Event()

def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def plan():
    targets = load(OLD / 'experiments/best7_20261028/frozen_inputs.json')['outcomes']
    jobs = []
    for i, target in enumerate(targets, 1):
        for method in ['workflow', 'baseline']:
            source = (OLD / 'calls' / f'best7_20261028_Q{i:02d}' / 'request.json'
                      if method == 'workflow' else OLD / 'experiments/minimal_target_only_20261029/calls' / f'Q{i:02d}' / 'request.json')
            body = load(source)
            assert body['model'] == 'gpt-6.1-sol' and body['max_completion_tokens'] == 4000
            for repetition in range(1, 4):
                jobs.append(dict(id=f'AI{i:02d}-{method}-R{repetition}', target_index=i,
                    outcome_en=target['target_en'], outcome_zh=target['target_zh'],
                    method=method, repetition=repetition, body=body,
                    original_request_sha256=hashlib.sha256(source.read_bytes()).hexdigest()))
    assert len(jobs) == 42
    manifest = dict(created='2026-12-02', maximum_calls=42, automatic_retries=0,
        maximum_output_tokens=168000, model='gpt-6.1-sol', reasoning_effort='low',
        notice_estimated_usd=[1, 3], pricing_basis_usd_per_million=dict(input=2, output=10),
        purpose='Post-acceptance exploratory first-output examples; not part of the original expert study.',
        jobs=[{k:v for k,v in j.items() if k!='body'} for j in jobs])
    p=OUT/'protocol.json'
    if p.exists() and load(p)!=manifest:
        raise ValueError('Frozen protocol differs; refusing overwrite')
    save(p,manifest)
    return jobs

def one(job):
    directory = OUT/'calls'/job['id']
    if (directory/'request.json').exists():
        return job['id'] + ': already attempted, skipped'
    if STOP.is_set():
        return job['id'] + ': unstarted after provider failure'
    key=os.getenv('OPENAI_API_KEY') or os.getenv('STE_API_KEY')
    if not key:
        STOP.set()
        raise ValueError('Credential unavailable')
    save(directory/'request.json',job['body'])
    save(directory/'provenance.json',{k:v for k,v in job.items() if k!='body'})
    endpoint=os.getenv('OPENAI_BASE_URL','https://api.openai.com/v1').rstrip('/')+'/chat/completions'
    req=urllib.request.Request(endpoint,data=json.dumps(job['body'],ensure_ascii=False).encode(),
        headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    start=time.perf_counter()
    try:
        with urllib.request.urlopen(req,timeout=240) as response:
            result=json.load(response)
        save(directory/'response.json',result)
        first=result['choices'][0]
        content=first['message'].get('content') or ''
        (directory/'output.txt').write_text(content,encoding='utf-8')
        save(directory/'meta.json',dict(response_id=result.get('id'),model=result.get('model'),
            usage=result.get('usage'),finish_reason=first.get('finish_reason'),
            seconds=round(time.perf_counter()-start,3),
            generated_at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
        return job['id']+': '+str(first.get('finish_reason'))
    except Exception as exc:
        STOP.set()
        save(directory/'failure.json',dict(type=type(exc).__name__,http_status=getattr(exc,'code',None),retry=False))
        return job['id']+': failed; provider batch stopped (no retry)'

def summary():
    records=[]; seen=set(); totals=dict(prompt_tokens=0,completion_tokens=0,total_tokens=0)
    for directory in sorted((OUT/'calls').glob('*')):
        if (directory/'meta.json').exists():
            m=load(directory/'meta.json');rid=m['response_id']
            if not rid or rid in seen:
                raise ValueError('Missing or duplicate response ID')
            seen.add(rid)
            for k in totals:totals[k]+=(m.get('usage') or {}).get(k,0)
            records.append(dict(id=directory.name,status=m['finish_reason'],response_id=rid))
        else:records.append(dict(id=directory.name,status='failed_or_unfinished'))
    result=dict(attempts=len(records),responses=len(seen),usage=totals,records=records,
        estimated_standard_price_usd=round((totals['prompt_tokens']*2+totals['completion_tokens']*10)/1000000,6),
        cost_note='Uncached standard-price estimate, not an invoice; actual account billing is not verified.')
    save(OUT/'usage_summary.json',result)
    print(json.dumps({k:v for k,v in result.items() if k!='records'}),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--execute',action='store_true')
    parser.add_argument('--source-workspace',type=Path,default=OLD)
    parser.add_argument('--output',type=Path,default=OUT)
    args=parser.parse_args()
    OLD=args.source_workspace.resolve();OUT=args.output.resolve()
    jobs=plan()
    if args.execute:
        # Start one case first; a rejected endpoint must not trigger the entire batch.
        print(one(jobs[0]),flush=True)
        if not STOP.is_set():
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                for result in pool.map(one,jobs[1:]):print(result,flush=True)
    summary()
