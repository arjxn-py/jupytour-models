import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

sys.path.append(str(Path(__file__).parents[2]))
from shapes import beam, box, prism, ring, row, save, tube, turned

# 451.9 m high. The plan and the steps of the towers are from OpenStreetMap, and the bridge from the English Wikipedia.
STEEL, GLASS = '#c3c9cc', '#647783'
APART = 107.1
STEPS = [(240, 54.9), (295, 50.3), (325, 45), (355, 35.6), (370, 23.8), (380, 14.8), (390, 10.8), (401, 6.8)]


def star(wide):
    """Two squares, with a small circle in each of the eight corners between them."""
    side = wide / 2 / math.sqrt(2)
    corners = [Polygon(ring(wide / 2, 4, turn)) for turn in (0, 45)]
    circles = [Point(p).buffer(side * 0.26, quad_segs=2) for p in ring(side * 1.02, 8, 22.5)]
    return list(unary_union(corners + circles).exterior.coords)[:-1]


steel, glass = [], []
low = -3
for high, wide in STEPS:
    glass.append(prism(star(wide), low, high))
    floors = np.arange(max(low, 0), high - 1, 5.6 if high <= 355 else 3.4)
    steel += [prism(star(wide * 1.012), z, z + (2.6 if high <= 355 else 1.7)) for z in floors]
    steel.append(prism(star(wide * 1.02), high - 1.4, high))
    low = high
steel.append(turned([(2.6, 401), (1.4, 409), (0.6, 414), (0.45, 440), (0, 451.9)], 16))
steel.append(turned([(2.9 * math.sin(a), 412 - 2.9 * math.cos(a)) for a in np.linspace(0, math.pi, 11)], 20))

towers = {STEEL: steel, GLASS: glass}
parts = {colour: [part for shape in shapes for part in row(shape, [(-APART / 2, 0), (APART / 2, 0)])] for colour, shapes in towers.items()}

# The lower round towers behind
for x in (4.4 - APART / 2, APART / 2 - 5.2):
    parts[GLASS] += [prism(ring(11.2, 24), -3, 185), box(11, 22, -3, 175, (x, 26))]
    parts[GLASS][-2].apply_translation([x, 42.8, 0])
    for z in np.arange(0, 184, 5.6):
        parts[STEEL] += row(prism(ring(11.35, 24), z, z + 2.6), [(x, 42.8)])
        parts[STEEL] += [box(11.3, 22, z, z + 2.6, (x, 26))] if z < 172 else []

# The bridge, on two legs of 51 m
parts[STEEL] += [box(58.4, 5.4, z, z + 1.1) for z in (170, 174, 178)]
parts[GLASS] += [box(58.4, 5, 171, 178)]
for y in (-1.6, 1.6):
    for side in (-1, 1):
        parts[STEEL].append(tube([(side * 27, y, 126.5), (side * 1.2, y, 170)], [0.65, 0.65], 10))
parts[STEEL].append(box(4, 5, 168.6, 170))
parts[GLASS].append(box(60, 12, -3, 18))
parts[STEEL] += [box(60.3, 12.3, z, z + 1.2) for z in (4, 9, 14, 17.4)]

save(__file__, parts, turn=40.6)
