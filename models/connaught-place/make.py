import math
import sys
from pathlib import Path

import numpy as np
import trimesh

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, panel, placed, prism, ring, save, turned

# The rings, the roads and the 63 m flagpole are from OpenStreetMap. The floors and the columns are measured in photos.
WHITE, LIGHT, SHADE, GLASS, SIGN, ROOF = '#eeebe2', '#fbf9f3', '#cfcabd', '#3c4650', '#4a4038', '#b9b3a6'
SAFFRON, CLOTH, GREEN, NAVY, POLE = '#ff671f', '#ffffff', '#046a38', '#06038d', '#d9dcde'
# Bearings of the roads. Between 184 and 242 there is no building, only Palika Bazaar below the ground.
BLOCKS = [(3, 33), (33, 62), (62, 124), (124, 184), (242, 303), (303, 363)]
ROAD = 13

parts = {colour: [] for colour in (WHITE, LIGHT, SHADE, GLASS, SIGN, ROOF, SAFFRON, CLOTH, GREEN, NAVY, POLE)}


def spot(radius, bearing):
    return radius * math.sin(math.radians(bearing)), radius * math.cos(math.radians(bearing))


def arc(near, far, start, end, low, high):
    """A part of a ring, between two bearings."""
    bearings = np.linspace(start, end, max(3, round((end - start) * math.radians(far) / 5)))
    return prism([spot(near, b) for b in bearings] + [spot(far, b) for b in bearings[::-1]], low, high)


def facing(shape, radius, bearing, inwards):
    """A shape made for a wall that faces south, put on the ring."""
    return placed([shape], (*spot(radius, bearing), 0), (0 if inwards else 180) - bearing)[0]


column = [
    box(1.25, 1.25, 0.3, 0.75),
    turned([(0.5, 0.75), (0.41, 4.55), (0.58, 4.9)], 8),
]


def street(front, start, end, inwards):
    """The white front of a block: columns, shops behind them, and tall windows above."""
    way = 1 if inwards else -1
    deep = lambda a, b: sorted((front + way * a, front + way * b))
    step = math.degrees((3.7 if inwards else 5) / front)
    count = max(2, round((end - start) / step))
    step = (end - start) / count
    parts[SHADE].append(arc(*deep(-0.7, 4), start, end, -4, 0.3))
    parts[LIGHT].append(arc(*deep(-0.45, 4), start, end, 4.9, 6.2))
    parts[WHITE].append(arc(*deep(0.1, 4), start, end, 6.2, 11.2))
    parts[LIGHT].append(arc(*deep(-0.9, 4), start, end, 11.2, 11.7))
    parts[LIGHT].append(arc(*deep(-0.1, 0.3), start, end, 11.7, 12.7))
    for i in range(count + 1):
        parts[LIGHT] += [facing(shape.copy(), front, start + i * step, inwards) for shape in column]
    for i in range(count):
        middle = start + (i + 0.5) * step
        parts[GLASS].append(facing(panel(1.7, 7.1, 10.2, 0.06, arched=False), front + way * 0.1, middle, inwards))
        parts[LIGHT].append(facing(panel(2.2, 10.35, 10.65, 0.2, arched=False), front + way * 0.1, middle, inwards))
        parts[GLASS if i % 4 else SIGN].append(facing(panel(2.9, 0.4, 3.9, 0.06, arched=False), front + way * 4, middle, inwards))
        if i % 3 == 0:
            parts[SIGN].append(facing(panel(2.8, 5.15, 5.95, 0.06, arched=False), front - way * 0.45, middle, inwards))


