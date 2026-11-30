import itertools
import random
import unittest
from archive import snapshot
from multilevel import Hierarchy
from view_profile import describe


def states(h):
    p = sorted(h.prefixes)
    for mask in range(1 << len(p)):
        x = [q for i,q in enumerate(p) if mask >> i & 1]
        try:
            yield h.state(x)
        except ValueError:
            continue


class Tests(unittest.TestCase):
    def test_states(self):
        rng = random.Random(20261130)
        count = 0
        for _ in range(100):
            s = dict(zip('abcd', 'AABB'))
            paths = {'a':('A','x'), 'b':('A','y'), 'c':('B','x'), 'd':('B','x')}
            e = [(str(i),u,v,rng.randrange(4)) for i,(u,v) in enumerate(itertools.product(s,repeat=2)) if rng.random()<.3]
            h = Hierarchy(snapshot(s,e,'synthetic','one','cost'),paths,['a'])
            identities = set()
            for x in states(h):
                d = describe(h,x); count += 1
                self.assertNotIn(d['identity'],identities); identities.add(d['identity'])
                self.assertEqual(d,describe(h,reversed(sorted(x))))
                self.assertEqual(d['snapshot'],h.view(x)['snapshot']['snapshot'])
                self.assertEqual(sorted(v for n in d['nodes'].values() for v in n['members']),sorted(s))
                for g,n in d['nodes'].items():
                    k=set(n['members']); src={u for _,u,v,_ in e if u not in k and v in k}
                    self.assertEqual(set(n['sources']),src)
                    self.assertEqual(n['external_degree'],len(src))
                    self.assertEqual(sum(n['sector_shares'].values()),int(bool(src)))
                    self.assertEqual(n['shortcut_in'],sum(a['derived'] and a['target_group']==g for a in d['edges']))
                    self.assertEqual(n['shortcut_out'],sum(a['derived'] and a['source_group']==g for a in d['edges']))
                    if n['shape']=='polygon': self.assertEqual(len(n['corners']),len(src))
                    self.assertLessEqual(set(n['boundary_ports']),set(n['retained_ports']))
                for a in d['edges']:
                    self.assertIn(a['source'],d['nodes'][a['source_group']]['retained_ports'])
                    self.assertIn(a['target'],d['nodes'][a['target_group']]['retained_ports'])
        print('valid hierarchy states:',count)

    def test_fallback_and_ports(self):
        s={'t':'T','h':'T', **{str(i):'S' for i in range(30)}}
        e=[(str(i),str(i),'t',0) for i in range(30)]+[('internal','t','h',1)]
        h=Hierarchy(snapshot(s,e,'synthetic','one','cost'),{v:(sector,) for v,sector in s.items()})
        n=describe(h,[()])['nodes'][('cluster',('T',))]
        self.assertEqual((n['shape'],n['external_degree'],n['member_count']),('aggregate',30,2))
        self.assertEqual(n['source_slots'],()); self.assertEqual(n['boundary_ports'],('t',))

    def test_empty(self):
        h=Hierarchy(snapshot({},[],'synthetic','one','cost'),{})
        self.assertEqual(describe(h)['nodes'],{})

if __name__=='__main__': unittest.main(verbosity=2)
