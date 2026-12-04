"""Chapter 2 mathematical regression fixtures; finite checks, not proofs."""
import csv
import math
import unittest
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

from graph_renderer import GAP, R, boundary, build, fixture, metrics
from polygon_glyph import glyph, sector_fractions
from reachability import adjacency, boundary_reduce, condense, reach, sector_relation
from sparse_graph import aggregate
from test_reachability import oracle, partitions


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(r + 1, len(a)):
            f = a[i][j] / a[r][j]
            a[i] = [x - f*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


class Chapter02Tests(unittest.TestCase):
    def test_warshall_stage(self):
        v = range(3)
        arcs = list(permutations(v, 2))
        for mask in range(1 << len(arcs)):
            a = adjacency(v, [e for i, e in enumerate(arcs) if mask >> i & 1])
            r = {(i,j): i == j or j in a[i] for i in v for j in v}
            for k in range(4):
                for i,j in r:
                    allowed = [h for h in range(k) if h not in (i,j)]
                    expected = i == j or any(
                        all(y in a[x] for x,y in zip(path,path[1:]))
                        for size in range(len(allowed)+1)
                        for inner in permutations(allowed,size)
                        for path in [(i,)+inner+(j,)]
                    )
                    self.assertEqual(r[i,j], expected)
                if k < 3:
                    r = {(i,j): r[i,j] or (r[i,k] and r[k,j]) for i,j in r}
            self.assertEqual(r, oracle(a))

    def test_all_terminal_subsets_three_vertices(self):
        v = range(3)
        arcs = list(permutations(v,2))
        cases = 0
        for mask in range(64):
            a = adjacency(v,[e for i,e in enumerate(arcs) if mask >> i & 1])
            truth = oracle(a)
            for p in partitions(3):
                sectors = dict(enumerate(p))
                for bits in range(8):
                    terminals = {u for u in v if bits >> u & 1}
                    expected = terminals | {x for u in a for w in a[u]
                                             if p[u] != p[w] for x in (u,w)}
                    reduced = boundary_reduce(a,sectors,terminals)
                    self.assertEqual(set(reduced),expected)
                    for u in reduced:
                        self.assertEqual(reach(reduced,u),
                                         {w for w in expected if truth[u,w]})
                    cases += 1
        self.assertEqual(cases,2560)

    def test_hub_counts(self):
        for p,q in product(range(1,6),repeat=2):
            ins = [('i',i) for i in range(p)]
            outs = [('o',i) for i in range(q)]
            a = adjacency(ins+outs+['hub'],[(u,'hub') for u in ins]
                          +[('hub',w) for w in outs])
            b = boundary_reduce(a,dict.fromkeys(a,0),ins+outs)
            self.assertEqual(sum(map(len,a.values())),p+q)
            self.assertEqual(sum(map(len,b.values())),p*q)
            self.assertEqual(len(b),p+q)
            for u in ins:
                self.assertEqual(b[u],set(outs))
            self.assertEqual(p*q > p+q,(p-1)*(q-1)>1)
        ins = [('i',i) for i in range(3)]
        outs = [('o',i) for i in range(3)]
        ext = [('x',i) for i in range(6)]
        a = adjacency(ins+outs+ext+['hub'],list(zip(ext[:3],ins))
                      +[(u,'hub') for u in ins]+[('hub',w) for w in outs]
                      +list(zip(outs,ext[3:])))
        b = boundary_reduce(a,{u:int(u in ext) for u in a})
        self.assertEqual((len(a),sum(map(len,a.values()))),(13,12))
        self.assertEqual((len(b),sum(map(len,b.values()))),(12,15))

    def test_aggregation_presence_and_roles(self):
        s = {0:0,1:1,2:1,3:2}
        edges = [(0,1,0),(0,1,4),(1,2,2),(2,3,0),(3,0,3)]
        w = [[sum(z for a,b,z in edges if (a,b)==(i,j))
              for j in range(4)] for i in range(4)]
        h = [[int(s[i]==k) for k in range(3)] for i in range(4)]
        expected = [[sum(h[i][c]*w[i][j]*h[j][d]
                         for i in range(4) for j in range(4))
                     for d in range(3)] for c in range(3)]
        q,roles = aggregate(s,edges)
        self.assertEqual([[q.get((c,d),0) for d in range(3)]
                          for c in range(3)],expected)
        self.assertEqual(sum(q.values()),9)
        self.assertIn((1,2),q)
        self.assertEqual(q[1,2],0)
        self.assertEqual(q[1,1],2)
        _,renamed = aggregate({str(k):str(v) for k,v in s.items()},
                              [(str(u),str(v),z) for u,v,z in edges])
        self.assertEqual(renamed,{str(k):v for k,v in roles.items()})
        self.assertEqual(sector_fractions({}),{})
        self.assertEqual(sector_fractions({'x':2,'y':1}),
                         {'x':Fraction(2,3),'y':Fraction(1,3)})

    def test_laplacian_nullity_and_energy(self):
        v = range(4)
        possible = list(combinations(v,2))
        for mask in range(64):
            e = [edge for k,edge in enumerate(possible) if mask >> k & 1]
            a = adjacency(v,e+[(j,i) for i,j in e])
            l = [[len(a[i]) if i==j else -int(j in a[i]) for j in v] for i in v]
            self.assertEqual(4-rank(l),len({frozenset(reach(a,i)) for i in v}))
            self.assertTrue(all(sum(row)==0 for row in l))
            for x in product((-1,0,1),repeat=4):
                self.assertEqual(sum(x[i]*l[i][j]*x[j] for i in v for j in v),
                                 sum((x[i]-x[j])**2 for i,j in e))

    def test_polygon_spacing_and_support(self):
        for d in range(3,65):
            g = glyph(range(d),radius=48,min_gap=0.01)
            p = [xy for _,xy in g['ports']]
            self.assertEqual(len(p),d)
            for i,port in enumerate(p):
                self.assertAlmostEqual(math.dist(port,p[(i+1)%d]),
                                       48*math.sin(2*math.pi/d),places=9)
                for corner in g['corners']:
                    dot = sum((x-y)*y for x,y in zip(corner,port))
                    self.assertLessEqual(dot,1e-8)
                x,y = port
                self.assertGreater(x*x+y*y,0)
                self.assertLess(-x*x-y*y,0)
                self.assertAlmostEqual(-y*x+x*y,0)

    def test_cyclic_assignment_and_fixture_metrics(self):
        s,e,pos,processing = fixture()
        nodes,lines,weights,wrong = build(s,e,pos,processing,'adaptive')
        for v,n in nodes.items():
            ports = n['ports']
            if not ports:
                continue
            order = sorted(ports,key=lambda u: math.atan2(pos[u][1]-pos[v][1],
                                                          pos[u][0]-pos[v][0]))
            ideal = [boundary(n['corners'],(pos[u][0]-pos[v][0],
                                           pos[u][1]-pos[v][1])) for u in order]
            points = [p for _,p in glyph(order,R,GAP)['ports']]
            costs = [sum(math.dist(p,points[(i+k)%len(points)])**2
                         for i,p in enumerate(ideal)) for k in range(len(points))]
            observed = sum(math.dist(p,ports[u])**2 for p,u in zip(ideal,order))
            self.assertAlmostEqual(observed,min(costs),places=8)
        expected = {'role':(17.789,2464.785), 'adaptive':(41.569,2720.073)}
        for mode,(gap,length) in expected.items():
            n,l,w,b = build(s,e,pos,processing,mode)
            m = metrics(pos,n,l,b,mode)
            self.assertEqual((m['vertices'],m['displayed_edges']),(9,10))
            self.assertEqual((m['proper_nonincident_crossings'],
                              m['edge_other_envelope_hits']),(3,1))
            self.assertEqual((m['min_incoming_endpoint_gap'],
                              m['total_segment_length']),(gap,length))
        self.assertEqual(wrong,4)
        self.assertEqual(len(weights),10)
        self.assertEqual(len(e),11)

    def test_worked_connectivity_and_temporal(self):
        a = adjacency('ABCD',[('A','B'),('A','C'),('B','C'),('C','A'),('C','D')])
        ids,q = condense(a)
        self.assertEqual(ids['A'],ids['B'])
        self.assertEqual(ids['A'],ids['C'])
        self.assertNotEqual(ids['A'],ids['D'])
        self.assertEqual(q[ids['A']],{ids['D']})
        self.assertFalse(q[ids['D']])
        a = adjacency('ABCD',[('A','B'),('B','A'),('B','C'),('C','D'),('D','C')])
        ids,q = condense(a)
        self.assertEqual(ids['A'],ids['B'])
        self.assertEqual(ids['C'],ids['D'])
        self.assertNotEqual(ids['A'],ids['C'])
        self.assertNotIn('A',reach(a,'D'))
        ids,q = condense(a,dict(zip('ABCD','XYXY')))
        self.assertEqual(len(q),4)
        self.assertIn(ids['A'],q[ids['B']])
        a = adjacency('abcd',[('a','b'),('c','d')])
        s = dict(zip('abcd','ABBC'))
        rel = sector_relation(a,s)
        self.assertIn(('A','B'),rel)
        self.assertIn(('B','C'),rel)
        self.assertNotIn(('A','C'),rel)
        a = adjacency('ABC',[('A','B'),('B','C')])
        self.assertIn('C',reach(a,'A'))
        seen = {'A'}
        for _,u,v in sorted([(2,'A','B'),(1,'B','C')]):
            if u in seen:
                seen.add(v)
        self.assertEqual(seen,{'A','B'})

    def test_historical_regional17_and_complete_core7(self):
        data = Path(__file__).resolve().parents[2]/'book/data'
        for name,n,m,records in [('regional17',17,112,358),('core7',7,42,210)]:
            with (data/f'openflights-{name}-raw.csv').open(newline='') as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows),records)
            self.assertTrue(all(r['stops']=='0' and r['origin_id'].isdigit()
                                and r['destination_id'].isdigit()
                                and r['origin_id']!=r['destination_id'] for r in rows))
            arcs = {(r['origin_id'],r['destination_id']) for r in rows}
            v = {u for edge in arcs for u in edge}
            a = adjacency(v,arcs)
            self.assertEqual((len(v),len(arcs)),(n,m))
            self.assertEqual(sum(len(reach(a,u))-1 for u in v),n*(n-1))
            self.assertEqual(len(set(condense(a)[0].values())),1)
        l = [[7*int(i==j)-1 for j in range(7)] for i in range(7)]
        self.assertTrue(all(sum(row)==0 for row in l))
        for k in range(1,7):
            x = [int(i==k)-int(i==0) for i in range(7)]
            self.assertEqual([sum(v*y for v,y in zip(row,x)) for row in l],
                             [7*y for y in x])


if __name__ == '__main__':
    unittest.main()
