"""Shapes that many monuments in Delhi share. The rules are the same as in shapes.py."""

import math

import numpy as np
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient

from shapes import around, box, dome, front, panel, prism, ring, turned


def arch(width, bottom, top, rise=0.55):
    """The outline of a pointed arch, for front."""
    w, high = width / 2, rise * width
    curve = [(x, 0.7 * math.sqrt(1 - x * x) + 0.3 * (1 - abs(x))) for x in np.cos(np.radians(np.linspace(0, 180, 13)))]
    return [(-w, bottom), (w, bottom), *[(w * x, top - high + high * y) for x, y in curve]]


def niche(width, bottom, top, out, at=(0, 0), turn=0, x=0, thick=0.12):
    """A pointed arch on a wall, x metres to the side."""
    return front([(a + x, b) for a, b in arch(width, bottom, top)], out, thick, at, turn)


def onion(radius, bottom, height, at=(0, 0), sides=32, bulge=1.06):
    """A dome that is wider above its foot and ends in a point."""
    profile = [(1, 0), (bulge, 0.16), (bulge * 1.01, 0.3), (0.96, 0.46), (0.8, 0.64), (0.56, 0.8), (0.28, 0.92), (0.08, 0.98), (0, 1)]
    return turned([(radius * r, bottom + height * z) for r, z in profile], sides, at)


def finial(bottom, height, at=(0, 0), thick=0.12):
    """The metal point on a dome."""
    profile = [(0.8, 0), (1, 0.05), (0.3, 0.12), (1, 0.25), (1, 0.33), (0.25, 0.42), (0.7, 0.52), (0.2, 0.62), (0, 1)]
    return turned([(height * thick * r, bottom + height * z) for r, z in profile], 10, at)


def chhatri(width, bottom, height, at=(0, 0), posts=8, sides=16):
    """A small open pavilion, as (its body, its dome)."""
    x, y = at
    r = width / 2
    body = [
        box(r * 0.22, r * 0.22, bottom, bottom + height * 0.5, (x + a, y + b))
        for a, b in ring(r * 0.8, posts, 180 / posts)
    ]
    body.append(turned([(0, 0), (r, 0), (r, 0.05), (r * 1.25, 0.03), (r * 0.9, 0.1), (r * 0.8, 0.14), (0, 0.14)], sides))
    body[-1].apply_scale([1, 1, height]).apply_translation([x, y, bottom + height * 0.47])
    body.append(turned([(r * 0.95, bottom), (r * 0.95, bottom + height * 0.05), (0, bottom + height * 0.05)], sides, at))
    return body, [dome(r * 0.8, bottom + height * 0.6, height * 0.32, sides, at), finial(bottom + height * 0.9, height * 0.18, at)]


def battlements(start, end, bottom, height, width=1.0, thick=0.5, gap=0.45):
    """A row of merlons along a wall."""
    (x, y), (u, v) = start, end
    long = math.hypot(u - x, v - y)
    count = max(1, round(long / (width + gap)))
    w = width / 2
    shape = [(-w, bottom), (w, bottom), (w, bottom + height * 0.65), (0, bottom + height), (-w, bottom + height * 0.65)]
    turn = math.degrees(math.atan2(v - y, u - x))
    return [
        front(shape, thick / 2, thick, (x + (u - x) * (i + 0.5) / count, y + (v - y) * (i + 0.5) / count), turn)
        for i in range(count)
    ]


def crown(corners, bottom, height, **sizes):
    """Battlements all around an outline."""
    return [m for a, b in zip(corners, [*corners[1:], corners[0]]) for m in battlements(a, b, bottom, height, **sizes)]


def verandah(radius, foot, top, eave, bay, arches=3, buttress=1.4):
    """The open walk around a tomb with eight sides, as (stone, shade)."""
    flat = radius * math.cos(math.pi / 8)
    stone = [prism(ring(radius, 8, 22.5), foot, top), prism(ring(radius + eave, 8, 22.5), top - 0.5, top - 0.2)]
    shade = []
    for side in range(8):
        for i in range(arches):
            shade.append(niche(bay * 0.72, foot + 0.2, top - 1.6, flat + 0.06, turn=45 * side, x=(i - (arches - 1) / 2) * bay))
    for x, y in ring(radius, 8, 22.5):
        stone.append(turned([(buttress, foot), (buttress * 0.65, top - 0.5), (0, top - 0.5)], 6, (x, y)))
    return stone, shade


def four(shapes):
    """The same shapes on all four sides."""
    return [m for shape in shapes for m in around(shape)]


def windows(corners, width, bottom, top, gap, out=0.08, shortest=8, arched=False):
    """The same window along all long walls of an outline, which goes against the clock."""
    shapes = []
    for (x, y), (u, v) in zip(corners, [*corners[1:], corners[0]]):
        long = math.hypot(u - x, v - y)
        if long < shortest:
            continue
        count = max(1, round((long - gap / 2) / gap))
        turn = math.degrees(math.atan2(v - y, u - x))
        for i in range(count):
            t = (i + 0.5) / count
            shapes.append(panel(width, bottom, top, out, (x + (u - x) * t, y + (v - y) * t), turn, arched))
    return shapes


def grown(corners, by):
    """An outline that is bigger by some metres, or smaller."""
    return list(orient(Polygon(corners).buffer(by, join_style='mitre')).exterior.coords)[:-1]
