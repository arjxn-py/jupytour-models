import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, loft, save

# The statue is 30 m high and 28 m wide, on a base of 8 m. The shapes are measured in photos.
STONE, BASE = '#d6d9cf', '#a39f95'
ROUND = np.radians(np.arange(0, 360, 5))


def slice_of(z, wide, deep, folds=0.0, forward=0.0):
    r = 1 + folds * np.cos(18 * ROUND)
    return np.column_stack([wide / 2 * r * np.cos(ROUND), deep / 2 * r * np.sin(ROUND) - forward, np.full_like(ROUND, z)])


robe = loft([
    slice_of(8, 7.4, 6.2, 0.05), slice_of(12, 6.7, 5.6, 0.06), slice_of(17, 6.6, 5.2, 0.05), slice_of(21, 7.2, 5.2, 0.03),
    slice_of(25, 7.6, 5, 0.02), slice_of(28.5, 7.9, 4.7), slice_of(31, 8, 4.3), slice_of(32.6, 6.4, 3.6), slice_of(33.4, 3, 2.6)
])
over_robe = loft([slice_of(15.5, 7.4, 5.9, 0.01), slice_of(17.5, 7.7, 6, 0.01), slice_of(23, 7.9, 5.7), slice_of(28, 8.05, 5), slice_of(31, 7.6, 4)])
head = loft([
    slice_of(z, wide, deep, forward=0.25)
    for z, wide, deep in ((32.8, 2.3, 2.3), (33.8, 2.2, 2.3), (34.6, 2.7, 2.8), (35.8, 2.9, 3.1), (36.9, 2.7, 2.9), (37.7, 1.8, 2), (38, 0.5, 0.6))
])


def arm(side):
    rings = []
    for x, top, bottom, deep in ((2.6, 32.4, 25.5, 4), (5, 32.3, 26.2, 3.6), (8, 32.1, 27.4, 3), (10.6, 31.9, 28.6, 2.4), (11.4, 31.8, 29.3, 2)):
        middle, half = (top + bottom) / 2, (top - bottom) / 2
        rings.append(np.column_stack([np.full_like(ROUND, side * x), deep / 2 * np.cos(ROUND), middle + half * np.sin(ROUND)]))
    return loft(rings)


def hand(side):
    rings = []
    for x, tall, deep in ((11.2, 1.3, 1), (12.4, 1.2, 0.8), (13.4, 1, 0.6), (14, 0.5, 0.35)):
        rings.append(np.column_stack([np.full_like(ROUND, side * x), deep / 2 * np.cos(ROUND) - 0.1, 31 + tall / 2 * np.sin(ROUND)]))
    return loft(rings)


stone = [robe, over_robe, head, *(part(side) for part in (arm, hand) for side in (-1, 1))]
base = [box(9.4, 9.4, -3, 1), box(7.6, 7.6, 1, 7.4), box(8.2, 8.2, 7.4, 8.1)]

save(__file__, {STONE: stone, BASE: base}, turn=90)
