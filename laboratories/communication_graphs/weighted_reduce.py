from math import inf

def reduce_graph(vertices, edges, retain, order=None):
    v = set(vertices); b = set(retain)
    if not b <= v: raise ValueError('unknown retained vertex')
    a = {u: {} for u in v}
    for u,t,w in edges:
        if u not in v or t not in v or type(w) is not int or w < 0: raise ValueError('invalid edge')
        if u != t: a[u][t] = min(a[u].get(t,inf),w)
    order = list(v-b) if order is None else list(order)
    if len(order)!=len(v-b) or set(order)!=v-b: raise ValueError('invalid elimination order')
    for h in order:
        incoming = [(u,row[h]) for u,row in a.items() if h in row and u!=h]
        for u,x in incoming:
            for t,y in a[h].items():
                if u!=t: a[u][t]=min(a[u].get(t,inf),x+y)
            del a[u][h]
        del a[h]
    return a
