import math
import sys
from pathlib import Path

import numpy as np
import trimesh

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, loft, panel, prism, save, turned

# The outline and the width of the stairs are from OpenStreetMap. The base of 55.3 m, the height of 24 m and the
# 6 m of the temple are from the English Wikipedia, and the rest is measured in photos.
STONE, LIGHT, SHADE, DARK = '#aaa28f', '#c2b9a5', '#9d9582', '#3f392f'
HALF, TOP, LEVELS, STEPS = 27.65, 24, 9, 91
RISE, INWARD = TOP / LEVELS, 2
STAIRS, RAIL, FOOT, HEAD = 7.2, 0.95, 35.1, 11.2


def rounded(half, z, radius=2.2, count=5):
    corners = []
    for i, (x, y) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
        for angle in np.radians(np.linspace(0, 90, count) + 90 * i):
            corners.append((x * (half - radius) + radius * math.cos(angle), y * (half - radius) + radius * math.sin(angle), z))
    return corners


def slice_of(profile, width, x=0):
    """A side view of (out, height) points, made as wide as the stairs. It faces north."""
    mesh = prism(profile, -width / 2, width / 2)
    return mesh.apply_transform([[0, 0, 1, x], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]])


stone, light, shade, dark = [], [], [], []
for level in range(LEVELS):
    half, z = HALF - INWARD * level, RISE * level
    stone.append(loft([rounded(half, z - (4 if level == 0 else 0)), rounded(half - 0.35, z + RISE)]))
    light.append(loft([rounded(half - 0.15, z + RISE - 0.35), rounded(half - 0.2, z + RISE + 0.02)]))
    start, end = STAIRS / 2 + RAIL + 0.5, half - 2.6
    count = max(1, round((end - start) / 3.6))
    for i in range(count):
        width = (end - start) / count
        middle = start + width * (i + 0.5)
        for x in (-middle, middle):
            shade += around(box(width - 0.7, 0.5, z + 0.55, z + RISE - 0.75, (x, half - 0.32)))

run, rise = (FOOT - HEAD) / STEPS, TOP / STEPS
steps = [(HEAD - 2, -4), (FOOT, -4)]
for i in range(STEPS):
    steps += [(FOOT - run * i, rise * (i + 1)), (FOOT - run * (i + 1), rise * (i + 1))]
light += around(slice_of([*steps, (HEAD - 2, TOP)], STAIRS))
rail = [(HEAD - 2, -4), (FOOT + 0.5, -4), (FOOT + 0.5, 0.9), (FOOT - 0.2, 0.9), (HEAD, TOP + 0.35), (HEAD - 2, TOP + 0.35)]
for x in (-1, 1):
    stone += around(slice_of(rail, RAIL, x * (STAIRS + RAIL) / 2))
    snake = [(FOOT, -2), (FOOT + 2.6, -2), (FOOT + 2.7, 0.35), (FOOT + 1.2, 0.55), (FOOT + 2.9, 1.15), (FOOT + 2.5, 1.7), (FOOT + 1.2, 2), (FOOT, 1.7)]
    light.append(slice_of(snake, 1.15, x * (STAIRS + RAIL) / 2))

# The temple on top, with its main door to the north
WIDE, DEEP = 14.6, 13
stone.append(box(WIDE + 1, DEEP + 1, TOP, TOP + 0.35))
stone.append(box(WIDE, DEEP, TOP, TOP + 5.8))
light += [box(WIDE + 0.7, DEEP + 0.7, TOP + z, TOP + z + h) for z, h in ((3.2, 0.35), (4.9, 0.3), (5.6, 0.4))]
shade.append(box(WIDE + 0.15, DEEP + 0.15, TOP + 3.75, TOP + 4.7))
dark.append(box(5.6, 0.4, TOP + 0.35, TOP + 2.75, (0, DEEP / 2)))
light += [turned([(0, TOP), (0.45, TOP), (0.45, TOP + 2.75), (0, TOP + 2.75)], 12, (x, DEEP / 2 + 0.05)) for x in (-1, 1)]
dark.append(box(1.5, 0.4, TOP + 0.35, TOP + 2.4, (0, -DEEP / 2)))
dark += [box(0.4, 1.5, TOP + 0.35, TOP + 2.4, (x, 0)) for x in (-WIDE / 2, WIDE / 2)]

save(__file__, {STONE: stone, LIGHT: light, SHADE: shade, DARK: dark}, turn=-24)
