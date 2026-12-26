import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, front, panel, prism, ring, row, save, turned

# 123 m wide and 35 m high. The stupas are placed as in OpenStreetMap, and the terraces as in the satellite photo.
STONE, LIGHT, SHADE, HOLES = '#8a857a', '#a6a094', '#47433d', '#69645a'
BASE = 4
TERRACES = [(53, 4, 8), (47.8, 8, 11.6), (43, 11.6, 15), (38.4, 15, 18.3), (34, 18.3, 21.4)]
ROUNDS = [(27, 22.8, 23.9, 32), (20.6, 24.3, 17.4, 24), (14.4, 25.8, 11.5, 16)]


def outline(half):
    """A square that steps out twice towards the middle of every side."""
    quarter = [(half, 0.42 * half), (half - 2.2, 0.42 * half), (half - 2.2, 0.7 * half), (half - 4.4, 0.7 * half), (half - 4.4, half - 4.4)]
    quarter += [(y, x) for x, y in quarter[-2::-1]]
    points = []
    for _ in range(4):
        points += quarter
        quarter = [(-y, x) for x, y in quarter]
    return points


def bell(r, tall, z=0.0, sides=10):
    curve = [(1.1, 0), (1, 0.12), (0.92, 0.45), (0.4, 0.66), (0.3, 0.74), (0.06, 1)] if sides < 20 else [
        (1.15, 0), (1.15, 0.1), (1, 0.12), (1, 0.3), (0.92, 0.45), (0.72, 0.58), (0.4, 0.66), (0.3, 0.67), (0.3, 0.74), (0.14, 0.76), (0.06, 1)
    ]
    return turned([(0, z), *((r * a, z + tall * b) for a, b in curve), (0, z + tall)], sides)


stone = [prism(outline(61.5), -19, 1.6), prism(outline(60), 1.6, BASE)]
light, shade = [prism(outline(61.8), 1.5, 1.8), prism(outline(60.3), BASE - 0.3, BASE)], []

for half, low, high in TERRACES:
    top = high + 1.1
    stone += [prism(outline(half), low, high), prism(outline(half), high, top, [outline(half - 1.2)])]
    light += [prism(outline(half + 0.3), z, z + 0.3) for z in (low + 0.5, high - 0.4)] + [prism(outline(half + 0.25), top - 0.2, top, [outline(half - 1.4)])]
    spots = np.arange(5.5, 0.92 * half, 5.2)
    for x in [*spots, *-spots]:
        inset = 0 if abs(x) < 0.42 * half else 2.2 if abs(x) < 0.7 * half else 4.4
        niche = box(2, 1.3, high, top + 1.3, (x, -half + inset + 0.6))
        stone += around(niche)
        light += around(row(bell(0.75, 2, top + 1.3, 6), [(x, -half + inset + 0.6)])[0])
        shade += around(row(panel(1, high + 0.5, top + 0.9, half - inset + 0.12, arched=False), [(x, 0)])[0])

# The stairs in the middle of every side, with gates
low, high = (61.5, 0), (33, 21.4)
slope = [(-high[0], high[1]), (-high[0], 0), (-low[0] - 3, 0), (-low[0] - 3, 0.3)]
for turn in (0, 90, 180, 270):
    light.append(front([(-x, z) for x, z in slope], 1.4, 2.8, turn=turn))
    for side in (1.4, -2.2):
        stone.append(front([(high[0], high[1] + 1), (low[0] + 3, 1.2), (low[0] + 3, 0), (high[0], 0)], side + 0.4, 0.8, turn=turn))
for half, floor, _ in TERRACES[1::2]:
    stone += around(box(5, 2.4, floor, floor + 4.8, (0, -half - 0.4))) + around(box(3.2, 2, floor + 4.8, floor + 6.4, (0, -half - 0.4)))
    shade += around(panel(2, floor, floor + 4, half + 1.7))

floor = TERRACES[-1][2]
holes = []
for radius, high, place, count in ROUNDS:
    stone.append(prism(ring(radius, 64), floor - 1, high))
    light.append(turned([(0, high - 0.3), (radius + 0.25, high - 0.3), (radius + 0.25, high), (0, high)], 64))
    stone += around(row(bell(1.65, 3.7, high), [(place, 0)])[0], count)
    holes += around(row(turned([(1.68, high + 0.75), (1.57, high + 1.55)], 10), [(place, 0)])[0], count)
stone.append(bell(6.6, 9.2, 25.8, 48))
light.append(turned([(7.9, 25.8), (7.9, 26.5), (7.4, 27), (0, 27)], 48))

save(__file__, {STONE: stone, LIGHT: light, SHADE: shade, HOLES: holes}, turn=0)
