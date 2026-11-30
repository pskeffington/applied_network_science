from itertools import permutations

class Reduction:
    def __init__(self, vertices, edges):
        self.a={u:{} for u in vertices}; self.records=[]; self.dag=[]
        self.relax=0; self.peak=0
        for u,v,w in edges:
            if u not in self.a or v not in self.a or type(w) is not int or w<0: raise ValueError('invalid edge')
            k=len(self.records); self.records.append((u,v,w))
            if u!=v and (v not in self.a[u] or w<self.a[u][v][0]):
                self.dag.append((k,)); self.a[u][v]=(w,len(self.dag)-1)
        self.peak=self.size()
    def size(self): return sum(map(len,self.a.values()))
    def score(self,h):
        p=[u for u in self.a if h in self.a[u]]
        return sum(u!=v and v not in self.a[u] for u in p for v in self.a[h])-len(p)-len(self.a[h])
    def eliminate(self,h):
        for u in list(self.a):
            if h not in self.a[u]: continue
            x,p=self.a[u].pop(h)
            for v,(y,q) in self.a[h].items():
                if u==v: continue
                self.relax+=1
                if v not in self.a[u] or x+y<self.a[u][v][0]:
                    self.dag.append((p,q)); self.a[u][v]=(x+y,len(self.dag)-1)
        del self.a[h]; self.peak=max(self.peak,self.size())
    def stage(self,retain,order=None):
        keep=set(retain)
        if not keep<=self.a.keys(): raise ValueError('unknown retained vertex')
        if order is not None:
            order=list(order)
            if len(order)!=len(self.a.keys()-keep) or set(order)!=self.a.keys()-keep: raise ValueError('invalid order')
        while self.a.keys()-keep:
            h=order.pop(0) if order is not None else min((u for u in self.a if u not in keep),key=self.score)
            self.eliminate(h)
        return self
    def costs(self): return {u:{v:w for v,(w,_) in row.items()} for u,row in self.a.items()}
    def expand(self,ref):
        stack=[ref]; result=[]
        while stack:
            node=self.dag[stack.pop()]
            if len(node)==1: result.append(node[0])
            else: stack.extend(reversed(node))
        return result

def compare(vertices,edges,keep):
    v=tuple(vertices); e=tuple(edges); keep=set(keep)
    greedy=Reduction(v,e).stage(keep)
    best=min((Reduction(v,e).stage(keep,o) for o in permutations(u for u in v if u not in keep)),key=lambda g:(g.peak,g.relax))
    return (greedy.peak,greedy.relax),(best.peak,best.relax)
