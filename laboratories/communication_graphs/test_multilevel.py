import itertools, random, unittest
from math import inf
from archive import snapshot, recover
from multilevel import Hierarchy, query

class Tests(unittest.TestCase):
    def check(self,s,e,paths,terminals):
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),paths,terminals)
        d={(u,v):0 if u==v else inf for u in s for v in s}
        for _,u,v,w in e: d[u,v]=min(d[u,v],w)
        for k in s:
            for u,v in d: d[u,v]=min(d[u,v],d[u,k]+d[k,v])
        lookup={r:(u,v,w) for r,u,v,w in e}
        state=h.state(); old=set(); cases=0
        for p in [None]+sorted(h.prefixes,key=lambda x:(len(x),x)):
            if p is not None: state=h.open(state,p)
            view=h.view(state); retained=set(view['retained'])
            self.assertLessEqual(old,retained); old=retained
            self.assertEqual(recover(view),(s,tuple(sorted(e))))
            for u,v in itertools.product(retained,repeat=2):
                cost,keys=query(view,u,v); self.assertEqual(cost,d[u,v]); cases+=1
                if keys:
                    walk=[lookup[r] for sid,r in keys]
                    self.assertTrue(all(sid==view['snapshot']['snapshot'] for sid,r in keys))
                    self.assertEqual((walk[0][0],walk[-1][1]),(u,v))
                    self.assertEqual(sum(x[2] for x in walk),cost)
                    self.assertTrue(all(x[1]==y[0] for x,y in zip(walk,walk[1:])))
                else: self.assertTrue(u==v or cost==inf)
        self.assertEqual(old,set(s))
        self.assertEqual(h.view(h.close(state,())),h.view())
        return cases
    def test_random(self):
        rng=random.Random(20261130); count=0
        for _ in range(200):
            s={str(i):str(rng.randrange(3)) for i in range(rng.randrange(1,9))}; vs=list(s)
            e=[(str(i),rng.choice(vs),rng.choice(vs),rng.randrange(5)) for i in range(rng.randrange(25))]
            paths={v:(s[v],str(rng.randrange(2))) for v in s}
            count+=self.check(s,e,paths,[v for v in s if rng.randrange(2)])
        print('ordered endpoint queries:',count)
    def test_hidden(self):
        s={'a':'A','h':'A','b':'B'}; e=[('1','a','h',0),('2','h','b',2)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{'a':('A',),'h':('A',),'b':('B',)},['a','b'])
        with self.assertRaises(ValueError): query(h.view(),'h','b')
        with self.assertRaises(ValueError): h.open((),('A',))
        x=h.open((),()); y=h.open(x,('A',)); self.assertEqual(query(h.view(y),'h','b')[0],2)
        self.assertEqual(h.view(h.close(y,('A',))),h.view(x))
    def test_invalid(self):
        s=snapshot({'a':'A','b':'B'},[],'synthetic','one','cost')
        for p in ({'a':('A',)}, {'a':('A',),'b':('A','B')}):
            with self.assertRaises(ValueError): Hierarchy(s,p)
        self.check({},[],{},[])
if __name__=='__main__': unittest.main(verbosity=2)
