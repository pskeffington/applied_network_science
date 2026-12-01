"""Chapter 8: synthetic spatial and temporal teaching laboratories."""
import json
import math
from dataclasses import dataclass
from collections import defaultdict, deque
from enriched import distance

def planar(a,b):
    if len(a)!=len(b) or len(a) not in (2,3) or not all(math.isfinite(x) for x in (*a,*b)):
        raise ValueError("Expected finite coordinates in common 2D or 3D Cartesian frame")
    return math.dist(a,b)

def elapsed_hours(km,speed_kmh):
    if not math.isfinite(km) or not math.isfinite(speed_kmh) or km<0 or speed_kmh<=0:
        raise ValueError("Invalid distance or speed")
    return km/speed_kmh

def spherical_oracle(lat1,lon1,lat2,lon2):
    """Central angle from dot/cross products of unit sphere vectors."""
    def unit(lat,lon):
        if not (-90<=lat<=90 and -180<=lon<=180):
            raise ValueError("Invalid geographic coordinates")
        p,l=map(math.radians,(lat,lon))
        return math.cos(p)*math.cos(l),math.cos(p)*math.sin(l),math.sin(p)
    a,b=unit(lat1,lon1),unit(lat2,lon2)
    cross=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    return 6371.0088*math.atan2(math.hypot(*cross),sum(x*y for x,y in zip(a,b)))

@dataclass(frozen=True)
class Leg:
    origin: str
    destination: str
    departure: int
    arrival: int
    def __post_init__(self):
        if not self.origin or not self.destination or self.origin==self.destination:
            raise ValueError("Invalid endpoints")
        if type(self.departure) is not int or type(self.arrival) is not int or not 0<=self.departure<self.arrival:
            raise ValueError("Strictly positive leg duration; integer minutes on common UTC timeline")

def validate_query(start,transfer):
    if type(start) is not int or type(transfer) is not int or min(start,transfer)<0:
        raise ValueError("Nonnegative integer start and transfer minutes required")

def earliest_arrivals(legs,source,start,transfer):
    """Chronological scan; transfer delay applies after arrival, not initial boarding."""
    validate_query(start,transfer)
    earliest={source:start}
    ready={source:start}
    for leg in sorted(legs,key=lambda l:l.departure):
        if ready.get(leg.origin,math.inf)<=leg.departure:
            earliest[leg.destination]=min(earliest.get(leg.destination,math.inf),leg.arrival)
            ready[leg.destination]=min(ready.get(leg.destination,math.inf),leg.arrival+transfer)
    return earliest

def expanded_graph(legs,source,start,transfer):
    """Event-state DAG: distinguish boarding-ready states from arrival states."""
    validate_query(start,transfer)
    times=defaultdict(set)
    times[source].add(start)
    graph=defaultdict(set)
    for leg in legs:
        times[leg.origin].add(leg.departure)
        times[leg.destination].add(leg.arrival+transfer)
        dep=(leg.origin,leg.departure,"ready")
        arr=(leg.destination,leg.arrival,"arrival")
        nxt=(leg.destination,leg.arrival+transfer,"ready")
        graph[dep].add(arr)
        graph[arr].add(nxt)
    for u,ts in times.items():
        ordered=sorted(ts)
        for t in ordered:
            graph[(u,t,"ready")]
        for a,b in zip(ordered,ordered[1:]):
            graph[(u,a,"ready")].add((u,b,"ready"))
    return dict(graph)

def event_key(node):
    # Arrival precedes ready at equal timestamps, allowing zero transfer without cycles.
    return node[1], 0 if node[2]=="arrival" else 1

def expanded_oracle(legs,source,start,transfer):
    graph=expanded_graph(legs,source,start,transfer)
    if any(event_key(u)>=event_key(v) for u,vs in graph.items() for v in vs):
        raise AssertionError("Event graph ordering violated")
    root=(source,start,"ready")
    seen={root}
    q=deque([root])
    earliest={source:start}
    while q:
        u=q.popleft()
        for v in graph.get(u,()):
            if v not in seen:
                seen.add(v)
                q.append(v)
            if v[2]=="arrival":
                earliest[v[0]]=min(earliest.get(v[0],math.inf),v[1])
    return earliest

def static_reachable(legs,source):
    adj=defaultdict(set)
    for leg in legs:
        adj[leg.origin].add(leg.destination)
    seen={source}
    q=deque([source])
    while q:
        for v in adj[q.popleft()]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen

def contacts(vertices,slices,source):
    """One instantaneous traversal per slice, unlimited waiting, simultaneous update."""
    vertices=set(vertices)
    if source not in vertices:
        raise ValueError("Unknown source")
    reachable={source}
    for edges in slices:
        edges=list(edges)
        if any(a not in vertices or b not in vertices for a,b in edges):
            raise ValueError("Unknown contact endpoint")
        reachable |= {b for a,b in edges if a in reachable}
    return reachable

def observed_edges(events,start,end):
    """Half-open reception window [start,end); counts are records, not transmissions."""
    if not start<=end:
        raise ValueError("Invalid window")
    return {(a,r) for a,r,t in events if start<=t<end}

def summarize():
    legs=[Leg("BOS","ORD",720,870),Leg("ORD","SFO",880,1150),Leg("ORD","SFO",930,1200)]
    results={}
    for transfer in (10,30):
        a=earliest_arrivals(legs,"BOS",720,transfer)
        assert a==expanded_oracle(legs,"BOS",720,transfer)
        results[str(transfer)]=a
    return {"scope":"Synthetic teaching fixtures only; minutes on common UTC day",
            "planar_km":planar((0,0),(300,400)),
            "elapsed_hours":elapsed_hours(500,500),
            "spherical_antimeridian_km":spherical_oracle(0,179,0,-179),
            "static_reachable":sorted(static_reachable(legs,"BOS")),
            "earliest_arrivals_by_transfer_minutes":results,
            "chronological_contact_example":sorted(contacts("ABC",[[("B","C")],[("A","B")]],"A"))}

if __name__=="__main__":
    print(json.dumps(summarize(),indent=2))