def block(start, end, front, back, inwards):
    near, far = sorted((front, back))
    clear = math.degrees(ROAD / near)
    start, end = start + clear, end - clear
    way = 1 if inwards else -1
    corner = math.degrees(8 / front)
    parts[WHITE].append(arc(*sorted((front + way * 4, back)), start, end, -4, 11.2))
    parts[ROOF].append(arc(*sorted((front + way * 0.3, back)), start, end, 11.2, 11.5))
    street(front, start + corner, end - corner, inwards)
    # The corners are closed, a little higher, and have an arch on each side.
    for low, high in ((start, start + corner), (end - corner, end)):
        parts[WHITE].append(arc(*sorted((front - way * 0.8, back)), low, high, -4, 13.2))
        parts[LIGHT].append(arc(*sorted((front - way * 1.6, back + way * 0.4)), low - 0.15, high + 0.15, 13.2, 13.8))
        parts[LIGHT].append(arc(*sorted((front - way * 1.2, back + way * 0.2)), low - 0.08, high + 0.08, 6.0, 6.5))
        middle = (low + high) / 2
        parts[GLASS].append(facing(panel(3, 0.3, 5, 0.08), front - way * 0.8, middle, inwards))
        parts[GLASS].append(facing(panel(2, 7.6, 11, 0.08), front - way * 0.8, middle, inwards))
    # Windows at the back
    count = round(math.radians(end - start) * back / 5)
    for i in range(count):
        middle = start + (i + 0.5) * (end - start) / count
        for low in (1.4, 7.2):
            parts[GLASS].append(facing(panel(1.5, low, low + 2.5, 0.06, arched=False), back, middle, not inwards))


for start, end in BLOCKS:
    block(start, end, 165, 197, inwards=True)
    block(start, end, 308, 284, inwards=False)
    for near, far, high in ((205, 226, 9), (246, 266, 10)):
        clear = math.degrees((ROAD + 4) / near)
        parts[WHITE].append(arc(near, far, start + clear, end - clear, -4, high))
        parts[ROOF].append(arc(near - 0.4, far + 0.4, start + clear, end - clear, high, high + 0.4))

# The flag in Central Park, 27 by 18 m. The wheel has 24 spokes.
x, y = spot(85, 200)
parts[POLE].append(turned([(0.75, -2), (0.7, 4), (0.35, 62.6), (0.5, 62.9), (0, 63.4)], 12, (x, y)))
WIDE, HIGH, TOP = 27, 18, 62


def cloth(along, down, side=0.0):
    wave = math.sin(along * 0.42 - down * 0.06) * 1.3 * min(1, along / 8)
    return x + 0.4 + along * 0.97, y + wave + side, TOP - down - along * 0.05


def sheet(top, bottom):
    columns = 28
    points = [cloth(WIDE * i / columns, d) for i in range(columns + 1) for d in np.linspace(top, bottom, 4)]
    faces = []
    for i in range(columns):
        for j in range(3):
            a, b, c, d = i * 4 + j, i * 4 + j + 1, i * 4 + j + 4, i * 4 + j + 5
            faces += [(a, b, c), (b, d, c), (c, b, a), (c, d, b)]
    return trimesh.Trimesh(points, faces, process=False)


for colour, top in ((SAFFRON, 0), (CLOTH, 6), (GREEN, 12)):
    parts[colour].append(sheet(top, top + 6))
for side in (-0.06, 0.06):
    at = lambda radius, angle: cloth(WIDE / 2 + radius * math.cos(angle), HIGH / 2 + radius * math.sin(angle), side)
    points, faces = [], []

    def strip(corners):
        a = len(points)
        points.extend(corners)
        faces.extend([(a, a + 1, a + 2), (a, a + 2, a + 3), (a + 2, a + 1, a), (a + 3, a + 2, a)])

    turns = np.linspace(0, 2 * math.pi, 49)
    for a, b in zip(turns, turns[1:]):
        strip([at(2.78, a), at(2.78, b), at(2.4, b), at(2.4, a)])
        strip([at(0.55, a), at(0.55, b), at(0, b), at(0, a)])
    for a in turns[:-1:2]:
        strip([at(0.4, a - 0.12), at(2.45, a - 0.02), at(2.45, a + 0.02), at(0.4, a + 0.12)])
    parts[NAVY].append(trimesh.Trimesh(points, faces, process=False))

save(__file__, parts)
