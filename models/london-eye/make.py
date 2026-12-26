import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import beam, box, save, tube

# 135 m high with 32 capsules. The wheel and the feet are from OpenStreetMap and the satellite photo.
WHITE, CABLE, GLASS, DECK = '#eceeee', '#c3cacf', '#74858f', '#8c9094'
HUB, RIM, INNER, CAPSULE = 68, 61.2, 57.2, 64.8
SPOKES = 64


def at(radius, angle, y=0.0):
    return (radius * math.cos(angle), y, HUB + radius * math.sin(angle))


white, cable, glass, deck = [], [], [], []
angles = [2 * math.pi * i / SPOKES for i in range(SPOKES + 1)]
for i, (a, b) in enumerate(zip(angles, angles[1:])):
    white += [beam(at(RIM, a, y), at(RIM, b, y), 0.75) for y in (-3, 3)] + [beam(at(INNER, a), at(INNER, b), 0.75)]
    white += [beam(at(INNER, a), at(RIM, end, y), 0.3) for y in (-3, 3) for end in (a, b)]
    white += [beam(at(RIM, a, -3), at(RIM, a, 3), 0.4), beam(at(RIM, a, -3), at(RIM, b, 3), 0.25)]
    cable.append(beam(at(INNER, a), at(1.6, a, 5 if i % 2 else -5), 0.13))
for i in range(16):
    a = 2 * math.pi * i / 16
    cable += [beam(at(INNER, a), at(1.8, a + turn, y), 0.13) for turn, y in ((1.2, 5), (-1.2, -5))]

for i in range(32):
    x, _, z = at(CAPSULE, 2 * math.pi * (i + 0.5) / 32)
    long = np.array([-3.9, -3.3, -2, 0, 2, 3.3, 3.9])
    glass.append(tube([(x, y, z) for y in long], [0.4, 1.35, 1.95, 2.1, 1.95, 1.35, 0.4], 10))
    white += [tube([(x, y - 0.12, z), (x, y + 0.12, z)], [2.15, 2.15], 12) for y in (-1.7, 1.7)]

# The hub, and the two legs on the river bank
white.append(tube([(0, -10, HUB), (0, -6, HUB), (0, 6, HUB)], [1.5, 1.3, 1.3], 16))
white += [tube([(0, y - 0.4, HUB), (0, y + 0.4, HUB)], [2.6, 2.6], 20) for y in (-5, 5)]
for side in (-1, 1):
    top, foot = np.array([0.8 * side, -9.4, HUB]), np.array([13.3 * side, -40.5, 0])
    white.append(tube([top + (foot - top) * t for t in (0, 0.25, 0.5, 0.75, 1)], [0.9, 1.6, 1.85, 1.6, 0.9], 16))
    cable += [beam((side * 0.8, -10, HUB), (side * x, -62, 0), 0.25) for x in (3, 5)]
deck += [box(5, 5, -2, 0.8, (x, -40.5)) for x in (-13.3, 13.3)] + [box(12, 4, -2, 0.8, (0, -62))]

# The boarding platform
deck += [box(50, 7, -3, 1, (0, -9.7)), box(42, 5, 1, 2, (0, -6.5))]
white += [box(60, 6, 4.4, 4.7, (0, -9.7))] + [box(0.3, 0.3, 1, 4.4, (x, -11)) for x in range(-24, 25, 8)]
white += [box(3, 9, -3, 7, (x, 0)) for x in (-27, 27)]

save(__file__, {WHITE: white, CABLE: cable, GLASS: glass, DECK: deck}, turn=83)
