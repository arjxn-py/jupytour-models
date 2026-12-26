import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, lattice, prism, ring, save, turned

# 333 m high, and the legs stand 88 m apart. The decks are 125 and 224 m above the ground: the official
# 150 and 250 m are above the sea. The widths higher up are from OpenStreetMap.
ORANGE, WHITE, GLASS = '#e2492b', '#ece9e4', '#566470'
DECK, TOP = 120, 223.5
LEVELS = [0, 40, 80, DECK, 141, TOP, 252]
HALF = [48, 28.5, 17.5, 11.8, 9.4, 4.4, 3.6]
LEG = [8, 8.5, 7.5, 6, 4.7, 4.4, 3.6]
parts = {ORANGE: [], WHITE: [], GLASS: []}


def half(z):
    return float(np.exp(np.interp(z, LEVELS, np.log(HALF))))


def leg(z):
    return float(np.interp(z, LEVELS, LEG))


def square(z, inner, outer):
    return [(inner, inner, z), (outer, inner, z), (outer, outer, z), (inner, outer, z)]


steps = np.linspace(2, DECK, 22)
for a, b in zip(steps, steps[1:]):
    for bar in lattice(square(a, half(a) - leg(a), half(a)), square(b, half(b) - leg(b), half(b)), 0.45):
        parts[ORANGE] += around(bar)
parts[WHITE] += around(box(9, 9, -2, 2.5, (HALF[0] - 4, HALF[0] - 4)))

# The bracing between the legs, above the arch
steps = [40, 53, 66, 79, 92, 105, DECK]
for a, b in zip(steps, steps[1:]):
    low, high = half(a), half(b)
    ends = [((-low, -low, a), (0, -high, b)), ((low, -low, a), (0, -high, b)), ((-high, -high, b), (high, -high, b)), ((-low, -low, a), (low, -low, a))]
    ends += [((-low / 2, -(low + high) / 2, (a + b) / 2), (0, -low, a)), ((low / 2, -(low + high) / 2, (a + b) / 2), (0, -low, a))]
    parts[ORANGE] += [part for start, end in ends for part in around(beam(start, end, 0.75))]
arch = [(-28.5, 40), (-20, 47.5), (-10, 51.8), (0, 53), (10, 51.8), (20, 47.5), (28.5, 40)]
for (a, low), (b, high) in zip(arch, arch[1:]):
    parts[ORANGE] += around(beam((a, -half(low), low), (b, -half(high), high), 0.9))

for start, end, colour in ((DECK, 157, ORANGE), (157, 180, WHITE), (180, 215, ORANGE), (215, 241, WHITE), (241, 252, ORANGE)):
    steps = np.linspace(start, end, max(2, round((end - start) / 5)))
    for a, b in zip(steps, steps[1:]):
        parts[colour] += lattice(square(a, -half(a), half(a)), square(b, -half(b), half(b)), 0.4)
parts[WHITE].append(box(4.7, 4.7, 20, TOP))

big, small = ring(15.6, 8, 22.5), ring(6.2, 16)
parts[WHITE] += [prism(big, z, z + 1.7) for z in (DECK - 1, DECK + 3.6, DECK + 8.3)] + [box(19.4, 19.4, 129.9, 133)]
parts[GLASS] += [prism(ring(15.3, 8, 22.5), DECK, DECK + 9)]
parts[WHITE] += [prism(small, z, z + 1) for z in (TOP - 0.8, TOP + 2.8)]
parts[GLASS] += [prism(ring(6, 16), TOP, TOP + 3)]
parts[ORANGE] += [prism(ring(4.6, 16), 245.5, 246.3), prism(small, 251, 251.8)]

for low, high, wide, colour in ((252, 274, 3, WHITE), (274, 286, 2.6, WHITE), (286, 301, 2.2, ORANGE), (301, 311, 1.7, WHITE), (311, 322, 1, ORANGE), (322, 333, 0.5, WHITE)):
    parts[colour].append(box(wide, wide, low, high))

save(__file__, parts, turn=56)
