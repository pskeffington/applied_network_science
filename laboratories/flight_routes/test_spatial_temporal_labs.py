"""Chapter 8 hand calculations and independent event graph checks."""
import unittest
import random
import math
from spatial_temporal_labs import (Leg, planar, elapsed_hours, spherical_oracle,
    distance, earliest_arrivals, expanded_oracle, static_reachable, contacts,
    observed_edges, summarize)

class SpatialTemporalTests(unittest.TestCase):
    def test_planar(self):
        self.assertEqual(planar((0,0),(300,400)),500)
        self.assertEqual(planar((0,0,0),(2,3,6)),7)
        self.assertEqual(elapsed_hours(500,500),1)
        with self.assertRaises(ValueError):
            elapsed_hours(10,0)
        with self.assertRaises(ValueError):
            planar((0,0),(1,2,3))
    def test_spherical(self):
        for coords in [(0,179,0,-179),(0,0,0,90),(90,0,-90,0),(42,-71,42,-71)]:
            self.assertAlmostEqual(distance(*coords),spherical_oracle(*coords),places=5)
        self.assertAlmostEqual(spherical_oracle(0,179,0,-179),6371.0088*math.pi/90)
        with self.assertRaises(ValueError):
            spherical_oracle(91,0,0,0)
    def test_timetable(self):
        r=summarize()["earliest_arrivals_by_transfer_minutes"]
        self.assertEqual(r["30"]["SFO"],1200)
        self.assertEqual(r["10"]["SFO"],1150)
    def test_static_not_temporal(self):
        legs=[Leg("B","C",1,2),Leg("A","B",3,4)]
        self.assertIn("C",static_reachable(legs,"A"))
        self.assertNotIn("C",earliest_arrivals(legs,"A",0,0))
        self.assertEqual(earliest_arrivals(legs,"A",0,0),expanded_oracle(legs,"A",0,0))
    def test_zero_transfer(self):
        legs=[Leg("A","B",0,1),Leg("B","C",1,2)]
        self.assertEqual(earliest_arrivals(legs,"A",0,0),{"A":0,"B":1,"C":2})
        self.assertEqual(earliest_arrivals(legs,"A",0,0),expanded_oracle(legs,"A",0,0))
        with self.assertRaises(ValueError):
            Leg("A","B",1,1)
    def test_contact_order(self):
        self.assertEqual(contacts("ABC",[[("B","C")],[("A","B")]],"A"),{"A","B"})
        self.assertEqual(contacts("ABC",[[("A","B"),("B","C")]],"A"),{"A","B"})
        self.assertEqual(contacts("ABC",[[("A","B")],[("B","C")]],"A"),{"A","B","C"})
    def test_windows(self):
        events=[("X","R",1),("X","R",2),("Y","R",3)]
        self.assertEqual(observed_edges(events,1,3),{("X","R")})
        self.assertTrue(observed_edges(events,1,3)<=observed_edges(events,1,4))
    def test_seeded_oracle(self):
        rng=random.Random(20261130)
        for _ in range(300):
            legs=[]
            for _ in range(rng.randrange(1,25)):
                a,b=rng.sample("ABCD",2)
                t=rng.randrange(20)
                legs.append(Leg(a,b,t,t+rng.randrange(1,6)))
            for source in "ABCD":
                for transfer in (0,1,3):
                    start=rng.randrange(5)
                    self.assertEqual(earliest_arrivals(legs,source,start,transfer),
                                     expanded_oracle(legs,source,start,transfer))
if __name__=="__main__":
    unittest.main()
