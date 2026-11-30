import itertools
import unittest
from cluster_profile import profiles


class Tests(unittest.TestCase):
    def test_exhaustive(self):
        v = range(4)
        arcs = tuple(itertools.permutations(v, 2))
        sectors = {u: u % 2 for u in v}
        count = 0
        for mask in range(1 << len(arcs)):
            e = [(i, u, t, 0) for i, (u, t) in enumerate(arcs) if mask >> i & 1]
            for labels in itertools.product(range(2), repeat=4):
                groups = dict(zip(v, labels))
                p = profiles(sectors, e, groups, v)
                for g, row in p.items():
                    k = {u for u in v if groups[u] == g}
                    src = {u for u in v if u not in k and any(a == u and b in k for _, a, b, _ in e)}
                    self.assertEqual(row['sources'], src)
                    self.assertEqual(row['degree'], len(src))
                    self.assertEqual(sum(row['shares'].values()), int(bool(src)))
                    self.assertEqual(row['counts'], {s: sum(sectors[u] == s for u in src) for s in set(sectors[u] for u in src)})
                    self.assertEqual(row['boundary'], {u for u in k if any((a == u and b not in k) or (b == u and a not in k) for _, a, b, _ in e)})
                count += 1
        print('graph/label cases:', count)

    def test_union(self):
        s = dict.fromkeys('abcd', 'S')
        e = [('1','a','b',0),('2','a','c',2),('3','b','c',1),('4','a','b',1)]
        fine = profiles(s,e,dict(zip('abcd','abcd')),s)
        coarse = profiles(s,e,dict(zip('abcd','axxd')),s)
        self.assertEqual(coarse['x']['sources'], (fine['b']['sources'] | fine['c']['sources']) - {'b','c'})
        self.assertEqual(coarse['x']['degree'],1)
        self.assertEqual(coarse['x']['boundary'],{'b','c'})

    def test_invalid(self):
        with self.assertRaises(ValueError): profiles({'a':0,'b':1}, [('r','a','b',0)], {'a':0,'b':1}, ['a'])
        self.assertEqual(profiles({},[],{},[]),{})

if __name__ == '__main__': unittest.main(verbosity=2)
