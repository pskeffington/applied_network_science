"""Small-graph teaching laboratories for Chapters 5–7."""
import argparse
import hashlib
import json
import math
import random
from collections import Counter
from fractions import Fraction
from itertools import combinations
from route_labs import DATA, load_routes

def arcs(vertices, edges):
    v=tuple(sorted(set(vertices)))
    e=set(edges)
    if any(a==b or a not in v or b not in v for a,b in e):
        raise ValueError("Expected loopless edges on declared vertices")
    return v,e

def weighted_walks(vertices, weights, source, length):
    v,e=arcs(vertices,weights)
    if source not in v or not isinstance(length,int) or length<0:
        raise ValueError("Invalid source or walk length")
    if any(w<0 or not math.isfinite(w) for w in weights.values()):
        raise ValueError("Expected finite nonnegative weights")
    current=dict.fromkeys(v,0)
    current[source]=1
    for _ in range(length):
        nxt=dict.fromkeys(v,0)
        for (a,b),w in weights.items():
            nxt[b]+=current[a]*w
        current=nxt
    return current

def union_weights(vertices, weights):
    v,e=arcs(vertices,weights)
    result=Counter()
    for (a,b),w in weights.items():
        if not isinstance(w,int) or w<=0:
            raise ValueError("Expected positive integer record weights")
        result[tuple(sorted((a,b)))]+=w
    return v,dict(result)

def undirected(vertices, weights):
    v=tuple(sorted(set(vertices)))
    adj={u:{} for u in v}
    for (a,b),w in weights.items():
        if a>=b or a not in adj or b not in adj or not isinstance(w,int) or w<0:
            raise ValueError("Expected canonical undirected integer weights")
        adj[a][b]=adj[b][a]=w
    return adj

def clustering(vertices, weights):
    adj=undirected(vertices,weights)
    ordinary,weighted={},{}
    closed=triples=0
    for u,neighbors in adj.items():
        k=len(neighbors)
        s=sum(neighbors.values())
        pairs=list(combinations(neighbors,2))
        triangles=[(a,b) for a,b in pairs if b in adj[a]]
        closed+=len(triangles)
        triples+=len(pairs)
        ordinary[u]=Fraction(len(triangles),len(pairs)) if pairs else Fraction(0)
        weighted[u]=(Fraction(sum(neighbors[a]+neighbors[b] for a,b in triangles),s*(k-1))
                     if k>=2 and s else None if k>=2 else Fraction(0))
    return ordinary,weighted,Fraction(closed,triples) if triples else None

def possible_arcs(vertices):
    v=tuple(sorted(set(vertices)))
    return [(a,b) for a in v for b in v if a!=b]

def bernoulli(vertices,p,seed):
    if not 0<=p<=1:
        raise ValueError("Probability outside [0,1]")
    rng=random.Random(seed)
    return {e for e in possible_arcs(vertices) if rng.random()<p}

def fixed_edges(vertices,m,seed):
    pairs=possible_arcs(vertices)
    if not isinstance(m,int) or not 0<=m<=len(pairs):
        raise ValueError("Invalid edge count")
    return set(random.Random(seed).sample(pairs,m))

def degree_signature(vertices,edges):
    v,e=arcs(vertices,edges)
    outgoing,incoming=Counter(a for a,b in e),Counter(b for a,b in e)
    return {u:(outgoing[u],incoming[u]) for u in v}

def swap_edges(vertices,edges,attempts,seed):
    v,e=arcs(vertices,edges)
    if not isinstance(attempts,int) or attempts<0:
        raise ValueError("Invalid attempt count")
    rng=random.Random(seed)
    accepted=0
    for _ in range(attempts):
        if len(e)<2:
            break
        first,second=rng.sample(sorted(e),2)
        a,b=first
        c,d=second
        proposed={(a,d),(c,b)}
        if a==c or b==d or a==d or c==b or proposed & e:
            continue
        e.difference_update((first,second))
        e.update(proposed)
        accepted+=1
    return e,accepted

