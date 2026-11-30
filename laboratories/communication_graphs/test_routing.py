import unittest
from math import hypot
from routing import route, fixture

class Tests(unittest.TestCase):
    def check(self,c,e):
        paths=route(c,e)
        self.assertEqual(set(paths),set(e))
        minimum=float('inf')
        for (u,v),p in paths.items():
            for k,i,j in ((u,0,1),(v,-1,-2)):
                a,b=p[i],p[j]; x,y=c[k]
                self.assertAlmostEqual(hypot(a[0]-x,a[1]-y),59)
                self.assertGreater((a[0]-x)*(b[0]-a[0])+(a[1]-y)*(b[1]-a[1]),0)
            # Independent analytic projection onto each segment.
            for a,b in zip(p,p[1:]):
                for k,(x,y) in c.items():
                    if k in (u,v): continue
                    dx,dy=b[0]-a[0],b[1]-a[1]; z=dx*dx+dy*dy
                    t=min(1,max(0,((x-a[0])*dx+(y-a[1])*dy)/z)) if z else 0
                    gap=hypot(x-a[0]-t*dx,y-a[1]-t*dy)-59
                    minimum=min(minimum,gap); self.assertGreaterEqual(gap,4-1e-7)
        print('arcs',len(paths),'min unrelated clearance',round(minimum,3))
        return paths
    def test_regression(self): self.check(*fixture())
    def test_obstacle(self): self.check({'a':(0,0),'b':(200,0),'c':(400,0)},[('a','c')])
    def test_invalid(self):
        with self.assertRaises(ValueError): route({'a':(0,0),'b':(10,0)},[('a','b')])
if __name__=='__main__': unittest.main(verbosity=2)
