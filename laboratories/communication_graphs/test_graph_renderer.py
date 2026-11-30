import math
import unittest
import xml.etree.ElementTree as ET
from fractions import Fraction
from graph_renderer import build, fixture, metrics, proper_cross, render, point_segment, boundary, role_corners, ROLES
from polygon_glyph import incoming_profile


class RendererTests(unittest.TestCase):
    def test_fixture_semantics(self):
        s,e,p,processing=fixture()
        expected={'A1':'circle','A2':'circle','C1':'circle','H':'hexagon','R':'rectangle','D':'diamond','B':'bridge','C2':'rectangle','Z':'isolated'}
        for mode in ('role','adaptive'):
            nodes,lines,weights,wrong=build(s,e,p,processing,mode)
            self.assertEqual({v:n['role'] for v,n in nodes.items()},expected)
            self.assertEqual(set(expected.values()),set(ROLES))
            self.assertEqual(set(lines),{(u,v) for u,v,w in e})
            self.assertEqual(weights['A1','R'],5)
            self.assertEqual(weights['A2','R'],0)
            self.assertEqual({v for v,n in nodes.items() if n['processing']},{'H'})
            for v,n in nodes.items():
                sources,counts=incoming_profile(s,e,v)
                self.assertEqual(n['counts'],counts)
                self.assertEqual(n['degree'],len(sources))
                self.assertEqual(sum(n['fractions'].values()),int(bool(sources)))
                if mode=='adaptive': self.assertEqual(set(n['ports']),set(sources))
            self.assertEqual(nodes['R']['fractions'],{'A':Fraction(2,3),'C':Fraction(1,3)})

    def test_metrics_and_failure_regression(self):
        s,e,p,processing=fixture()
        results={}
        for mode in ('role','adaptive'):
            n,l,w,b=build(s,e,p,processing,mode)
            results[mode]=metrics(p,n,l,b,mode)
        for m in results.values():
            self.assertEqual(m['vertices'],9)
            self.assertEqual(m['displayed_edges'],10)
            self.assertEqual(m['proper_nonincident_crossings'],3)
            self.assertEqual(m['edge_other_envelope_hits'],1)
            self.assertEqual(m['envelope_overlap_pairs'],0)
        self.assertEqual(results['role']['min_incoming_endpoint_gap'],17.789)
        self.assertEqual(results['adaptive']['min_incoming_endpoint_gap'],41.569)
        self.assertEqual(results['adaptive']['wrong_side_dedicated_approaches'],4)

    def test_geometry(self):
        self.assertTrue(proper_cross((0,0),(2,2),(0,2),(2,0)))
        self.assertFalse(proper_cross((0,0),(2,0),(1,0),(3,0)))
        self.assertFalse(proper_cross((0,0),(1,1),(1,1),(2,0)))
        self.assertAlmostEqual(point_segment((1,1),(0,0),(2,0)),1)
        self.assertAlmostEqual(point_segment((3,1),(0,0),(2,0)),math.sqrt(2))
        for role in ROLES:
            for i in range(64):
                direction=(math.cos(i*math.pi/32),math.sin(i*math.pi/32))
                point=boundary(role_corners(role),direction)
                self.assertLessEqual(math.hypot(*point),48+1e-8)
                self.assertGreater(sum(a*b for a,b in zip(point,direction)),0)
                self.assertAlmostEqual(point[0]*direction[1]-point[1]*direction[0],0,places=8)

    def test_high_degree(self):
        s={i:'A' for i in range(26)};s[25]='B'
        p={i:(100*math.cos(i*2*math.pi/25),100*math.sin(i*2*math.pi/25)) for i in range(25)};p[25]=(0,0)
        n,l,w,b=build(s,[(i,25,0) for i in range(25)],p,mode='adaptive')
        self.assertEqual(n[25]['mode'],'aggregate')
        self.assertEqual(n[25]['degree'],25)
        self.assertEqual(n[25]['ports'],{})
        self.assertEqual(len(l),25)  # radial edges, not dedicated ports

    def test_render_and_invalid_input(self):
        for mode in ('role','adaptive'):
            svg,m=render(*fixture(),mode=mode)
            root=ET.fromstring(svg)
            ns={'s':'http://www.w3.org/2000/svg'}
            self.assertEqual(len(root.findall('s:line',ns)),10)
            self.assertIn('P = processing attribute',svg)
            self.assertEqual(svg,render(*fixture(),mode=mode)[0])
            if mode=='adaptive':
                self.assertEqual(svg.count('stroke="#aa4646"'),4)
        with self.assertRaises(ValueError): build({'a':'A'},[('a','a',0)],{'a':(0,0)})
        with self.assertRaises(ValueError): build({'a':'A','b':'A'},[],{'a':(0,0),'b':(0,0)})
        with self.assertRaises(ValueError): render({i:i for i in range(6)},[],{i:(i*200,0) for i in range(6)})
        self.assertEqual(build({},[],{},mode='adaptive'),({},{},{},0))


if __name__=='__main__':
    unittest.main(verbosity=2)
