import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, loft, panel, prism, row, save, turned

# The hall is 13.9 by 20.7 m with its round end, from OpenStreetMap. Heights are measured in a photo.
GOLD, DEEP, MARBLE, INLAY, DARK = '#e0aa2e', '#b7841f', '#f0ede5', '#b9a98e', '#4d3a1c'
FLOOR = 0.9


def hall(out=0.0):
    """A rectangle with half a hexagon at the end away from the bridge."""
    w = 6.4 + out
    return [(-w, -9.8 - out), (w, -9.8 - out), (w, 3.4), (3.4 + out / 2, 9.8 + out), (-3.4 - out / 2, 9.8 + out), (-w, 3.4)]


def lotus(at, r, z, tall, lobes=16):
    """A dome with ribs, wider in the middle than at the foot."""
    rings = []
    for wide, high in ((0.86, 0), (1, 0.16), (1.02, 0.32), (0.92, 0.52), (0.68, 0.7), (0.36, 0.84), (0.14, 0.93), (0.05, 1)):
        angles = np.arange(lobes * 4) * 2 * math.pi / (lobes * 4)
        ribs = r * wide * (0.95 + 0.05 * np.abs(np.cos(lobes * angles / 2)))
        rings.append(np.column_stack([at[0] + ribs * np.cos(angles), at[1] + ribs * np.sin(angles), np.full_like(angles, z + tall * high)]))
    top = z + tall
    spike = turned([(0.06 * r, top - 0.1), (0.12 * r, top + 0.12 * r), (0.04 * r, top + 0.3 * r), (0.1 * r, top + 0.42 * r), (0, top + 0.75 * r)], 8, at)
    return [loft(rings), spike]


def pavilion(at, r, z):
    """A small dome on eight posts."""
    posts = row(box(0.22, 0.22, z, z + 2), [(at[0] + r * math.cos(a), at[1] + r * math.sin(a)) for a in np.radians(np.arange(22.5, 360, 45))])
    eave = turned([(0, z + 2), (r * 1.5, z + 1.9), (r * 1.15, z + 2.35), (0, z + 2.35)], 8, at)
    return [turned([(0, z), (r * 1.2, z), (r * 1.2, z + 0.35), (0, z + 0.35)], 8, at), *posts, eave, *lotus(at, r * 1.05, z + 2.35, r * 1.25, 8)]


marble = [prism(hall(4), -3, FLOOR), prism(hall(), FLOOR, 3.7), box(6.4, 62, -3, FLOOR, (0, -43))]
inlay = [prism(hall(0.06), 1.1, 1.4), prism(hall(0.06), 3.3, 3.6), prism(hall(4.1), 0.5, FLOOR + 0.02, [hall(3.6)])]
gold = [prism(hall(), 3.7, 9), prism(hall(), 9, 9.7, [hall(-0.35)])]
deep = [prism(hall(out), z, z + thick) for out, z, thick in ((0.25, 3.65, 0.25), (0.75, 6.6, 0.16), (0.3, 6.76, 0.2), (0.6, 8.7, 0.16), (0.2, 9.55, 0.2))]
dark = []

for z, tall, arched in ((1, 2.5, True), (4.3, 1.9, True), (7, 1.35, False)):
    for y in (-7.9, -4.7, -1.5, 1.6):
        for turn, x in ((90, y), (270, -y)):
            for width, out, where in ((1.5, 6.44, inlay if z < 3 else deep), (1.05, 6.5, dark)):
                part = panel(width, z, z + tall - (0 if width > 1.2 else 0.2), out, arched=arched)
                part = row(part, [(x, 0)])[0]
                where.append(part.apply_transform([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]] if turn == 90 else [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))
    for x in (-4.4, 0, 4.4):
        wide = 2.4 if x == 0 and z < 3 else 1.3
        deep += row(panel(wide + 0.5, z, z + tall, 9.86, arched=arched), [(x, 0)])
        dark += row(panel(wide, z, z + tall - 0.2, 9.92, arched=arched), [(x, 0)])
    for x in (-2, 0, 2):
        dark += row(panel(1, z, z + tall - 0.2, 9.88, turn=180, arched=arched), [(x, 0)])

for z, tall, arched in ((1, 2.5, True), (4.3, 1.9, True), (7, 1.35, False)):
    for side, turn in ((1, 115.1), (-1, 244.9)):
        for shift in (-1.7, 1.7):
            at = (side * (4.9 - 0.424 * shift), 6.6 + 0.905 * shift)
            (inlay if z < 3 else deep).append(panel(1.5, z, z + tall, 0.05, at, turn, arched))
            dark.append(panel(1.05, z, z + tall - 0.2, 0.1, at, turn, arched))

# The roof: the big dome, four corner pavilions and a row of small domes
gold += [box(8.4, 8.4, 9, 10.6, (0, -2)), box(9, 9, 10.5, 10.75, (0, -2)), *lotus((0, -2), 3.5, 10.7, 3.9)]
for at in ((-5, -8.4), (5, -8.4), (-5, 4), (5, 4)):
    gold += pavilion(at, 1.15, 9.2)
small = lotus((0, 0), 0.36, 9.7, 0.6, 6)
places = [(x, y) for y in (-9.6, 3.2) for x in np.arange(-3, 3.1, 1.2)] + [(x, y) for x in (-6.2, 6.2) for y in np.arange(-6.6, 2.4, 1.25)]
gold += [part for shape in small for part in row(shape, places)]
gold += [part for shape in lotus((0, 0), 0.7, 10.7, 1) for part in row(shape, [(x, y) for x in (-3.8, 3.8) for y in (-5.8, 1.8)])]

# The bridge with its lamps, and the railing around the hall
for y in np.arange(-72, -14, 4.8):
    for x in (-3, 3):
        marble.append(box(0.5, 0.5, FLOOR, FLOOR + 1.5, (x, y)))
        gold += [turned([(0.12, FLOOR + 1.5), (0.12, FLOOR + 3), (0.42, FLOOR + 3.1), (0.42, FLOOR + 3.7), (0, FLOOR + 4.3)], 8, (x, y))]
for x in (-3, 3):
    marble.append(box(0.18, 58, FLOOR + 0.2, FLOOR + 1.1, (x, -43)))
marble.append(prism(hall(3.8), FLOOR + 0.1, FLOOR + 1, [hall(3.6)]))

save(__file__, {GOLD: gold, DEEP: deep, MARBLE: marble, INLAY: inlay, DARK: dark}, turn=238)
