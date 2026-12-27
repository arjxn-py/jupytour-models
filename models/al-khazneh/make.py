import math
import sys
from pathlib import Path

import numpy as np
from shapely import Polygon, segmentize

sys.path.append(str(Path(__file__).parents[2]))
from shapes import beam, box, dome, front, loft, save, turned

# The front is 39.1 m high and 25.3 m wide (English Wikipedia). Its parts are measured in a photo from straight
# in front, the direction is from OpenStreetMap, and the shape of the cliff is a guess.
CARVED, LIGHT, SHADE, ROCK, SAND, DARK = '#cf8d70', '#dda388', '#a9654d', '#b8765b', '#d3ab86', '#2c1a15'
carved, light, shade, rock, dark = [], [], [], [], []


def block(left, right, near, far, bottom, top):
    """A box from its edges. The front looks south, and near is how far it comes out of the wall."""
    return box(right - left, far + near, bottom, top, ((left + right) / 2, (far - near) / 2))


def column(x, out, bottom, top, radius):
    capital = radius * 2.4
    carved.append(turned([(0, bottom), (radius * 1.35, bottom), (radius * 1.35, bottom + 0.35), (radius, bottom + 0.6), (radius * 0.9, top - capital)], 16, (x, -out)))
    light.append(turned([(radius * 0.9, top - capital), (radius, top - capital * 0.5), (radius * 1.4, top - 0.3), (radius * 1.4, top), (0, top)], 12, (x, -out)))


def figure(x, out, bottom, height):
    light.append(block(x - 1.1, x + 1.1, out + 0.5, 0 - out + 0.6, bottom - 1.6, bottom))
    body = [(0.55, 0), (0.6, 0.3), (0.42, 0.55), (0.62, 0.75), (0.3, 0.86), (0.28, 0.97), (0, 1)]
    light.append(turned([(0, bottom), *[(r, bottom + h * height) for r, h in body]], 10, (x, -out)))


# Below: six columns, and a hall behind the four in the middle
carved.append(block(-12, 12, 2.2, 6, -12, 0))
for side in (-1, 1):
    left, right = sorted((side * 5.9, side * 12))
    carved.append(block(left, right, 0, 6, 0, 14.3))
    light.append(block(side * 8.7 - 1.2, side * 8.7 + 1.2, 0.6, 1, 2.6, 3.2))
    light.append(dome(1.25, 4, 2.6, 10, (side * 8.7, 0.3)))
shade.append(block(-5.9, 5.9, -5, 6.5, 0, 14.3))
light += [block(-2.5, 2.5, -4.6, 6, 0, 10.8), block(-3, 3, -4.3, 6, 10.2, 10.8)]
dark.append(block(-1.6, 1.6, -4.5, 6, 1.3, 8.8))
for x in (-10.8, -6.55, -2.85, 2.85, 6.55, 10.8):
    column(x, 1, 0, 14.3, 0.68)

carved.append(block(-12, 12, 1.7, 6, 14.3, 15))
light.append(block(-12, 12, 1.6, 6, 15, 16.2))
carved.append(block(-12.3, 12.3, 2.1, 6, 16.2, 16.9))
light.append(block(-12.65, 12.65, 2.6, 6, 16.9, 17.5))
shade.append(front([(-8.4, 17.5), (8.4, 17.5), (0, 20)], 2.2, 1))
light += [beam((side * 8.9, -2.2, 17.6), (0, -2.2, 20.4), 0.9) for side in (-1, 1)]
carved.append(block(-11.7, 11.7, 0.8, 6, 17.5, 20.4))
light.append(block(-11.9, 11.9, 1.2, 6, 20.4, 20.8))
light.append(dome(0.9, 20.6, 1.2, 10, (0, -1.9)))

# Above: a round temple with an urn, between the two halves of a broken gable
shade.append(block(-5.6, 5.6, -3.6, 6, 20.8, 36))
light.append(block(-5.6, 5.6, -3, 6, 29.6, 31.2))
for x in (-4.9, -3.4, 3.4, 4.9):
    column(x, -3.2, 20.8, 29.6, 0.42)
