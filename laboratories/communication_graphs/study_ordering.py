import itertools,random,collections

def run(n,e,keep,mode):
 a={u:set() for u in range(n)}
 for u,v in e:a[u].add(v)
 peak=len(e); work=0; order=[]
 while set(a)-keep:
  def scores(h):
   p=[u for u in a if h in a[u]]; q=a[h]; c=sum(u!=v for u in p for v in q); f=sum(u!=v and v not in a[u] for u in p for v in q)-len(p)-len(q)
   return {'fill':(f,h),'degree':(len(p)+len(q),h),'work':(c,h),'hybrid':(f,c,h),'fixed':(h,)}[mode] if isinstance(mode,str) else (mode.index(h),)
  h=min(set(a)-keep,key=scores); order.append(h)
  for u in list(a):
   if h in a[u]:
    a[u].remove(h); work+=len(a[h]-{u});a[u].update(a[h]-{u})
  del a[h];peak=max(peak,sum(map(len,a.values())))
 return (peak,work),order,a

def main():
 rng=random.Random(20261130); counts=collections.Counter(); counter=None
 for k in range(300):
  n=8;keep={0,1};e=[(u,v) for u,v in itertools.permutations(range(n),2) if rng.random()<[.15,.3,.5][k%3]]
  opt=min((run(n,e,keep,o) for o in itertools.permutations(range(2,n))),key=lambda x:x[0])
  for mode in ('fixed','fill','degree','work','hybrid'):
   x=run(n,e,keep,mode);assert x[2]==opt[2];counts[mode,'joint']+=x[0]==opt[0];counts[mode,'peak']+=x[0][0]==opt[0][0]
   if mode=='fill' and x[0][0]>opt[0][0] and counter is None:counter=(e,x[:2],opt[:2])
 print(dict(counts));print('counterexample',counter)
if __name__=='__main__':main()
