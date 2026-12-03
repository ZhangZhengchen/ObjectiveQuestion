FORMATS=['single_choice','multiple_select','matching','ranking','ordering','true_false_matrix','missing_component','structured_completion','constrained_blank']

def validate(item):
    errors=[];warnings=[]
    if item.get('abstain'):return {'structural_pass':False,'errors':['abstained'],'warnings':[item.get('reason','')],'semantic_validity':'not established'}
    for k in ['question','targeted_judgment','response_format','candidate_options','answer_key','explanation','scoring']:
        if k not in item:errors.append('missing '+k)
    f=item.get('response_format');options=item.get('candidate_options',[]);ids=[o.get('id') for o in options if isinstance(o,dict)]
    if f not in FORMATS:errors.append('unsupported format')
    if len(ids)!=len(set(ids)) or any(not x for x in ids):errors.append('invalid/duplicate option IDs')
    if any(not str(o.get('text','')).strip() for o in options if isinstance(o,dict)):errors.append('empty candidate text')
    key=item.get('answer_key');s=item.get('scoring',{})
    if f in ['single_choice','missing_component'] and key not in ids:errors.append('key outside candidates')
    if f=='multiple_select' and (not isinstance(key,list) or not key or len(key)!=len(set(key)) or not set(key)<=set(ids)):errors.append('invalid selection set')
    if f=='matching':
        if not isinstance(key,dict) or not key or set(key)!=set(s.get('response_ids',[])) or not set(key.values())<=set(ids):errors.append('invalid matching domains')
        if 'reuse_allowed' not in s:errors.append('matching reuse policy missing')
        elif not s['reuse_allowed'] and isinstance(key,dict) and len(set(key.values()))!=len(key):errors.append('matching reuse conflicts with key')
        if 'response_rows' in item and (set(r.get('id') for r in item['response_rows'])!=set(s.get('response_ids',[])) or any(not r.get('text','').strip() for r in item['response_rows'])):errors.append('matching rows not fully defined')
    if f=='true_false_matrix' and (not isinstance(key,dict) or set(key)!=set(ids) or any(type(v)!=bool for v in key.values())):errors.append('invalid TF key')
    if f=='ordering':
        orders=s.get('accepted_orders',[])
        if not orders or key not in orders or any(not isinstance(o,list) or len(o)!=len(ids) or set(o)!=set(ids) for o in orders):errors.append('invalid accepted orders')
    if f=='ranking':
        try:flat=[i for g in key for i in g];valid=all(isinstance(g,list) and g for g in key) and len(flat)==len(ids) and len(set(flat))==len(flat) and set(flat)==set(ids)
        except (TypeError,ValueError):valid=False
        if not valid or not s.get('direction') or not s.get('tie_policy'):errors.append('invalid ranking groups/policy')
        if valid:
            group={v:i for i,g in enumerate(key) for v in g}
            for order in s.get('accepted_orders',[]):
                if len(order)!=len(ids) or set(order)!=set(ids) or [group[v] for v in order]!=sorted(group[v] for v in order):errors.append('ranking accepted_orders contradict tie groups');break
    if f in ['constrained_blank','structured_completion']:
        if not isinstance(key,dict) or not key or set(key)!=set(s.get('fields',[])) or any(not isinstance(v,list) or not v or any(not isinstance(a,str) or not a.strip() for a in v) for v in (key or {}).values()):errors.append('invalid completion key')
    if s.get('partial_credit') is True and not s.get('partial_credit_rule'):errors.append('partial credit requested without deterministic rule')
    lengths=[len(o.get('text','')) for o in options if isinstance(o,dict)]
    if lengths and min(lengths)>0 and max(lengths)/min(lengths)>3:warnings.append('candidate length imbalance; review semantics')
    return {'structural_pass':not errors,'errors':errors,'warnings':warnings,'semantic_validity':'not established by code'}
