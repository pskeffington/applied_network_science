"""Length-first shortcut search with bounded congestion and fixed attachments."""
from itertools import combinations
from polygon_render import norm, EPS
from port_spacing import safe
from render_pipeline import segment_gap
from local_bends import proximity
from vector_overlap import audit


def metrics(paths):
    a=audit(paths)
    return (a['shared'],a['near'],a['crossings'],proximity(paths))


def recover(n,m,o,p,r,gap=8.,near_limit=None,proximity_limit=None):
    out={k:dict(e) for k,e in p.items()}
    initial=metrics(out)
    limits=(initial[0],initial[1] if near_limit is None else near_limit,initial[2],initial[3] if proximity_limit is None else proximity_limit)
    if any(x>y+EPS for x,y in zip(initial,limits)):
        raise ValueError('initial route exceeds budget')
    current=initial; count=0
    def affected(k,e):
        total=[0.,0.,0.,0.]
        for l,f in out.items():
            if l==k: continue
            for i,x in enumerate(metrics({k:e,l:f})): total[i]+=x
        return total
    for k in sorted(out):
        while True:
            old=out[k]['points']; options=[]
            # Leave endpoint stubs and their bearings unchanged.
            for i,j in combinations(range(1,len(old)-1),2):
                if j<=i+1: continue
                savings=sum(norm(a,b) for a,b in zip(old[i:j],old[i+1:j+1]))-norm(old[i],old[j])
                if savings>1e-6: options.append((savings,i,j))
            if not options: break
            old_local=affected(k,out[k]); accepted=False
            for _,i,j in sorted(options,reverse=True)[:40]:
                q=old[:i+1]+old[j:]
                if not safe(n,m,o,k,q,r): continue
                if k[::-1] in out:
                    rev=out[k[::-1]]['points']
                    if min(segment_gap(a,b,c,d) for a,b in zip(q,q[1:]) for c,d in zip(rev,rev[1:]))<gap-EPS: continue
                e=dict(out[k],points=q)
                new_local=affected(k,e)
                trial=tuple(x-y+z for x,y,z in zip(current,old_local,new_local))
                if any(x>y+EPS for x,y in zip(trial,limits)): continue
                out[k]=e; current=trial; count+=1; accepted=True; break
            if not accepted: break
    if any(x>y+EPS for x,y in zip(metrics(out),limits)): raise ValueError('final budget violation')
    return out,count
