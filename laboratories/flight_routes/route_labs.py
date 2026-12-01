"""Chapters 1–4: sparse directed route graph and exact teaching oracles."""
import argparse
import csv
import hashlib
import json
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "book/data"

def load_routes(path):
    weights = Counter()
    codes, ids = {}, {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {"origin","destination","origin_id","destination_id","stops"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Missing raw route fields")
        for r in reader:
            a,b = r["origin_id"],r["destination_id"]
            if r["stops"]!="0" or not a.isascii() or not b.isascii() or not a.isdigit() or not b.isdigit() or a==b:
                raise ValueError("Unexpected record outside teaching fixture filter")
            for i,c in ((a,r["origin"]),(b,r["destination"])):
                if not c or c==r"\N" or (i in codes and codes[i]!=c) or (c in ids and ids[c]!=i):
                    raise ValueError("Ambiguous airport identity")
                codes[i],ids[c]=c,i
            weights[a,b]+=1
    if not weights:
        raise ValueError("Empty route fixture")
    return codes,weights

def adjacency(weights, vertices=()):
    adj={v:set() for v in vertices}
    for (u,v),w in weights.items():
        if u==v or not isinstance(w,int) or w<=0:
            raise ValueError("Expected nonloop positive integer record counts")
        adj.setdefault(u,set()).add(v)
        adj.setdefault(v,set())
    return adj

def degrees(adj,weights):
    out={u:len(adj[u]) for u in adj}
    inc=dict.fromkeys(adj,0)
    sout=dict.fromkeys(adj,0)
    sin=dict.fromkeys(adj,0)
    for (u,v),w in weights.items():
        inc[v]+=1
        sout[u]+=w
        sin[v]+=w
    assert sum(out.values())==sum(inc.values())==len(weights)
    assert sum(sout.values())==sum(sin.values())==sum(weights.values())
    return out,inc,sout,sin

def bfs(adj,source):
    d,sigma,pred={source:0},{source:1},{u:[] for u in adj}
    q=deque([source])
    order=[]
    while q:
        u=q.popleft()
        order.append(u)
        for v in sorted(adj[u]):
            if v not in d:
                d[v],sigma[v]=d[u]+1,0
                q.append(v)
            if d[v]==d[u]+1:
                sigma[v]+=sigma[u]
                pred[v].append(u)
    return d,sigma,pred,order

def closure(adj):
    """Independent Boolean Warshall oracle for small fixtures."""
    vertices=sorted(adj)
    r={u:{v:u==v or v in adj[u] for v in vertices} for u in vertices}
    for k in vertices:
        for u in vertices:
            for v in vertices:
                r[u][v]=r[u][v] or (r[u][k] and r[k][v])
    return r

def scc_from_closure(r):
    remaining=set(r)
    groups=[]
    while remaining:
        u=min(remaining)
        group={v for v in remaining if r[u][v] and r[v][u]}
        groups.append(sorted(group))
        remaining-=group
    return groups

def brandes(adj):
    """Directed unweighted raw betweenness, ordered distinct endpoint pairs."""
    scores=dict.fromkeys(adj,Fraction(0))
    for s in sorted(adj):
        _,sigma,pred,order=bfs(adj,s)
        delta=dict.fromkeys(order,Fraction(0))
        for w in reversed(order):
            for v in pred[w]:
                delta[v]+=Fraction(sigma[v],sigma[w])*(1+delta[w])
            if w!=s:
                scores[w]+=delta[w]
    return scores

def pair_oracle(adj):
    """Independent shortest-path counting via exact-length dynamic programming."""
    vertices=sorted(adj)
    distances,counts={},{}
    for s in vertices:
        d,c={s:0},{s:1}
        frontier={s:1}
        for length in range(1,len(vertices)):
            next_counts=Counter()
            for u,number in frontier.items():
                for v in adj[u]:
                    if v not in d:
                        next_counts[v]+=number
            if not next_counts:
                break
            for v,number in next_counts.items():
                d[v],c[v]=length,number
            frontier=next_counts
        distances[s],counts[s]=d,c
    scores=dict.fromkeys(adj,Fraction(0))
    for s in vertices:
        for t in distances[s]:
            if s==t:
                continue
            for v in vertices:
                if v in (s,t) or v not in distances[s] or t not in distances[v]:
                    continue
                if distances[s][v]+distances[v][t]==distances[s][t]:
                    scores[v]+=Fraction(counts[s][v]*counts[v][t],counts[s][t])
    return scores

def summarize(path):
    codes,weights=load_routes(path)
    adj=adjacency(weights,codes)
    n,m=len(adj),len(weights)
    out,inc,sout,sin=degrees(adj,weights)
    r=closure(adj)
    distances={u:bfs(adj,u)[0] for u in adj}
    assert all(r[u][v]==(v in distances[u]) for u in adj for v in adj)
    raw=brandes(adj)
    assert raw==pair_oracle(adj)
    denom=(n-1)*(n-2)
    ranking=[]
    for u in sorted(adj,key=lambda u:(-raw[u],codes[u])):
        d=distances[u]
        harmonic=sum((Fraction(1,x) for v,x in d.items() if v!=u),Fraction(0))/(n-1) if n>1 else None
        closeness=Fraction(n-1,sum(d.values())) if n>1 and len(d)==n else None
        ranking.append(dict(airport=codes[u],id=u,out=out[u],incoming=inc[u],
                            out_strength=sout[u],in_strength=sin[u],
                            betweenness=float(raw[u]/denom) if n>=3 else None,
                            raw_betweenness=str(raw[u]),
                            harmonic=float(harmonic) if harmonic is not None else None,
                            closeness=float(closeness) if closeness is not None else None))
    return dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),n=n,m=m,
                records=sum(weights.values()),density=m/(n*(n-1)) if n>1 else None,
                reachable=sum(r[u][v] for u in adj for v in adj if u!=v),
                scc_sizes=sorted(map(len,scc_from_closure(r)),reverse=True),
                ranking=ranking)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("fixture",choices=("core7","regional17"))
    a=p.parse_args()
    print(json.dumps(summarize(DATA/f"openflights-{a.fixture}-raw.csv"),indent=2))

if __name__=="__main__":
    main()
