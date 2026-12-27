import math
import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, panel, prism, ring, save, turned

# A triangle with 4 floors and the national emblem on top, which is 6.5 m high. The plan is from OpenStreetMap, and the
# heights are measured in photos.
CREAM, RED, SHADE, GREY, BRONZE = '#e4d3b8', '#b5684c', '#4c423c', '#a7a39b', '#6f6148'

OUTSIDE = [(-46, 96), (83, 15), (83, 7), (91, 2), (91, -10), (80, -12), (79, -30), (-51, -96), (-62, -94), (-88, -78), (-84, -71), (-91, -67), (-84, 76), (-78, 81), (-65, 88), (-52, 95)][::-1]
YARD = [(-35, 76), (12, 46), (67, 10), (66, -20), (13, -47), (-42, -76), (-67, -60), (-64, -2), (-61, 64)][::-1]


def bigger(corners, by):
    return [(x * by, y * by) for x, y in corners]


red = [prism(bigger(OUTSIDE, 1.008), -4, 4.4)]
cream = [prism(OUTSIDE, 4.4, 21, [YARD])]
red += [prism(bigger(OUTSIDE, 0.93), 21, 25, [bigger(YARD, 1.06)])]
grey = [prism(bigger(OUTSIDE, 0.98), 4, 9)]
shade = []
for (x, y), (u, v) in zip(OUTSIDE, [*OUTSIDE[1:], OUTSIDE[0]]):
    long = math.hypot(u - x, v - y)
    if long < 30:
        continue
    turn = math.degrees(math.atan2(v - y, u - x))
    count = round(long / 3.1)
    for i in range(count):
        t = (i + 0.5) / count
        if 0.12 < t < 0.88:
            shade.append(panel(1.1, 8, 18.4, 0.08, (x + (u - x) * t, y + (v - y) * t), turn, arched=False))
        shade.append(panel(1.4, 1, 3.2, 0.9, (x + (u - x) * t, y + (v - y) * t), turn, arched=False))
    red.append(panel(long * 0.8, 19, 19.6, 0.1, ((x + u) / 2, (y + v) / 2), turn, arched=False))

# The two big halls with their round fronts, and the round hall in the middle
for x, y, radius, high in ((-32, 38, 24, 26), (-34, -38, 27, 27.5), (30, -3, 17, 22)):
    cream.append(turned([(radius, 4), (radius, high - 3), (radius - 1, high - 2.6), (0, high - 2.6)], 40, (x, y)))
    red.append(turned([(radius - 2, high - 3), (radius - 2, high - 1), (radius * 0.5, high), (0, high)], 40, (x, y)))
    for px, py in ring(radius * 0.62, 12):
        grey.append(turned([(radius * 0.13, high - 1), (radius * 0.13, high + 0.4), (0, high + 0.8)], 12, (x + px, y + py)))
red += [box(18, 18, 4, 30, (-3, 0)), box(12, 12, 30, 33, (-3, 0))]
bronze = [turned([(2.4, 33), (2.4, 34.4), (1.5, 34.8), (2, 36.4), (1.7, 38.6), (1, 39.5), (0, 39.5)], 16, (-3, 0))]

save(__file__, {CREAM: cream, RED: red, SHADE: shade, GREY: grey, BRONZE: bronze})
