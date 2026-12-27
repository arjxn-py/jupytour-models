import math
import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))

from shapes import dome, panel, prism, ring, save, turned

# A ring 174 m wide with 144 columns. The plan is from OpenStreetMap, and the heights are measured in a photo.
CREAM, RED, SHADE, WHITE = '#dcc6a0', '#b26a4e', '#6b5642', '#e9e2d2'

HOLES = [
    [(-18, -67), (-36, -61), (-55, -46), (-57, -27), (-37, -14), (-25, -8), (-13, -21), (-3, -22), (-1, -33), (-7, -48)],
    [(11, 12), (16, 3), (14, -10), (15, -24), (31, -26), (50, -26), (61, -14), (61, 11), (53, 17), (32, 19), (16, 19)],
    [(-11, 63), (-31, 58), (-50, 45), (-54, 31), (-36, 17), (-22, 11), (-12, 18), (-1, 19), (3, 29), (-1, 43), (0, 57)],
]


def disc(radius, low, high, inside=0):
    return prism(ring(radius, 144), low, high, [ring(inside, 72)] if inside else [])


red = [disc(88, -4, 5)]
cream = [prism(ring(79, 96), 5, 15.6, HOLES), disc(86.6, 5, 5.5, 60), disc(87.6, 15, 17.2, 60), disc(89, 17.2, 17.8, 62)]
cream += [disc(83, 17.8, 21, 64), disc(84, 21, 21.6, 63)]
column = turned([(0.75, 5.4), (0.7, 14.2), (1, 14.5), (1, 15), (0, 15)], 8)
cream += [column.copy().apply_translation([x, y, 0]) for x, y in ring(85.4, 144)]
shade = [panel(1.6, 6, 13, 79.12, turn=2.5 * i + 1.25, arched=False) for i in range(144)]
shade += [panel(1.2, 18.8, 20.2, 83.1, turn=2.5 * i, arched=False) for i in range(144)]
shade += [panel(1.8, 1, 3.6, 88.06, turn=5 * i) for i in range(72)]

# The hall in the middle and the three rooms between the yards
red.append(disc(8, 15, 22))
cream += [turned([(19, 15), (19, 19), (17, 19.6), (0, 19.6)], 48)]
white = [dome(14.5, 19.4, 8.6, 48), turned([(1.6, 27.6), (1.6, 29.6), (0, 31)], 16)]
for turn in (0, 120, 240):
    cream.append(turned([(19, 15), (19, 18.6), (0, 18.6)], 36, (43 * math.cos(math.radians(turn + 180)), 43 * math.sin(math.radians(turn + 180)))))
for x, y in ring(74, 6, 30):
    white += [turned([(2.6, 21), (2.6, 23.4), (3, 23.6), (0, 26)], 12, (x, y))]

save(__file__, {CREAM: cream, RED: red, SHADE: shade, WHITE: white})
