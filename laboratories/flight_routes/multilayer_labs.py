"""Chapter 10 offline examples for typed multilayer aviation networks.

These helpers encode teaching models only. No radio, NASA, provider, or live
flight network is contacted or inferred.
"""
from dataclasses import dataclass
from math import isfinite, prod


@dataclass(frozen=True)
class Edge:
    source: tuple[str, str]
    target: tuple[str, str]
    relation: str
    quantity: float
    unit: str
    start: int | None = None
    end: int | None = None

    def __post_init__(self):
        if len(self.source) != 2 or len(self.target) != 2:
            raise ValueError("nodes must be (entity, layer) pairs")
        if not self.relation or not self.unit:
            raise ValueError("relation and unit are required")
        if not isfinite(self.quantity) or self.quantity < 0:
            raise ValueError("edge quantity must be finite and nonnegative")
        if (self.start is None) != (self.end is None):
            raise ValueError("time window requires both start and end")
        if self.start is not None and self.end <= self.start:
            raise ValueError("time window must have positive duration")


def supra_adjacency(nodes, edges, relation, unit="binary"):
    """Build row-source adjacency on explicitly present entity-layer nodes."""
    nodes = tuple(nodes)
    if len(set(nodes)) != len(nodes):
        raise ValueError("duplicate node-layer tuple")
    index = {node: i for i, node in enumerate(nodes)}
    matrix = [[0 for _ in nodes] for _ in nodes]
    for edge in edges:
        if edge.relation != relation:
            continue
        if edge.source not in index or edge.target not in index:
            raise ValueError("edge endpoint missing from declared node-layer set")
        if edge.unit != unit:
            raise ValueError("incompatible relation or quantity units")
        matrix[index[edge.source]][index[edge.target]] += edge.quantity
    return matrix


def block(matrix, rows, cols):
    """Extract a rectangular matrix block by index lists."""
    return [[matrix[i][j] for j in cols] for i in rows]


def walk_count(adjacency, source, target, hops):
    """Count directed walks of exactly `hops` in a binary/small integer matrix."""
    if hops < 0 or not (0 <= source < len(adjacency) and 0 <= target < len(adjacency)):
        raise ValueError("valid vertices and nonnegative hop count required")
    vector = [0] * len(adjacency)
    vector[source] = 1
    for _ in range(hops):
        vector = [sum(vector[i] * adjacency[i][j] for i in range(len(vector)))
                  for j in range(len(vector))]
    return vector[target]


def store_forward_latency(links, message_bits, queue_processing_seconds=0.0):
    """Compute serial transmission + supplied propagation + shared delays."""
    if not isfinite(message_bits) or message_bits < 0:
        raise ValueError("message size must be finite and nonnegative bits")
    if not isfinite(queue_processing_seconds) or queue_processing_seconds < 0:
        raise ValueError("queue/processing delay must be nonnegative seconds")
    total = queue_processing_seconds
    for propagation_seconds, rate_bits_per_second in links:
        if (not isfinite(propagation_seconds) or propagation_seconds < 0 or
                not isfinite(rate_bits_per_second) or rate_bits_per_second <= 0):
            raise ValueError("propagation must be nonnegative seconds and rate positive bit/s")
        total += propagation_seconds + message_bits / rate_bits_per_second
    return total


def bottleneck_rate(rates_bits_per_second):
    """Upper bound on steady serial-path throughput with compatible framing."""
    rates = tuple(rates_bits_per_second)
    if not rates or any(not isfinite(rate) or rate <= 0 for rate in rates):
        raise ValueError("one or more positive finite bit/s rates required")
    return min(rates)


def series_success(probabilities):
    """Joint success only under the explicit mutual-independence assumption."""
    probabilities = tuple(probabilities)
    if not probabilities or any(not isfinite(p) or not 0 <= p <= 1 for p in probabilities):
        raise ValueError("one or more probabilities in [0, 1] required")
    return prod(probabilities)


def independent_parallel_success(probabilities):
    """At-least-one success for independent alternatives with no shared failure."""
    probabilities = tuple(probabilities)
    if not probabilities or any(not isfinite(p) or not 0 <= p <= 1 for p in probabilities):
        raise ValueError("one or more probabilities in [0, 1] required")
    return 1 - prod(1 - p for p in probabilities)


def shared_dependency_success(shared_probability, branch_probabilities):
    """Illustrate alternatives behind one required shared component."""
    if not isfinite(shared_probability) or not 0 <= shared_probability <= 1:
        raise ValueError("shared probability must be in [0, 1]")
    return shared_probability * independent_parallel_success(branch_probabilities)


def time_respecting_path(edges, source, target, start_time):
    """Reachability over directed contact windows; waiting is allowed.

    Edge windows are half-open [start, end); a transition can be taken when
    current time <= start, and arrival advances to the window end. This is a
    simple store-forward contact abstraction, not a physical link scheduler.
    """
    if source == target:
        return (source,)
    reachable = {source: (start_time, (source,))}
    changed = True
    while changed:
        changed = False
        for edge in sorted(edges, key=lambda e: (e.start if e.start is not None else -1,
                                                  e.end if e.end is not None else -1)):
            if edge.start is None or edge.source not in reachable:
                continue
            current_time, path = reachable[edge.source]
            if current_time <= edge.start:
                arrival = edge.end
                old = reachable.get(edge.target)
                if old is None or arrival < old[0]:
                    reachable[edge.target] = (arrival, path + (edge.target,))
                    changed = True
    return reachable[target][1] if target in reachable else None


def documented_chain():
    """Four-node logical teaching diagram of the public NASA example."""
    nodes = (("ISS", "space"), ("TDRS", "space"),
             ("White Sands", "ground"), ("Johnson Space Center", "processing"))
    edges = (Edge(nodes[0], nodes[1], "modeled_data_path", 1, "binary"),
             Edge(nodes[1], nodes[2], "modeled_data_path", 1, "binary"),
             Edge(nodes[2], nodes[3], "modeled_data_path", 1, "binary"))
    return nodes, edges


def fictional_boston_delivery():
    """Fictional observation-to-delivery pipeline with separate relation layers."""
    aircraft = ("fictional aircraft", "observation")
    receiver = ("Boston-area receiver", "observation")
    decoder = ("local decoder", "processing")
    database = ("research database", "processing")
    terrestrial = ("terrestrial service", "communication")
    relay = ("commercial relay", "communication")
    gateway = ("provider gateway", "communication")
    endpoint = ("fictional research endpoint", "processing")
    nodes = (aircraft, receiver, decoder, database, terrestrial, relay, gateway, endpoint)
    edges = (
        Edge(aircraft, receiver, "observed_broadcast", 1, "binary"),
        Edge(receiver, decoder, "processing_input", 1, "binary"),
        Edge(decoder, database, "processing_output", 1, "binary"),
        Edge(database, terrestrial, "synthetic_delivery", 1, "binary"),
        Edge(terrestrial, endpoint, "synthetic_delivery", 1, "binary"),
        Edge(database, relay, "synthetic_delivery", 1, "binary"),
        Edge(relay, gateway, "synthetic_delivery", 1, "binary"),
        Edge(gateway, endpoint, "synthetic_delivery", 1, "binary"),
    )
    return nodes, edges
