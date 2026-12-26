import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, prism, save

# Heights are from toureiffel.paris, and widths are from the outlines in OpenStreetMap.
FIRST, SECOND, THIRD, ROOF, TOP = 57.6, 115.7, 276.1, 300, 330
LEVELS = [0, FIRST, SECOND, 150, 200, 250, THIRD]
HALF = [62.4, 33.5, 17.2, 12.4, 8.2, 5.9, 5.1]
LEG = [25.5, 15.2, 10.4, 9.2, 8.2, 5.9, 5.1]
JOINED = 200
IRON, FLOOR, GLASS, STONE = '#94724d', '#7d6143', '#5d666b', '#c9bda6'


def half(z):
    return float(np.exp(np.interp(z, LEVELS, np.log(HALF))))


def leg(z):
    return min(half(z), float(np.exp(np.interp(z, LEVELS, np.log(LEG)))))


def square(z, inner, outer):
    return [(inner, inner, z), (outer, inner, z), (outer, outer, z), (inner, outer, z)]


def lattice(low, high, thick):
    bars = [beam(a, b, thick * 1.7) for a, b in zip(low, high)]
    for i in range(4):
        j = (i + 1) % 4
        bars += [beam(low[i], high[j], thick), beam(low[j], high[i], thick), beam(high[i], high[j], thick)]
    return bars


def heights(start, end, share):
    z = [start]
    while z[-1] < end:
        z.append(z[-1] + share * leg(z[-1]))
    return [start + (step - start) * (end - start) / (z[-1] - start) for step in z]


iron, floor, glass, stone = [], [], [], []

for start, end in ((3.5, FIRST), (FIRST, SECOND), (SECOND, JOINED)):
    steps = heights(start, end, 0.42)
    for a, b in zip(steps, steps[1:]):
        thick = 0.25 + 0.02 * leg(a)
        for bar in lattice(square(a, half(a) - leg(a), half(a)), square(b, half(b) - leg(b), half(b)), thick):
            iron += around(bar)

steps = heights(JOINED, THIRD, 0.6)
for a, b in zip(steps, steps[1:]):
    iron += lattice(square(a, -half(a), half(a)), square(b, -half(b), half(b)), 0.34)
    iron += [beam((0, side * half(a), a), (0, side * half(b), b), 0.4) for side in (-1, 1)]
    iron += [beam((side * half(a), 0, a), (side * half(b), 0, b), 0.4) for side in (-1, 1)]

# The arches between the legs
RADIUS, CENTRE = 37, 2.5
angles = np.radians(np.linspace(8, 172, 45))
arch = [[(r * math.cos(t), CENTRE + r * math.sin(t)) for t in angles] for r in (RADIUS, RADIUS + 4)]
flat = lambda x, z: (x, 0.4 - half(z), z)
bars = [beam(flat(*a), flat(*b), 0.9) for line in arch for a, b in zip(line, line[1:])]
bars += [beam(flat(*a), flat(*b), 0.35) for a, b in zip(*arch)]
bars += [beam(flat(*a), flat(*b), 0.35) for a, b in zip(arch[0], arch[1][1:])]
bars += [beam(flat(x, z), flat(x, FIRST - 5.5), 0.35) for x, z in arch[1] if abs(x) < 24]
iron += [part for bar in bars for part in around(bar)]


def belt(low, high, reach, step):
    xs = np.linspace(-reach, reach, round(2 * reach / step) + 1)
    bars = [beam((-reach, -reach, z), (reach, -reach, z), 0.6) for z in (low, high)]
    for a, b in zip(xs, xs[1:]):
        bars += [beam((a, -reach, low), (b, -reach, high), 0.3), beam((b, -reach, low), (a, -reach, high), 0.3)]
    return [part for bar in bars for part in around(bar)]


def deck(z, reach, hole, thick=0.8):
    edge = lambda r: [(-r, -r), (r, -r), (r, r), (-r, r)]
    return prism(edge(reach), z - thick, z, [edge(hole)] if hole else [])


def railing(z, reach, high, step):
    posts = [beam((x, -reach, z), (x, -reach, z + high), 0.15) for x in np.arange(-reach, reach, step)]
    return [part for bar in [*posts, beam((-reach, -reach, z + high), (reach, -reach, z + high), 0.3)] for part in around(bar)]


iron += belt(FIRST - 5.5, FIRST - 0.8, half(FIRST) + 0.6, 2.6) + belt(SECOND - 5, SECOND - 0.8, half(SECOND) + 0.6, 2.2)
iron += railing(FIRST, 35.2, 3.2, 1.8) + railing(SECOND, 20.3, 2.8, 1.5) + railing(SECOND + 4.6, 16.5, 2, 1.5)
floor += [deck(FIRST, 35.3, 13), deck(FIRST + 3.6, 35.6, 32.6, 0.4), deck(SECOND, 20.5, 5), deck(SECOND + 4.6, 17, 5, 0.5)]
floor += [deck(196, 9.6, 0, 0.6), deck(THIRD, 8.5, 0), deck(THIRD + 4, 8.2, 0, 0.4), deck(THIRD + 8, 6.4, 0, 0.5)]
glass += [box(26, 13, FIRST, FIRST + 5.4, (0, -23.5)), box(13, 26, FIRST, FIRST + 5.4, (23.5, 0)), box(13, 26, FIRST, FIRST + 5.4, (-23.5, 0))]
glass += [box(22, 22, SECOND, SECOND + 4.1), box(15.6, 15.6, THIRD, THIRD + 3.6), box(9, 9, THIRD + 4, THIRD + 7.6)]
iron += railing(THIRD, 8.4, 3.6, 1) + railing(THIRD + 4, 8, 2.6, 1)

# The dome and the mast
curve = [(6 * math.cos(t), THIRD + 8 + 9 * math.sin(t)) for t in np.radians(np.linspace(0, 78, 7))]
for (a, low), (b, high) in zip(curve, curve[1:]):
    iron += around(beam((a, 0, low), (b, 0, high), 0.6), 8)
floor += [box(3.4, 3.4, THIRD + 15, THIRD + 18), deck(THIRD + 18.4, 2.6, 0, 0.4)]
iron += [box(1.9, 1.9, THIRD + 18, ROOF + 8), box(1.2, 1.2, ROOF + 8, ROOF + 20), box(0.5, 0.5, ROOF + 20, TOP)]

for x in (half(0) - leg(0) + 1.5, half(0) - 1.5):
    for y in (half(0) - leg(0) + 1.5, half(0) - 1.5):
        stone += around(box(7, 7, -1, 3.6, (x, y)))

save(__file__, {IRON: iron, FLOOR: floor, GLASS: glass, STONE: stone}, turn=45.8)
