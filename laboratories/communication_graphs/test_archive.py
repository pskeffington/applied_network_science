import json, random, unittest
from archive import snapshot,bundle,load,expand,recover,canonical,digest
from cluster_reduce import reduce_partition

class Tests(unittest.TestCase):
    def check(self,s,e,t):
        snap=snapshot(s,e,'synthetic','window-1','cost-unit')
        self.assertEqual(snap,snapshot(dict(reversed(list(s.items()))),list(reversed(e)),'synthetic','window-1','cost-unit'))
        reduced=reduce_partition(s,e,t)
        raw=bundle(snap,reduced); p=load(raw)
        self.assertEqual(recover(p),(s,tuple(sorted(e))))
        self.assertEqual(raw,bundle(snap,reduced))
        for u,v,w,j in p['arcs']:
            self.assertEqual((w,tuple(r for sid,r in expand(p,j))),reduced[u][v])
            self.assertTrue(all(sid==snap['snapshot'] for sid,r in expand(p,j)))
        return raw
    def test_seeded(self):
        rng=random.Random(20261130)
        for _ in range(500):
            n=rng.randrange(1,12); s={str(i):str(rng.randrange(3)) for i in range(n)}
            e=[(str(i),rng.choice(list(s)),rng.choice(list(s)),rng.randrange(6)) for i in range(rng.randrange(40))]
            self.check(s,e,[u for u in s if rng.randrange(2)])
    def test_archive_and_mutations(self):
        s={'a':'A','h':'A','b':'A','z':'B'}; e=[('r1','a','h',0),('r2','h','b',2),('unused','a','h',5),('loop','h','h',0)]
        raw=self.check(s,e,['a','b']); p=load(raw)
        self.assertEqual(len(recover(p)[1]),4)
        self.assertEqual(len(p['arcs']),1)
        for kind in ('hash','cycle','missing','cost','snapshot','retained'):
            x=json.loads(raw); q=x['payload']
            if kind=='hash': x['checksum']='0'*64
            elif kind=='cycle': q['nodes'][-1]=['join',len(q['nodes'])-1,0]
            elif kind=='missing': q['nodes'][0]=['edge','absent']
            elif kind=='cost': q['arcs'][0][2]+=1
            elif kind=='snapshot': q['snapshot']['body']['records'][0][3]+=1
            else: q['retained'].append('h')
            if kind!='hash': x['checksum']=digest(q)
            with self.assertRaises(ValueError): load(canonical(x))
    def test_empty_and_namespace(self):
        self.check({},[],[])
        a=snapshot({'a':'A'},[],'synthetic','one','cost-unit')
        b=snapshot({'a':'A'},[],'synthetic','two','cost-unit')
        self.assertNotEqual(a['snapshot'],b['snapshot'])
        with self.assertRaises(ValueError): snapshot({'a':'A'},[('x','a','a',True)],'synthetic','one','cost-unit')

if __name__=='__main__': unittest.main(verbosity=2)
