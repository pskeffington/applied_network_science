from math import inf

def reduce(vertices, edges, retain, order=None):
    vertices=list(vertices); active=set(vertices); keep=set(retain)
    if not keep<=active: raise ValueError('unknown retained vertex')
    a={u:{} for u in vertices}; original=[]
    for u,v,w in edges:
        if u not in active or v not in active or type(w) is not int or w<0: raise ValueError('invalid edge')
        k=len(original); original.append((u,v,w))
        if u!=v and w<a[u].get(v,(inf,()))[0]: a[u][v]=(w,(k,))
    if order is not None:
        order=list(order)
        if len(order)!=len(active-keep) or set(order)!=active-keep: raise ValueError('bad order')
    peak=sum(map(len,a.values())); relax=0
    while active-keep:
        def score(h):
            pred=[u for u in a if h in a[u]]
            return sum(v!=u and v not in a[u] for u in pred for v in a[h])-len(pred)-len(a[h])
        h=order.pop(0) if order is not None else min((u for u in vertices if u in active-keep),key=score)
        for u in list(a):
            if h not in a[u]: continue
            x,p=a[u].pop(h)
            for v,(y,q) in a[h].items():
                if u==v: continue
                relax+=1
                if x+y<a[u].get(v,(inf,()))[0]: a[u][v]=(x+y,p+q)
        del a[h]; active.remove(h); peak=max(peak,sum(map(len,a.values())))
    return a,original,{'peak_edges':peak,'relaxations':relax}

def costs(a): return {u:{v:w for v,(w,p) in row.items()} for u,row in a.items()}
