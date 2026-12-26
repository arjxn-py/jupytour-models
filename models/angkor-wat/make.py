import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, front, prism, row, save, turned

# 65 m high. The plan is from OpenStreetMap, and the shape of the towers from a photo. It faces west.
STONE, ROOF, SHADE = '#a3977f', '#8a8070', '#3d3831'
stone, roof, shade = [], [], []


def block(x0, x1, y0, y1, low, high):
    stone.append(box(x1 - x0, y1 - y0, low, high, ((x0 + x1) / 2, (y0 + y1) / 2)))


def base(x0, x1, y0, y1, low, high):
    """A platform with a step at the foot and at the top."""
    block(x0, x1, y0, y1, low, high)
    tall = high - low
    block(x0 - 0.9, x1 + 0.9, y0 - 0.9, y1 + 0.9, low, low + tall * 0.22)
    block(x0 - 0.45, x1 + 0.45, y0 - 0.45, y1 + 0.45, high - tall * 0.18, high)


def gallery(start, end, low, high, wide=4.2):
    """A corridor with pillars on both sides and a round roof."""
    (x0, y0), (x1, y1) = start, end
    long, along_x = max(x1 - x0, y1 - y0), x1 - x0 > y1 - y0
    middle = ((x0 + x1) / 2, (y0 + y1) / 2)
    size = (lambda out: (long, out)) if along_x else (lambda out: (out, long))
    eave = low + (high - low) * 0.62
    shade.append(box(*size(wide * 0.55), low, eave, middle))
    stone.extend([box(*size(wide + 0.7), low, low + 0.7, middle), box(*size(wide + 0.5), eave - 0.5, eave, middle)])
    for step in np.arange(-long / 2 + 1, long / 2, 2.6):
        for side in (-wide / 2 + 0.25, wide / 2 - 0.25):
            stone.append(box(0.55, 0.55, low, eave, (middle[0] + (step if along_x else side), middle[1] + (side if along_x else step))))
    arc = np.radians(np.linspace(0, 180, 9))
    vault = [((wide / 2 + 0.3) * math.cos(a), eave + (high - eave) * math.sin(a)) for a in arc]
    roof.append(front(vault, long / 2, long, middle, 90 if along_x else 0))


def notched(r):
    """A square with stepped corners."""
    quarter = [(r, 0.42 * r), (0.8 * r, 0.42 * r), (0.8 * r, 0.8 * r), (0.42 * r, 0.8 * r), (0.42 * r, r)]
    points = []
    for _ in range(4):
        points += quarter
        quarter = [(-y, x) for x, y in quarter]
    return points


def lotus(at, r, low, high, tiers=9, whole=1.0):
    """A tower like a closed lotus, in tiers with small points on every corner."""
    tall = (high - low) / tiers
    for i in range(round(tiers * whole)):
        wide = r * (1 - (i / tiers) ** 2.3) ** 0.8
        z = low + i * tall
        shapes = [prism(notched(wide), z, z + tall), prism(notched(wide * 1.09), z + tall * 0.55, z + tall * 0.8)]
        point = turned([(wide * 0.13, z + tall * 0.8), (wide * 0.1, z + tall * 1.15), (0, z + tall * 1.6)], 5)
        shapes += row(point, [(x * 0.97, y * 0.97) for x, y in notched(wide)])
        roof.extend(row(shape, [at])[0] for shape in shapes)
    if whole == 1:
        roof.append(turned([(r * 0.3, high - tall * 0.3), (r * 0.2, high), (0, high + tall * 0.7)], 8, at))


def porch(at, wide, low, high, turn):
    """An entrance with a pointed gable."""
    w, eave = wide / 2, low + (high - low) * 0.6
    gable = [(-w, low), (w, low), (w, eave), (w * 0.8, eave + (high - eave) * 0.55), (0, high), (-w * 0.8, eave + (high - eave) * 0.55), (-w, eave)]
    stone.append(front(gable, wide * 0.9, wide * 1.8, at, turn))
    shade.append(front([(-w * 0.35, low), (w * 0.35, low), (w * 0.35, eave), (-w * 0.35, eave)], wide * 0.9 + 0.08, 0.1, at, turn))


