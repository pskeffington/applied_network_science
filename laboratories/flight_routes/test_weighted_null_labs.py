import unittest
from fractions import Fraction
from itertools import combinations
from weighted_null_labs import *

class WeightedNullTests(unittest.TestCase):
    def test_walks(self):
        self.assertEqual(weighted_walks("ABC",{("A","B"):4,("B","C"):8},"A",2)["C"],32)
        self.assertEqual(weighted_walks("ABC",{},"A",0),{"A":1,"B":0,"C":0})
    def test_clustering(self):
        w={("A","B"):100,("A","C"):200,("B","C"):50,("C","D"):300}
        c,cw,t=clustering("ABCD",w)
        self.assertEqual((c["C"],cw["C"]),(Fraction(1,3),Fraction(5,22)))
        self.assertEqual(c,clustering("ABCD",{k:1 for k in w})[1])
        self.assertEqual(clustering("ABC",{("A","B"):0,("A","C"):0})[1]["A"],None)
    def test_random_models(self):
        self.assertEqual(bernoulli("ABCD",0,1),set())
        self.assertEqual(len(bernoulli("ABCD",1,1)),12)
        self.assertEqual(len(fixed_edges("ABCD",5,2)),5)
        self.assertEqual(fixed_edges("ABCD",5,2),fixed_edges("ABCD",5,2))
        with self.assertRaises(ValueError):
            fixed_edges("AB",3,1)
    def test_swaps(self):
        v="ABCD"; e={("A","B"),("C","D")}
        for seed in range(20):
            s,k=swap_edges(v,e,10,seed)
            self.assertEqual(degree_signature(v,s),degree_signature(v,e))
            self.assertEqual(k,10)
    def test_modularity_fixture(self):
        v="ABCDEFGH"
        e={("A","B"),("A","C"),("B","C"),("B","D"),("E","F"),("E","G"),("F","G"),("E","H"),("A","E")}
        labels={u:int(u in "EFGH") for u in v}
        self.assertEqual(modularity(v,e,labels,False),Fraction(7,18))
        self.assertEqual(modularity(v,e,labels,False),modularity(v,e,labels,False,True))
        self.assertEqual(modularity(v,e,dict.fromkeys(v,0)),0)
        part,q=greedy_partition(v,e)
        self.assertEqual(q,modularity(v,e,part,False,True))
    def test_exhaustive_modularity(self):
        v=range(3); pairs=possible_arcs(v)
        for mask in range(1,1<<len(pairs)):
            e={p for i,p in enumerate(pairs) if mask>>i&1}
            for bits in range(8):
                labels={u:bits>>u&1 for u in v}
                for directed in (True,False):
                    self.assertEqual(modularity(v,e,labels,directed),modularity(v,e,labels,directed,True))
    def test_historical(self):
        result=summarize(12,3)
        self.assertEqual(result["observed_edges"],112)
        self.assertEqual(len(result["clustering"]),17)
        self.assertTrue(all(x["fixed_edges"]==112 for x in result["simulations"]))
        self.assertEqual(result,summarize(12,3))
if __name__=="__main__":
    unittest.main()
