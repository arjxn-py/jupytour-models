import math
import sys
from pathlib import Path

import numpy as np
from trimesh.transformations import rotation_matrix

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, loft, panel, prism, row, save, tube, turned

# 93 m high: the pedestal is 47 m and the statue 46 m. The fort and the steps are from OpenStreetMap,
# and the figure is measured in a photo from the front.
COPPER, FOLD, FLAME, GRANITE, STONE, DARK = '#76b5a0', '#5f9c89', '#e3b445', '#b7a48c', '#a3978a', '#4b4238'
FORT = [(-35, 19), (-35, 35), (-18, 34), (-13, 47), (-4, 39), (2, 39), (9, 48), (16, 35), (33, 34), (33, 18), (45, 13), (35, 1), (47, -10), (33, -17), (33, -37), (18, -34), (0, -52), (-19, -33), (-35, -36), (-35, -17), (-49, -10), (-38, 1), (-49, 13)]
FEET = 46.9
ROUND = np.radians(np.arange(0, 360, 4))

stone = [prism(FORT, -4, 10)]
granite = [box(40, 40, 10, 14), box(25.4, 25.4, 14, 18)]


def square(half, z):
    return [(-half, -half, z), (half, -half, z), (half, half, z), (-half, half, z)]


granite += [loft([square(9.45, 18), square(9.1, 26)]), loft([square(8.2, 26), square(7.5, 44)])]
granite += [box(2 * half, 2 * half, low, high) for half, low, high in ((9.6, 25.4, 26.4), (8.2, 34.4, 35.2), (8.1, 42.4, 43.2), (8.6, 44, 45.4), (7.4, 45.4, FEET))]
dark = around(box(7.6, 0.3, 35.6, 41.6, (0, -7.9)))
for x in (-3.9, -1.3, 1.3, 3.9):
    granite += around(box(0.9, 1, 35.2, 42.4, (x, -7.9)))
dark += around(panel(2.4, 14, 17.4, 12.76, arched=False)) + around(panel(1.4, 28, 31, 8.2, arched=False))


def slice_of(z, wide, deep, folds=0.0, twist=0.0, tilt=0.0, x=0.0, y=0.0):
    r = 1 + folds * np.cos(15 * ROUND + twist) + folds * 0.5 * np.cos(8 * ROUND - 2 * twist)
    across = wide / 2 * r * np.cos(ROUND)
    return np.column_stack([x + across, y + deep / 2 * r * np.sin(ROUND), z + tilt * across])


copper = [box(11.6, 10, FEET, FEET + 0.8)]
copper.append(loft([
    slice_of(47.6, 10.9, 8.8, 0.05), slice_of(50, 10.2, 8.2, 0.055, 0.3), slice_of(55, 9.6, 7.6, 0.05, 0.6), slice_of(60, 9.5, 7.2, 0.04, 0.9),
    slice_of(65, 9.1, 6.6, 0.03, 1.2), slice_of(69, 8.3, 5.9, 0.01, 1.4), slice_of(72.5, 8.5, 5.5), slice_of(74.8, 8.3, 4.9), slice_of(75.9, 6.6, 4), slice_of(76.4, 3.6, 3), slice_of(76.8, 2.4, 2.4)
]))
fold = [loft([
    slice_of(56.5, 10.1, 8.1, 0.045, 0.5, 0.55), slice_of(60, 10.2, 7.9, 0.04, 0.8, 0.5), slice_of(65, 9.8, 7.2, 0.03, 1.1, 0.35), slice_of(69, 9.2, 6.5, 0.01, 1.4, 0.3), slice_of(72.5, 8.9, 5.9, 0, 0, 0.25), slice_of(74.6, 7.4, 4.4, 0, 0, 0.2)
])]

# The head with its crown
copper.append(loft([
    slice_of(z, wide, deep, y=y)
    for z, wide, deep, y in ((76, 2.3, 2.3, 0), (77.2, 2.1, 2.2, -0.1), (77.7, 2.5, 3, -0.3), (78.8, 2.95, 3.5, -0.25), (79.8, 3.1, 3.7, -0.1), (80.6, 2.7, 3.2, 0), (81.1, 1.5, 1.9, 0.1), (81.3, 0.3, 0.4, 0.1))
]))
fold += [box(0.62, 0.2, 79.25, 79.45, (x, -1.82)) for x in (-0.68, 0.68)] + [box(0.85, 0.2, 77.95, 78.1, (0, -1.83))]
copper += [turned([(1.75, 79.9), (2.05, 80.1), (2.15, 80.9), (1.8, 81)], 28), tube([(0, -1.85, 79.6), (0, -2.1, 78.6)], [0.12, 0.26], 6)]
fold.append(loft([slice_of(77.6, 1.4, 1.2, y=1.6), slice_of(78.6, 2.4, 1.8, y=1.6), slice_of(79.6, 2, 1.4, y=1.5)]))
for a in np.radians(np.linspace(8, 172, 7)):
    way = np.array([math.cos(a), 0.3 * math.sin(a), math.sin(a) * 0.95])
    start = np.array([0, 0, 80.3]) + 1.9 * way
    copper.append(tube([start, start + 2.8 * way], [0.3, 0.06], 6))

# The raised arm with the torch
copper.append(tube([(-2.4, 0, 73.6), (-3.7, -0.1, 76), (-4.4, -0.2, 79.5), (-4.6, -0.3, 83.5), (-4.6, -0.3, 87)], [1.9, 1.75, 1.35, 1, 0.75], 16))
fold.append(tube([(-1.8, 0, 71), (-3.3, 0, 74), (-4.2, 0, 77), (-4.55, 0, 79.6), (-4.6, -0.1, 80.3)], [1.6, 2.1, 1.9, 1.6, 1.2], 16))
copper.append(tube([(-4.6, -0.3, 86.6), (-4.6, -0.35, 87.4), (-4.6, -0.3, 88.3)], [0.8, 1, 0.75], 12))
at = (-4.6, -0.3)
copper.append(turned([(0.2, 85.4), (0.45, 87), (0.55, 89), (1.5, 89.9), (1.6, 90), (1.6, 90.9), (1.45, 90.9), (1.45, 90.1), (0.8, 90.2), (0.75, 91), (0, 91)], 20, at))
flame = [turned([(0.5, 91), (0.95, 91.5), (0.8, 92.1), (0.35, 92.7), (0, 93)], 14, at)]

# The other arm with the tablet
copper.append(tube([(2.6, 0, 74.2), (4, 0.1, 72), (4.8, -0.2, 69), (5.2, -1.2, 67.2), (5.7, -2.6, 66.5), (6.1, -3.9, 66.6)], [1.5, 1.75, 1.6, 1.25, 0.85, 0.5], 16))
fold.append(tube([(4.1, 0.3, 71.5), (5, 0.3, 68.5), (5.2, 0.4, 65), (4.8, 0.5, 60.5)], [1.6, 1.8, 1.6, 0.5], 14))
tablet = box(4.1, 0.65, -3.6, 3.6)
tablet.apply_transform(rotation_matrix(math.radians(16), [0, 1, 0]))
tablet.apply_transform(rotation_matrix(math.radians(38), [0, 0, 1]))
copper.append(tablet.apply_translation([6.3, -2.2, 69.6]))

save(__file__, {COPPER: copper, FOLD: fold, FLAME: flame, GRANITE: granite, STONE: stone, DARK: dark}, turn=33)
