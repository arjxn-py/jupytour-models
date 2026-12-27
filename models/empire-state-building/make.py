import math
import sys
from pathlib import Path

import numpy as np
import trimesh

sys.path.append(str(Path(__file__).parents[2]))
from shapes import beam, box, dome, prism, ring, save, turned

# 443.2 m high. The plan and the height of every step are from OpenStreetMap. The five floors at the
# bottom and the parts of the mast are measured in photos.
STONE, GLASS, METAL, STEEL = '#d6cab5', '#7a838c', '#a3a8ab', '#b9bfc3'
FLOOR = 3.75


def cross(*corners):
    """A quarter of an outline, from the east side to the north side, mirrored to all four."""
    corners = list(corners)
    half = corners + [(-x, y) for x, y in reversed(corners)]
    return half + [(-x, -y) for x, y in half]


STEPS = [
    (-4, 22, cross((64.6, 29.7))),
    (22, 75, cross((47, 20.6), (35.1, 20.6), (35.1, 25.2), (13.6, 25.2), (13.6, 20.6))),
    (75, 90, cross((33.8, 7), (35.1, 7), (35.1, 25.2), (13.6, 25.2), (13.6, 20.6))),
    (90, 115, cross((33.8, 14.2), (27.8, 14.2), (27.8, 20.6))),
    (115, 255, cross((27.8, 20.6), (9.1, 20.6), (9.1, 14.4))),
    (255, 290, cross((25.8, 18.6), (11, 18.6), (11, 14.4))),
    (290, 310, cross((22.5, 12.6), (20.6, 14.4))),
    (310, 320, cross((21.5, 11.6), (19.6, 13.4))),
]


def wall(start, end, low, high):
    """A flat piece just in front of a wall. Low and high are lists, for many pieces above each other."""
    points, faces = [], []
    for i, (a, b) in enumerate(zip(low, high)):
        points += [(*start, a), (*end, a), (*end, b), (*start, b)]
        faces += [(4 * i, 4 * i + 1, 4 * i + 2), (4 * i, 4 * i + 2, 4 * i + 3)]
    return trimesh.Trimesh(points, faces, process=False)


stone, glass, metal, steel = [], [], [], []
for low, high, outline in STEPS:
    stone.append(prism(outline, low, high))
    first, top = max(low, 0) + (1 if low > 0 else 5.5), high - (3 if high < 320 else 1.5)
    floors = np.arange(first, top - 1, FLOOR)
    # The outline runs counter-clockwise, so the outside is on the right.
    for a, b in zip(outline, outline[1:] + outline[:1]):
        a, b = np.array(a, float), np.array(b, float)
        long = np.linalg.norm(b - a)
        if long < 4:
            continue
        along = (b - a) / long
        out = np.array([along[1], -along[0]])
        bays = max(1, round((long - 1.5) / 3.4))
        for bay in range(bays):
            middle = a + along * (0.75 + (long - 1.5) * (bay + 0.5) / bays)
            half = along * (long - 1.5) / bays * 0.29
            glass.append(wall(middle - half + out * 0.15, middle + half + out * 0.15, [first], [top]))
            metal.append(wall(middle - half + out * 0.25, middle + half + out * 0.25, floors, floors + 1.3))

stone += [prism(cross((18.6, 8.9), (17, 10.4)), 320, 330), box(17, 15, 330, 334)]
steel += [prism(ring(5.6, 8, 22.5), 334, 366), turned([(5.6, 366), (6.6, 367), (6.6, 372), (5.8, 373.5), (0, 373.5)], 24)]
steel += [dome(5.4, 373.5, 7.7), turned([(1.5, 380), (1.5, 399), (0.9, 400), (0.9, 420), (0.4, 421), (0.3, 443.2)], 10)]
glass.append(turned([(6.7, 368), (6.7, 370.6)], 24))
for angle in np.radians([0, 90, 180, 270]):
    way = np.array([math.cos(angle), math.sin(angle)])
    side = np.array([-way[1], way[0]])
    front = way * 5.35
    glass.append(wall(front - side * 1.3, front + side * 1.3, [335], [365]))
for angle in np.radians([45, 135, 225, 315]):
    way = np.array([math.cos(angle), math.sin(angle)])
    steel += [beam((*(way * out), 332), (*(way * 5), high), 1.6) for out, high in ((8.4, 347), (7, 356))]

save(__file__, {STONE: stone, GLASS: glass, METAL: metal, STEEL: steel}, turn=-29.05)
