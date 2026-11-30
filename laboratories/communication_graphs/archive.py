"""Canonical synthetic snapshot and checked witness DAG; no access-control claim."""
import json
from hashlib import sha256


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')


def digest(x):
    return sha256(canonical(x)).hexdigest()


def checked_id(x):
    if type(x) is not str or not x:
        raise ValueError('expected nonempty string ID')
    return x


def snapshot(sectors, records, layer, window, unit):
    for x in (layer, window, unit): checked_id(x)
    vertices = [[checked_id(v), checked_id(s)] for v,s in sorted(sectors.items())]
    rows = []
    seen = set()
    for rid,u,v,w in records:
        checked_id(rid)
        if rid in seen or u not in sectors or v not in sectors or type(w) is not int or w < 0:
            raise ValueError('invalid original edge')
        seen.add(rid); rows.append([rid,u,v,w])
    body = dict(version=1, layer=layer, window=window, unit=unit, vertices=vertices, records=sorted(rows))
    return dict(snapshot=digest(body), body=body)


def validate_snapshot(s):
    b=s['body']
    if type(b['version']) is not int or b['version'] != 1: raise ValueError('version')
    if len(dict(b['vertices'])) != len(b['vertices']): raise ValueError('duplicate vertex')
    expected=snapshot(dict(b['vertices']),b['records'],b['layer'],b['window'],b['unit'])
    if canonical(expected)!=canonical(s): raise ValueError('snapshot integrity')
    return b


def bundle(s, reduced):
    b=validate_snapshot(s)
    nodes=[]; index={}; arcs=[]
    def intern(node):
        key=tuple(node)
        if key not in index: index[key]=len(nodes); nodes.append(node)
        return index[key]
    for u,row in sorted(reduced.items()):
        for v,(w,ids) in sorted(row.items()):
            refs=[intern(['edge',rid]) for rid in ids]
            if not refs: raise ValueError('empty witness')
            while len(refs)>1:
                refs=[intern(['join',refs[i],refs[i+1]]) if i+1<len(refs) else refs[i] for i in range(0,len(refs),2)]
            arcs.append([u,v,w,refs[0]])
    payload=dict(snapshot=s, retained=sorted(reduced), nodes=nodes, arcs=arcs)
    result=dict(payload=payload, checksum=digest(payload))
    verify(result)
    return canonical(result)


def verify(x):
    p=x['payload']; b=validate_snapshot(p['snapshot'])
    if digest(p)!=x['checksum']: raise ValueError('bundle integrity')
    known=dict(b['vertices']); keep=set(p['retained'])
    if len(keep)!=len(p['retained']) or not keep<=known.keys(): raise ValueError('retained IDs')
    rows={r:(u,v,w) for r,u,v,w in b['records']}
    summaries=[]
    for i,node in enumerate(p['nodes']):
        if len(node)==2 and node[0]=='edge' and node[1] in rows:
            u,v,w=rows[node[1]]; summaries.append((u,v,w,frozenset()))
        elif len(node)==3 and node[0]=='join' and all(type(j) is int and 0<=j<i for j in node[1:]):
            u,h,w,a=summaries[node[1]]; h2,v,z,c=summaries[node[2]]
            if h!=h2: raise ValueError('discontinuous witness')
            summaries.append((u,v,w+z,a|c|{h}))
        else: raise ValueError('invalid DAG node')
    seen=set()
    for u,v,w,j in p['arcs']:
        if u not in keep or v not in keep or u==v or (u,v) in seen or type(w) is not int or w<0 or type(j) is not int or not 0<=j<len(summaries): raise ValueError('invalid reduced arc')
        seen.add((u,v)); a,c,z,interior=summaries[j]
        if (u,v,w)!=(a,c,z) or interior&keep: raise ValueError('invalid witness summary')
    return p


def load(data):
    x=json.loads(data)
    if canonical(x)!=data: raise ValueError('noncanonical encoding')
    return verify(x)


def expand(p, ref):
    if type(ref) is not int or not 0<=ref<len(p['nodes']): raise ValueError('invalid ref')
    out=[]; stack=[ref]; nodes=p['nodes']; sid=p['snapshot']['snapshot']
    while stack:
        n=nodes[stack.pop()]
        if n[0]=='edge': out.append((sid,n[1]))
        else: stack.extend((n[2],n[1]))
    return out


def recover(p):
    b=validate_snapshot(p['snapshot'])
    return dict(b['vertices']), tuple(tuple(r) for r in b['records'])
