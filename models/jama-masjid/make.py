import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
import trimesh

from mughal import battlements, chhatri, finial, niche, onion
from shapes import box, panel, prism, save, turned

# The minarets are 41 m high, and the hall is 61 m wide between them. The plan is from OpenStreetMap, and the rest is
# measured in photos. Here the front is in the south, and it is turned to the east at the end.
RED, PALE, WHITE, SHADE, GOLD, BLACK = '#ad6046', '#c69a82', '#ece7de', '#4d2f26', '#b8975a', '#55504e'
FLOOR = 8

outside = [(-59.5, -106.5), (55.7, -106.5), (55.7, 11.6), (-59.5, 11.6)]
inside = [(-52.6, -98.6), (48.4, -98.6), (48.4, 4), (-52.6, 4)]
red = [prism(outside, -5, FLOOR - 0.1), prism(outside, FLOOR, FLOOR + 6.4, [inside])]
floor = [prism(outside, FLOOR - 0.1, FLOOR)]
white, shade, gold, black = [], [], [], []
for a, b in zip(outside, [*outside[1:], outside[0]]):
    red += battlements(a, b, FLOOR + 6.4, 1, width=1.6, gap=0.8)

# The arches around the yard, seen from the yard and from the street
for y, turn in ((-98.6, 180), (-106.5, 0)):
    shade += [niche(3.2, FLOOR + 0.2, FLOOR + 5, 0.06, (x, y), turn) for x in np.arange(-49, 48, 4.6) if abs(x) > 12]
for x, turn in ((-52.6, 90), (48.4, -90), (-59.5, -90), (55.7, 90)):
    shade += [niche(3.2, FLOOR + 0.2, FLOOR + 5, 0.06, (x, y), turn) for y in np.arange(-95, -14, 4.6) if abs(y + 52) > 9]

# Three gates with stairs
for x, y, turn, wide, high in ((0, -106.5, 0, 24, 17), (-59.5, -52, -90, 18, 14), (55.7, -52, 90, 18, 14)):
    spin = trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1], [0, 0, 0])
    gate = [box(wide, 11, -5, FLOOR + high, (0, 1.5)), *battlements((-wide / 2, -4), (wide / 2, -4), FLOOR + high, 1.2)]
    gate += [box(wide + 8 - 2 * i, 24 - 2.2 * i, -5, 0.8 * i, (0, -6)) for i in range(1, 11)]
    frame = [niche(wide * 0.5, FLOOR, FLOOR + high - 2, 4.06)]
    hole = [niche(wide * 0.42, FLOOR, FLOOR + high - 3, 4.12)]
    for side in (-1, 1):
        hole += [niche(wide * 0.13, FLOOR + low, FLOOR + low + high * 0.3, 4.06, x=side * wide * 0.38) for low in (1, high * 0.5)]
        body, top = chhatri(3, FLOOR + high, 4.6, (side * (wide / 2 - 1.6), -2.2), posts=4, sides=12)
        gate += body
        frame += top
    for shapes, target in ((gate, red), (frame, white), (hole, shade)):
        target += [shape.apply_transform(spin).apply_translation([x, y, 0]) for shape in shapes]

# The prayer hall: five arches on each side of a tall gate
red += [box(75.4, 22.8, FLOOR, FLOOR + 11.4, (-1.2, 0)), box(77, 25, FLOOR, FLOOR + 1, (-1.2, -0.6))]
red += battlements((-38, -11.4), (36.6, -11.4), FLOOR + 11.4, 1.2, width=1.1)
white.append(panel(74.6, FLOOR + 10.2, FLOOR + 11, 11.46, at=(-1.2, 0), arched=False))
for side in (-1, 1):
    for i in range(5):
        x = side * (11.6 + 5 * i)
        white += [panel(4.4, FLOOR + 1, FLOOR + 9.6, 11.46, at=(x, 0), arched=False)]
        red += [panel(4, FLOOR + 1, FLOOR + 9.3, 11.52, at=(x, 0), arched=False)]
        shade += [niche(3.6, FLOOR + 1, FLOOR + 7.4, 11.58, x=x)]
red += [box(17.6, 6, FLOOR, FLOOR + 24, (0, -10.4)), *battlements((-8.8, -13.2), (8.8, -13.2), FLOOR + 24, 1.2)]
white += [panel(16, FLOOR + 1, FLOOR + 23, 13.46, arched=False)]
red += [panel(13.4, FLOOR + 1, FLOOR + 21.4, 13.52, arched=False)]
white += [niche(11.4, FLOOR + 1, FLOOR + 20.4, 13.58)]
shade += [niche(10, FLOOR + 1, FLOOR + 19.2, 13.64), niche(4.4, FLOOR + 1, FLOOR + 10.4, 13.76)]
red += [niche(5.6, FLOOR + 1, FLOOR + 11.8, 13.7)]
for x in (-9, 9):
    red.append(turned([(1, FLOOR), (0.8, FLOOR + 26), (1.2, FLOOR + 26.2), (0, FLOOR + 26.2)], 10, (x, -13)))
    body, top = chhatri(2.2, FLOOR + 26, 4, (x, -13), posts=6, sides=12)
    white += body + top

# Marble domes with thin black lines
for x, radius, foot, high in ((0, 8.9, 17.5, 15.5), (-22, 5.8, 15, 10.6), (22, 5.8, 15, 10.6)):
    red.append(turned([(radius * 0.98, FLOOR + 11), (radius * 0.98, FLOOR + foot), (0, FLOOR + foot)], 32, (x, 0)))
    white += [turned([(radius * 1.02, FLOOR + foot - 0.8), (radius * 1.02, FLOOR + foot), (0, FLOOR + foot)], 32, (x, 0))]
    ball = onion(radius, FLOOR + foot, high, (x, 0), 96, bulge=1.09)
    middle = ball.triangles_center - [x, 0, 0]
    line = np.floor(np.degrees(np.arctan2(middle[:, 1], middle[:, 0])) / 3.75) % 6 == 0
    white.append(ball.submesh([~line], append=True))
    black.append(ball.submesh([line], append=True))
    gold.append(finial(FLOOR + foot + high - 0.3, high * 0.24, (x, 0)))

# The minarets, red with white stripes
for x in (-39.6, 37.2):
    red.append(turned([(2.9, FLOOR), (2.1, FLOOR + 34), (0, FLOOR + 34)], 20, (x, -10.4)))
    for turn in range(0, 360, 45):
        white.append(panel(0.45, 0, 32, 0, arched=False))
        lean = trimesh.transformations.rotation_matrix(-math.atan2(0.8, 34), [1, 0, 0])
        spin = trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1])
        white[-1].apply_transform(lean).apply_translation([0, -2.93, FLOOR + 1]).apply_transform(spin).apply_translation([x, -10.4, 0])
    for high in (12, 23, 34):
        red.append(turned([(2.2, FLOOR + high - 1), (3.3, FLOOR + high), (3.3, FLOOR + high + 1), (0, FLOOR + high + 1)], 20, (x, -10.4)))
    body, top = chhatri(4.4, FLOOR + 35, 6, (x, -10.4))
    white += body + top

save(__file__, {RED: red, PALE: floor, WHITE: white, SHADE: shade, GOLD: gold, BLACK: black}, turn=94)