# The outer gallery
block(-117.9, 91.9, -87.9, 90.9, -19, -2)
base(-117, 91, -87, 90, -2, 4)
for y in (-84.5, 87.5):
    gallery((-114, y), (88, y), 4, 10.5)
for x in (-114.2, 88):
    gallery((x, -84.5), (x, 87.5), 4, 10.5)
for x, turn in ((-114.2, 270), (88, 90)):
    for y, high in ((0.9, 17), (-22.5, 14), (24.5, 14)):
        porch((x, y), 7, 4, high, turn)
for y, turn in ((-84.5, 0), (87.5, 180)):
    porch((-13, y), 7, 4, 15, turn)
for x in (-114.2, 88):
    for y in (-84.5, 87.5):
        porch((x, y), 7, 4, 14, 0)
        porch((x, y), 7, 4, 14, 90)

# The terrace and the crossed galleries at the entrance
block(-175.9, -117, -4.9, 6.9, -19, -2)
block(-164.9, -147.1, -10.9, 12.9, -19, -2)
base(-175, -138, -4, 6, -2, 3)
base(-164, -148, -10, 12, -2, 3)
block(-138, -116, -3, 5, -2, 3.4)
base(-106, -66, -34, 36, 3, 4.6)
for y in (-22.4, 0.9, 24.5):
    gallery((-114, y), (-64, y), 4.6, 10.8)
gallery((-89, -26), (-89, 28), 4.6, 10.8)
for y in (-65.3, 69.5):
    base(-104, -72, y - 8, y + 8, 3, 6)
    gallery((-99, y), (-77, y), 6, 12.5, 6)

# The second gallery
base(-68, 53, -49, 53, 3, 11)
for y in (-46, 50):
    gallery((-64.3, y), (49.7, y), 11, 17)
for x in (-64.3, 49.7):
    gallery((x, -46), (x, 50), 11, 17)
    for y in (-46, 50):
        lotus((x, y), 5, 11, 31, 8, 0.62)
for y in (-14, 15):
    base(-56, -40, y - 6, y + 6, 10, 12)
    gallery((-54, y), (-42, y), 12, 17.5, 5)

# The steep pyramid with the five towers
for i in range(4):
    block(-33.5 + i, 33.5 - i, -33.5 + i, 33.5 - i, 10 + 3.25 * i, 13.25 + 3.25 * i + 0.05)
for turn in (0, 90, 180, 270):
    for x in (-25, 0, 25):
        stairs = [(-30, 23), (-30, 10), (-39, 10), (-38.2, 11.2)]
        stone.append(front([(-a, z) for a, z in stairs], x + 2.4, 4.8, turn=turn))
for side in (-25, 25):
    gallery((-25, side), (25, side), 23, 29)
    gallery((side, -25), (side, 25), 23, 29)
gallery((-25, 0), (25, 0), 23, 30)
gallery((0, -25), (0, 25), 23, 30)
for turn in (0, 90, 180, 270):
    porch((0, 0), 10, 23, 38, turn)
    porch([(0, -25), (25, 0), (0, 25), (-25, 0)][turn // 90], 6, 23, 34, turn)
stone += [prism(notched(9.6), 23, 38)]
lotus((0, 0), 8.6, 37, 63, 10)
for x in (-25, 25):
    for y in (-25, 25):
        stone += row(prism(notched(6.4), 23, 33), [(x, y)])
        lotus((x, y), 5.8, 32.5, 51, 9)
        for turn in (0, 90, 180, 270):
            porch((x, y), 5, 23, 33.5, turn)

save(__file__, {STONE: stone, ROOF: roof, SHADE: shade})