def modularity(vertices,edges,labels,directed=True,oracle=False):
    v,e=arcs(vertices,edges)
    if set(labels)!=set(v):
        raise ValueError("Partition must cover declared vertices exactly")
    if not directed:
        e=e|{(b,a) for a,b in e}
    m=len(e)
    if not m:
        raise ValueError("Modularity undefined for empty edge set")
    out,inc=Counter(a for a,b in e),Counter(b for a,b in e)
    if oracle:
        return sum((Fraction(int((a,b) in e),m)-Fraction(out[a]*inc[b],m*m)
                    for a in v for b in v if labels[a]==labels[b]),Fraction(0))
    groups=set(labels.values())
    internal=Counter(labels[a] for a,b in e if labels[a]==labels[b])
    so,si=Counter(),Counter()
    for a in v:
        so[labels[a]]+=out[a]
        si[labels[a]]+=inc[a]
    return sum((Fraction(internal[g],m)-Fraction(so[g]*si[g],m*m) for g in groups),Fraction(0))

def greedy_partition(vertices,edges):
    v,e=arcs(vertices,edges)
    labels={u:i for i,u in enumerate(v)}
    score=modularity(v,e,labels,directed=False)
    while True:
        best=None
        for a,b in combinations(sorted(set(labels.values())),2):
            trial={u:(a if g==b else g) for u,g in labels.items()}
            value=modularity(v,e,trial,directed=False)
            if value>score and (best is None or value>best[0]):
                best=value,trial
        if best is None:
            return labels,score
        score,labels=best

def regional_labels(codes):
    ne={"ACK","MVY","HYA","EWB","PVC","BOS"}
    hi={"HNL","OGG","LIH","KOA","ITO"}
    return {u:"New England" if c in ne else "Hawaii" if c in hi else "Mainland hubs" for u,c in codes.items()}

def summarize(seed,replicates):
    if replicates<1:
        raise ValueError("Positive replicate count required")
    path=DATA/"openflights-regional17-raw.csv"
    codes,w=load_routes(path)
    v=sorted(codes)
    e=set(w)
    v,uw=union_weights(v,w)
    ordinary,weighted,transitivity=clustering(v,uw)
    labels=regional_labels(codes)
    q=modularity(v,e,labels)
    assert q==modularity(v,e,labels,oracle=True)
    uq=modularity(v,e,labels,directed=False)
    assert uq==modularity(v,e,labels,directed=False,oracle=True)
    partition,gq=greedy_partition(v,e)
    p=len(e)/(len(v)*(len(v)-1))
    sims=[]
    for i in range(replicates):
        # Distinct deterministic seed streams; no claim of independent Markov-chain mixing.
        b=bernoulli(v,p,seed+3*i)
        f=fixed_edges(v,len(e),seed+3*i+1)
        s,accepted=swap_edges(v,e,10*len(e),seed+3*i+2)
        assert degree_signature(v,s)==degree_signature(v,e)
        sims.append(dict(seed_index=i,bernoulli_edges=len(b),fixed_edges=len(f),
                         swap_accepted=accepted,swap_attempts=10*len(e),
                         fixed_partition_swap_modularity=float(modularity(v,s,labels))))
    return dict(source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                weight_unit="historical route records",seed=seed,replicates=replicates,
                observed_edges=len(e),p=p,transitivity=float(transitivity),
                clustering=[dict(airport=codes[u],ordinary=float(ordinary[u]),weighted=float(weighted[u])) for u in v],
                geographic_directed_q=float(q),geographic_union_q=float(uq),
                greedy_union_q=float(gq),greedy_union_partition={codes[u]:g for u,g in partition.items()},
                simulations=sims,limitations="Small-graph nulls; swap mixing unverified; greedy merges are not Louvain or global optimization.")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seed",type=int,default=20261130)
    p.add_argument("--replicates",type=int,default=20)
    a=p.parse_args()
    print(json.dumps(summarize(a.seed,a.replicates),indent=2))
if __name__=="__main__":
    main()