for side in (-1, 1):
    left, right = sorted((side * 5.6, side * 11.4))
    carved.append(block(left, right, 0, 6, 20.8, 30.8))
    figure(side * 8.7, 0.1, 23.2, 4.6)
    for x in (6.5, 10.75):
        column(side * x, 0.75, 20.8, 30.8, 0.55)
    carved.append(block(left, right, 1.35, 6, 30.8, 31.5))
    light.append(block(left, right, 1.25, 6, 31.5, 32.7))
    left, right = sorted((side * 4.6, side * 12.7))
    carved.append(block(left, right, 2, 6, 32.7, 33.5))
    shade.append(front([(side * 5, 33.5), (side * 12, 33.5), (side * 5, 36.2)][::side], 1.5, 4))
    carved.append(front([(side * 4.6, 36.2), (side * 12.8, 33.5), (side * 12.8, 34.3), (side * 4.6, 37.4)][::side], 2.1, 5))
    light += [dome(1, 37, 1.4, 10, (side * 5.6, -0.8)), dome(0.9, 34.4, 1.3, 10, (side * 11.8, -0.8))]

carved.append(turned([(0, 20.8), (2.1, 20.8), (2.1, 30.2), (0, 30.2)], 24, (0, 0.8)))
figure(0, 1.6, 23.2, 4.4)
for angle in (-140, -90 - 38, -90 + 38, -40):
    x, y = 2.35 * math.cos(math.radians(angle)), 2.35 * math.sin(math.radians(angle))
    column(x, -0.8 - y, 20.8, 30.2, 0.48)
carved.append(turned([(0, 30.2), (2.9, 30.2), (2.9, 31), (0, 31)], 32, (0, 0.8)))
light.append(turned([(0, 31), (2.8, 31), (2.8, 32.3), (0, 32.3)], 32, (0, 0.8)))
carved.append(turned([(0, 32.3), (3.3, 32.3), (3.9, 33), (3.9, 33.4), (1, 34.8), (0, 34.8)], 32, (0, 0.8)))
urn = [(0, 34.7), (0.75, 34.7), (0.55, 35.5), (1.25, 36.6), (1.25, 37), (0.6, 37.1), (0.85, 37.8), (0.75, 38.6), (0.3, 39.1), (0, 39.1)]
light.append(turned(urn, 16, (0, 0.8)))

# The cliff around it
rng = np.random.default_rng(4)


def cliff(left, right, near, far, bottom, top, flat=None):
    """A rough block. The side at x = flat stays straight, because it meets the front."""
    outline = segmentize(Polygon([(left, near), (right, near), (right, far), (left, far)]).exterior, 3.2).coords[:-1]
    middle = np.array([(left + right) / 2, (near + far) / 2])
    rings = []
    for z in np.linspace(bottom, top, round((top - bottom) / 3)):
        ledge = rng.uniform(-0.9, 0.9)
        ring = []
        for corner in outline:
            x, y = corner + np.sign(corner - middle) * (ledge + rng.uniform(-1, 1) - max(0, z - 34) * 0.2)
            ring.append((flat if corner[0] == flat else x, y, z + (rng.uniform(-2, 2) if z == top else 0)))
        rings.append(ring)
    return loft(rings)


rock += [
    cliff(-38, -13, -4, 24, -14, 50, -13),
    cliff(13, 40, -5, 24, -14, 53, 13),
    cliff(-15, 15, -2.8, 24, 41, 56),
    block(-13.2, 13.2, -5.9, 24, -14, 42),
    block(-13.2, -11.9, -0.5, 7, -14, 42),
    block(11.9, 13.2, -0.5, 7, -14, 42),
]

# The square in front goes down with the ground
square = [[(-15, y, -16), (15, y, -16), (15, y, z), (-15, y, z)] for y, z in ((2, 0.1), (-2, 0.1), (-42, -5.5))]

save(__file__, {CARVED: carved, LIGHT: light, SHADE: shade, ROCK: rock, SAND: [loft(square)], DARK: dark}, turn=111)
