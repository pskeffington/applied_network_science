"""Regression checks against historical fixture records and exact toy graphs."""
import csv
import json
import unittest
from fractions import Fraction
from route_labs import DATA, adjacency, bfs, brandes, closure, degrees, load_routes, pair_oracle, scc_from_closure, summarize

class RouteLabsTests(unittest.TestCase):
    def test_core7(self):
        g=summarize(DATA/"openflights-core7-raw.csv")
        self.assertEqual((g["n"],g["m"],g["records"],g["reachable"]),(7,42,210,42))
        self.assertEqual(g["scc_sizes"],[7])
        self.assertTrue(all(x["out"]==x["incoming"]==6 and x["betweenness"]==0 for x in g["ranking"]))
        codes,w=load_routes(DATA/"openflights-core7-raw.csv")
        with (DATA/"openflights-core7-counts.csv").open(newline="") as f:
            expected={(r["origin"],r["destination"]):int(r["route_records"]) for r in csv.DictReader(f)}
        self.assertEqual({(codes[a],codes[b]):c for (a,b),c in w.items()},expected)
    def test_regional17(self):
        g=summarize(DATA/"openflights-regional17-raw.csv")
        ref=json.loads((DATA/"openflights-regional17-metrics.json").read_text())
        for key in ("n","m","records","reachable","density"):
            self.assertEqual(g[key],ref[key])
        self.assertEqual(g["scc_sizes"],[17])
        actual={r["airport"]:r for r in g["ranking"]}
        for r in ref["ranking"]:
            self.assertEqual(actual[r["airport"]]["out"],r["out"])
            self.assertAlmostEqual(actual[r["airport"]]["betweenness"],r["betweenness"],places=12)
    def test_diamond(self):
        a=adjacency({("s","a"):1,("s","b"):1,("a","t"):1,("b","t"):1})
        self.assertEqual(bfs(a,"s")[1]["t"],2)
        b=brandes(a)
        self.assertEqual(b["a"],Fraction(1,2))
        self.assertEqual(b["b"],Fraction(1,2))
        self.assertEqual(b,pair_oracle(a))
    def test_disconnected(self):
        w={("a","b"):3,("b","a"):1,("b","c"):2}
        a=adjacency(w,["isolated"])
        r=closure(a)
        self.assertTrue(r["a"]["c"])
        self.assertFalse(r["c"]["a"])
        self.assertEqual(sorted(map(len,scc_from_closure(r))),[1,1,2])
        self.assertEqual(degrees(a,w)[2]["a"],3)
        self.assertEqual(brandes(a),pair_oracle(a))
    def test_exhaustive_four_vertices(self):
        v=list(range(4))
        pairs=[(a,b) for a in v for b in v if a!=b]
        for mask in range(1<<len(pairs)):
            adj=adjacency({e:1 for i,e in enumerate(pairs) if mask>>i&1},v)
            self.assertEqual(brandes(adj),pair_oracle(adj),mask)
            r=closure(adj)
            for u in v:
                self.assertEqual(set(bfs(adj,u)[0]),{x for x in v if r[u][x]},mask)
if __name__=="__main__":
    unittest.main()
