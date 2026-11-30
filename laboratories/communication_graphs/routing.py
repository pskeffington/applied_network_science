"""Fixed-center circular-envelope router; paths attach radially."""
from math import hypot, cos, sin, pi, atan2, isfinite
from heapq import heappush, heappop
from itertools import combinations


def distance(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    z=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/z)) if z else 0
    return hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)


def route(centers, edges, radius=59, clearance=4):
    if not isfinite(radius) or not isfinite(clearance) or radius<=0 or clearance<=0:
        raise ValueError('invalid geometry')
    if any(len(p)!=2 or not all(isfinite(x) for x in p) for p in centers.values()):
        raise ValueError('invalid center')
    R=radius+clearance
    if any(hypot(a[0]-b[0],a[1]-b[1])<=2*(R+4) for a,b in combinations(centers.values(),2)):
        raise ValueError('overlapping routing envelopes')
    result={}
    for u,v in dict.fromkeys(edges):
        if u==v or u not in centers or v not in centers: raise ValueError('invalid edge')
        a,b=centers[u],centers[v]
        theta=atan2(b[1]-a[1],b[0]-a[0])
        def radial(p,t,r): return (p[0]+r*cos(t),p[1]+r*sin(t))
        start=radial(a,theta,radius); end=radial(b,theta+pi,radius)
        s=radial(a,theta,R+4); t=radial(b,theta+pi,R+4)
        points=[s,t]+[radial(p,i*pi/8,R+4) for p in centers.values() for i in range(16)]
        adj=[[] for _ in points]
        for i,j in combinations(range(len(points)),2):
            x,y=points[i],points[j]
            if all(distance(p,x,y)>=R-1e-8 for p in centers.values()):
                w=hypot(x[0]-y[0],x[1]-y[1]); adj[i].append((j,w)); adj[j].append((i,w))
        d={0:0}; prev={}; q=[(0,0)]
        while q:
            cost,i=heappop(q)
            if cost!=d[i]: continue
            if i==1: break
            for j,w in adj[i]:
                if cost+w<d.get(j,float('inf')):
                    d[j]=cost+w; prev[j]=i; heappush(q,(d[j],j))
        if 1 not in d: raise ValueError('no sampled visibility route')
        path=[1]
        while path[-1]!=0: path.append(prev[path[-1]])
        result[u,v]=[start]+[points[i] for i in reversed(path)]+[end]
    return result


def fixture():
    centers=dict(zip(('A1','A2','C1','H','R','D','B','C2','Z'),((125,140),(125,330),(125,520),(385,140),(385,330),(385,520),(645,520),(645,140),(645,330))))
    edges=[('A1','R'),('A2','R'),('C1','R'),('A1','H'),('C1','H'),('H','A2'),('H','C2'),('D','B'),('D','C2'),('B','C2')]
    return centers,edges
