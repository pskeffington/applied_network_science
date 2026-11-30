"""Degree glyphs for directed observation or communication graphs.

Glyph count excludes self-neighbors; edge presence is independent of weight.
Order follows the supplied vertex mapping, not identifier sorting.
"""
from collections import Counter
from fractions import Fraction
from math import cos, sin, pi, isfinite


def incoming_profile(sectors, edges, target):
    if target not in sectors:
        raise ValueError('unknown target')
    sources = set()
    for u, v, w in edges:
        if u not in sectors or v not in sectors:
            raise ValueError('unknown vertex')
        if type(w) is not int or w < 0:
            raise ValueError('weight must be a nonnegative integer')
        if v == target and u != v:
            sources.add(u)
    ordered = tuple(u for u in sectors if u in sources)
    return ordered, dict(Counter(sectors[u] for u in ordered))


def sector_fractions(counts):
    if any(type(c) is not int or c < 0 for c in counts.values()):
        raise ValueError('counts must be nonnegative integers')
    d = sum(counts.values())
    return {s: Fraction(c, d) for s, c in counts.items() if c} if d else {}


def glyph(sources, radius=48.0, min_gap=12.0):
    """Centered regular polygon or circle, with explicit source-to-port pairs.

    At high degree, replace individual ports by an aggregate circle with d.
    Radius and minimum chord spacing are display units, not physical units.
    """
    if not all(isfinite(x) and x > 0 for x in (radius, min_gap)):
        raise ValueError('positive finite radius and min_gap required')
    sources = tuple(sources)
    d = len(sources)
    if len(set(sources)) != d:
        raise ValueError('sources must be distinct')
    # Adjacent side midpoints are separated by R*sin(2*pi/d).
    gap = radius * sin(2*pi/d) if d >= 3 else (2*radius if d == 2 else float('inf'))
    if d >= 3 and gap >= min_gap:
        corners = tuple((radius*cos(-pi/2+2*pi*i/d), radius*sin(-pi/2+2*pi*i/d)) for i in range(d))
        points = tuple(((x+corners[(i+1)%d][0])/2, (y+corners[(i+1)%d][1])/2) for i,(x,y) in enumerate(corners))
        return {'mode':'polygon', 'degree':d, 'corners':corners, 'ports':tuple(zip(sources,points))}
    if d <= 2 and gap >= min_gap:
        points = tuple((radius*cos(-pi/2+2*pi*i/d), radius*sin(-pi/2+2*pi*i/d)) for i in range(d))
        return {'mode':'circle', 'degree':d, 'corners':(), 'ports':tuple(zip(sources,points))}
    return {'mode':'aggregate', 'degree':d, 'corners':(), 'ports':()}


def polygon_possible(counts):
    """Strict polygon inequality for positive lengths (at least three)."""
    sector_fractions(counts)  # validate counts
    positive = [c for c in counts.values() if c]
    return len(positive) >= 3 and 2*max(positive) < sum(positive)
