import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
import trimesh

from shapes import dome, prism, ring, save, turned

# 34 m high and 70 m across, with three rows of nine petals. The directions are from OpenStreetMap, and the shape of
# the petals is measured in photos.
MARBLE, WARM, GREY, GLASS = '#f1efe9', '#dcd8ce', '#c2beb4', '#5c6b73'


def skin(rows, thick):
    """A thin shell over rows of points, seen from both sides."""
    rows = np.array(rows)
    high, wide = rows.shape[:2]
    faces = [
        face
        for i in range(high - 1)
        for j in range(wide - 1)
        for a in [i * wide + j]
        for face in ((a, a + 1, a + wide + 1), (a, a + wide + 1, a + wide))
    ]
    back = rows * [1, 1, 1] - [thick, 0, 0]
    return trimesh.util.concatenate([
        trimesh.Trimesh(rows.reshape(-1, 3), faces, process=False),
        trimesh.Trimesh(back.reshape(-1, 3), [face[::-1] for face in faces], process=False),
    ])


def petal(foot, belly, tip, wide, middle, bend):
    """A petal from its foot to its tip, as (radius, height). It is widest at middle, and bend makes it round."""
    rows = []
    for t in np.linspace(0, 1, 17):
        r, z = [(1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(foot, belly, tip)]
        half = wide * (0.8 + 0.2 * math.sin(math.pi / 2 * t / middle) if t < middle else 1 - ((t - middle) / (1 - middle)) ** 1.7)
        rows.append([(r - bend * half * u * u, half * u, z) for u in np.linspace(-1, 1, 11)])
    return skin(rows, 0.4)


def canopy(side):
    """Half of the low leaf over a door. It goes from its point down to the ground."""
    rows = []
    for t in np.linspace(0, 1, 9):
        out = np.array([35.6 - 6.5 * t**1.5, side * 9.4 * t, 8.6 - 8 * t**1.8])
        back = np.array([23 + 3 * t, side * 8.6 * t, 13 - 11.5 * t**1.6])
        rows.append([out + (back - out) * u for u in np.linspace(0, 1, 5)][:: side])
    return skin(rows, 0.3)


def nine(shape, turn):
    return [
        shape.copy().apply_transform(trimesh.transformations.rotation_matrix(math.radians(turn + 40 * i), [0, 0, 1]))
        for i in range(9)
    ]


marble = nine(petal((29.5, 0.8), (33.5, 15), (22.8, 23.6), 9.8, 0.38, 0.42), 3)
marble += nine(petal((19, 6), (25.5, 24), (3.4, 34.3), 8.2, 0.45, 0.5), 23)
warm = nine(petal((21, 8), (21.5, 24), (6, 31.5), 6.4, 0.4, 0.3), 3)
warm += [shape for side in (-1, 1) for shape in nine(canopy(side), 23)]
warm.append(dome(16.5, 6, 23, 36))
glass = [prism(ring(24, 36), 0.8, 8)]
grey = [turned([(37, -4), (37, 0.4), (36, 0.9), (0, 0.9)], 72)]

save(__file__, {MARBLE: marble, WARM: warm, GREY: grey, GLASS: glass})
