import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, loft, panel, ring, save, turned

# 72.5 m high, 14.3 m wide at the ground and 2.75 m at the top. The floors are measured in a photo.
STONE, BAND, MARBLE, DARK = '#a8614a', '#c28468', '#ded3c0', '#4a2c25'
FLOORS = [0, 29, 44.5, 57, 64.8, 71.6]
WIDE = [7.15, 5, 3.95, 2.95, 2.1, 1.38]
SIDES = 24 * 6


def flutes(radius, z, kinds):
    points = []
    for i in range(SIDES):
        flute, place = divmod(i, 6)
        place = abs(place / 3 - 1)
        deep = {'round': math.sqrt(1 - place**2), 'sharp': 1 - place}[kinds[flute % len(kinds)]]
        angle = 2 * math.pi * i / SIDES
        r = radius * (0.92 + 0.08 * deep)
        points.append((r * math.cos(angle), r * math.sin(angle), z))
    return points


def wide(z):
    return float(np.interp(z, FLOORS, WIDE))


def belt(z, thick, out):
    r = wide(z) + out
    return turned([(0, z), (r, z), (r - 0.01, z + thick), (0, z + thick)])


stone = [turned([(0, -2), (7.9, -2), (7.9, 0.9), (0, 0.9)], 24)]
for i, kinds in enumerate((('sharp', 'round'), ('round',), ('sharp',))):
    low, high = FLOORS[i], FLOORS[i + 1]
    stone.append(loft([flutes(WIDE[i], low, kinds), flutes(WIDE[i + 1] * 1.03, high, kinds)]))
marble = [turned([(0, 57), (2.95, 57), (2.12, 64.8), (0, 64.8)], 32)]
stone += [turned([(0, 64.8), (2.05, 64.8), (1.4, 71.6), (0, 71.6)], 32), belt(59.4, 1.6, 0.02), belt(62.6, 0.8, 0.02)]
marble += [belt(66.2, 1.1, 0.03), belt(69, 0.7, 0.03)]
band = [belt(z, 1.1, 0.02) for z in (4.5, 9.2, 13.8, 18.4, 23)] + [belt(z, 0.9, 0.02) for z in (34, 39.5, 49.5, 53.5)]

# The balconies
for z, r in zip(FLOORS[1:], WIDE[1:]):
    out = 0.3 + 0.14 * r
    band.append(turned([(r, z - 2.6 * out), (r + 0.35 * out, z - 1.5 * out), (r + 0.75 * out, z - 0.6 * out), (r + out, z)], 48))
    stone.append(turned([(0, z), (r + out, z), (r + out, z + 0.9), (r + out - 0.15, z + 0.9), (r + out - 0.15, z + 0.1), (0, z + 0.1)], 48))

dark = [panel(1.5, 0.9, 4.2, WIDE[0] + 0.05, turn=180)]
for low, high, r in zip(FLOORS[:3], FLOORS[1:], WIDE):
    dark += [panel(0.6, z, z + 1.5, wide(z) + 0.05, turn=turn) for z, turn in ((low + 6, 0), (low + 10, 90), (high - 5, 200))]
dark += around(panel(0.7, 64.9, 66.6, 2.08), 4) + around(panel(0.8, 57.3, 59.3, 2.95), 4)

save(__file__, {STONE: stone, BAND: band, MARBLE: marble, DARK: dark})
