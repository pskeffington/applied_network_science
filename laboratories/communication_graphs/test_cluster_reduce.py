import itertools
import random
import unittest
from cluster_reduce import reduce_partition


def oracle(vertices, records, keep):
    out = {u: {} for u in keep}
    adj = {u: [] for u in vertices}
    for rid, u, v, w in records:
        adj[u].append((v, w))
    for u in keep:
        stack = [(u, 0, {u})]
        while stack:
            x, cost, seen = stack.pop()
            for y, w in adj[x]:
                if y in seen:
                    continue
                c = cost + w
                if y in keep:
                    out[u][y] = min(c, out[u].get(y, float('inf')))
                else:
                    stack.append((y, c, seen | {y}))
    return out


def partitions(n):
    if n == 0:
        yield ()
    else:
        for p in partitions(n-1):
            for s in range(max(p, default=-1)+2):
                yield p+(s,)


class Tests(unittest.TestCase):
    def check_case(self, sectors, records, terminals):
        keep = set(terminals)
        for _, u, v, _ in records:
            if sectors[u] != sectors[v]:
                keep.update((u,v))
        result = reduce_partition(sectors, records, terminals)
        costs = {u: {v: w for v,(w,p) in row.items()} for u,row in result.items()}
        self.assertEqual(costs, oracle(sectors, records, keep))
        direct = reduce_partition(dict.fromkeys(sectors, 0), records, keep)
        self.assertEqual(costs, {u:{v:w for v,(w,p) in row.items()} for u,row in direct.items()})
        lookup = {rid:(u,v,w) for rid,u,v,w in records}
        for u,row in result.items():
            for v,(w,p) in row.items():
                path = [lookup[r] for r in p]
                self.assertEqual((path[0][0],path[-1][1]),(u,v))
                self.assertEqual(sum(e[2] for e in path),w)
                self.assertTrue(all(a[1]==b[0] for a,b in zip(path,path[1:])))
                self.assertTrue(all(e[1] not in keep for e in path[:-1]))

    def test_exhaustive(self):
        arcs = list(itertools.permutations(range(3),2))
        count = 0
        for ws in itertools.product((None,0,2),repeat=6):
            records = [(i,*a,w) for i,(a,w) in enumerate(zip(arcs,ws)) if w is not None]
            for p in partitions(3):
                sectors = dict(enumerate(p))
                for mask in range(8):
                    self.check_case(sectors,records,[u for u in sectors if mask>>u&1])
                    count += 1
        print('exhaustive cases',count)

    def test_seeded(self):
        rng = random.Random(20261130)
        for _ in range(300):
            n = rng.randrange(1,9)
            s = {u:rng.randrange(3) for u in range(n)}
            e = [(i,rng.randrange(n),rng.randrange(n),rng.randrange(5)) for i in range(rng.randrange(25))]
            self.check_case(s,e,[u for u in s if rng.randrange(2)])

    def test_edge_cases(self):
        self.check_case({},[],[])
        self.check_case({'a':0,'b':0,'c':1}, [('x','a','b',0),('y','a','b',0),('z','b','c',2),('loop','a','a',0)], ['a'])
        for e in [[('x',0,1,-1)],[('x',0,2,1)],[('x',0,1,1),('x',1,0,2)]]:
            with self.assertRaises(ValueError): reduce_partition({0:0,1:1},e)
        with self.assertRaises(ValueError): reduce_partition({0:0},[],[1])

if __name__ == '__main__': unittest.main(verbosity=2)
