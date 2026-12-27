import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
import trimesh

from shapes import box, front, panel, save, turned

# The big sundial is 21 m high, and its slope is 39 m long and points at the North Star. The plan is from
# OpenStreetMap, and the other heights are measured in photos.
RED, WHITE, SHADE = '#b4452f', '#e6dccd', '#5a241a'

LATITUDE = math.radians(28.6)
red, white, shade = [], [], []

# Samrat Yantra: a long ramp between two curved arms that show the time
slope = [(-16.7, -3), (16.7, -3), (16.7, 18.6), (-16.7, 0.4)]
red += [front(slope, x + 0.4, 0.8, turn=90) for x in (-1.5, 1.5)]
stairs = [(-16.7, -3), (16.7, -3), (16.7, 17.6), (-16.7, -0.4)]
red.append(front(stairs, 1.2, 2.4, turn=90))
white += [front([(-16.7, 0.4), (16.7, 18.6), (16.7, 18.9), (-16.7, 0.7)], x + 0.42, 0.84, turn=90) for x in (-1.5, 1.5)]
shade += [panel(3, low, low + 4.4, out, (0, 9), turn) for turn, out in ((90, 1.96), (-90, 1.96)) for low in (0, 6)]
red.append(turned([(1.6, 17), (1.6, 20.2), (1.9, 20.4), (0, 20.7)], 12, (0, 15)))
for side in (-1, 1):
    steps = np.radians(np.linspace(0, 90, 19))
    for a, b in zip(steps, steps[1:]):
        points = []
        for t in (a, b):
            x = side * (1.9 + 15.6 * math.sin(t))
            back = 7.7 - 15.6 * (1 - math.cos(t)) * math.sin(LATITUDE)
            high = 0.3 + 15.6 * (1 - math.cos(t)) * math.cos(LATITUDE)
            points.append((x, back - 2, back + 2, high))
        (x0, s0, n0, z0), (x1, s1, n1, z1) = points
        top = [(x0, s0, z0), (x1, s1, z1), (x1, n1, z1), (x0, n0, z0)]
        for low, high, target in ((-3, 0, red), (0, 0.25, white)):
            under = [(x, y, z + low if low == 0 else low) for x, y, z in top]
            over = [(x, y, z + high) for x, y, z in top]
            target.append(trimesh.convex.convex_hull(np.array(under + over)))

# Ram Yantra: a round wall with three rows of windows and a pillar in the middle
at = (-5.2, -52.8)
wall = trimesh.creation.annulus(7.6, 8.6, 10).apply_translation([*at, 3])
red += [wall, turned([(0.8, -2), (0.8, 7.6), (0, 7.6)], 16, at)]
white.append(trimesh.creation.annulus(7.5, 8.7, 0.25).apply_translation([*at, 8]))
for turn in range(0, 360, 12):
    for low in (0.4, 3, 5.4):
        shade.append(panel(1, low, low + 1.8, 8.66, at, turn))
        shade.append(panel(1, low, low + 1.8, -7.54, at, turn))

# Jai Prakash Yantra: two bowls in the ground, with white edges
for at in ((-7.6, -28.7), (10.5, -28.9)):
    red += [box(10, 3.4, -2, 1.2, (at[0], at[1] + 5)), box(3.4, 10, -2, 1.2, at)]
    red.append(turned([(1, 0.3), (3, 0.9), (4.1, 2.2), (5, 2.2), (5, -2)], 32, at))
    white.append(trimesh.creation.annulus(4, 5.05, 0.3).apply_translation([*at, 2.3]))

# Misra Yantra: the building that looks like a heart
at = (-22.4, 62.3)
red.append(front([(-7.4, -2), (7.4, -2), (5.6, 4.6), (1.2, 7.4), (-1.2, 7.4), (-5.6, 4.6)], 2, 7, at=at))
heart = [(6 * math.sin(t) ** 0.8 * (0.62 - 0.38 * math.cos(t)), 4.1 - 2.9 * math.cos(t)) for t in np.linspace(0, math.pi, 20)]
for side in (-1, 1):
    outer = [(side * (0.5 + x), z) for x, z in heart]
    inner = [(side * (0.5 + x * 0.78), 4.1 + (z - 4.1) * 0.78) for x, z in heart]
    white.append(front([*outer, *inner[::-1]], 2.3, 0.4, at=at))
    inner = [(side * (0.5 + x * 0.5), 4.1 + (z - 4.1) * 0.5) for x, z in heart]
    outer = [(side * (0.5 + x * 0.62), 4.1 + (z - 4.1) * 0.62) for x, z in heart]
    white.append(front([*outer, *inner[::-1]], 2.3, 0.4, at=at))
    shade.append(panel(1.4, 0, 2, 2.1, (at[0] + side * 1.8, at[1])))
white.append(box(1.1, 3.4, -1, 0.6, (at[0], at[1] - 3.4)))
red.append(front([(-5, -2), (0, -2), (0, 7.4)], 0.5, 1, at=(at[0], at[1] - 2), turn=90))

save(__file__, {RED: red, WHITE: white, SHADE: shade}, turn=1.3)
