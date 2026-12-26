import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, loft, panel, prism, ring, row, save, turned

# The plan is from OpenStreetMap. Heights are measured in a photo.
MARBLE, TILE, DEEP, TRIM, GOLD, LEAD, GLASS, DARK = '#e4ded0', '#4f8fae', '#2f5f8c', '#dfe6e2', '#dca52a', '#8f969a', '#3d6f92', '#33434f'
HALF = 24.6
DRUM = 11.2


def octagon(half):
    return ring(half / math.cos(math.pi / 8), 8, 22.5)


def level(half, z):
    return [(x, y, z) for x, y in octagon(half)]


marble = [prism(octagon(HALF), -2, 5.4)]
tile = [prism(octagon(HALF), 5.4, 10.6), turned([(0, 15), (DRUM, 15), (DRUM, 20.4), (0, 20.4)])]
deep = [prism(octagon(HALF + 0.08), 10.6, 11.9), turned([(0, 18.9), (DRUM + 0.1, 18.9), (DRUM + 0.1, 20), (0, 20)])]
trim = [prism(octagon(HALF + 0.2), z, z + 0.25) for z in (5.3, 10.45, 11.9)]
trim += [turned([(0, z), (DRUM + 0.3, z), (DRUM + 0.3, z + 0.3), (0, z + 0.3)]) for z in (16, 20.2)]
lead = [loft([level(HALF - 0.6, 11.6), level(DRUM - 0.5, 16.4)])]
glass = around(panel(1.1, 16.9, 18.6, DRUM + 0.12, turn=11.25), 16)

for x in (-8.4, -5.6, -2.8, 0, 2.8, 5.6, 8.4):
    trim += [part for side in row(panel(2.2, 5.9, 10.2, HALF + 0.1), [(x, 0)]) for part in around(side, 8)]
    glass += [part for side in row(panel(1.6, 6.2, 9.9, HALF + 0.16), [(x, 0)]) for part in around(side, 8)]
    lead += [part for side in row(panel(2, 1, 4.7, HALF + 0.05, arched=False), [(x, 0)]) for part in around(side, 8)]

# The four porches
marble += around(box(13, 3.2, 5, 5.9, (0, -HALF - 1.6)))
tile += around(panel(5, 5, 8.4, HALF + 3.2, thick=3.2))
trim += around(panel(4.2, 0, 7.8, HALF + 3.26))
dark = around(panel(3.4, 0, 7.3, HALF + 3.32))
for x in (-6, -4.3, -2.7, 2.7, 4.3, 6):
    marble += around(turned([(0.32, 0), (0.28, 5), (0, 5)], 10, (x, -HALF - 2.8)))

curve = [(11.4, 20.4), (11.8, 22), (11.6, 24.2), (10.8, 26.6), (9.3, 28.9), (7, 30.9), (4, 32.4), (1.4, 33), (0, 33.1)]
gold = [turned(curve, 64)]
gold += [turned([(0.5, 32.9), (0.25, 33.6), (0.7, 34.1), (0.2, 34.6), (0.45, 34.9), (0, 35.4)], 12)]
circle = [(0.75 * math.sin(a), 0, 36 - 0.75 * math.cos(a)) for a in np.radians(np.linspace(-160, 160, 17))]
gold += [beam(a, b, 0.2) for a, b in zip(circle, circle[1:])]

save(__file__, {MARBLE: marble, TILE: tile, DEEP: deep, TRIM: trim, GOLD: gold, LEAD: lead, GLASS: glass, DARK: dark}, turn=8)
