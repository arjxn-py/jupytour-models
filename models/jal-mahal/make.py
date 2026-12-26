import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, dome, panel, prism, ring, save, turned

# The plan is from OpenStreetMap and the satellite photo. Heights are measured in photos, from the full lake.
WALL, TRIM, DARK, PAVING, GRASS = '#cf9a5c', '#e3bd86', '#5b3d28', '#d9c6a3', '#5f7d3c'
SIDE, ROOF = 27.5, 9.4


def pavilion(at, radius, floor, sides):
    posts = [box(0.5, 0.5, floor, floor + 3.4, (at[0] + x, at[1] + y)) for x, y in ring(radius * 0.86, sides, 180 / sides)]
    eave = turned([(0, floor + 3.4), (radius * 1.25, floor + 3.2), (radius, floor + 3.9), (0, floor + 3.9)], sides, at)
    top = floor + 3.9 + radius * 0.8
    return posts, [eave, dome(radius * 0.92, floor + 3.9, radius * 0.8, 24, at), turned([(0.25, top - 0.2), (0, top + 1.2)], 8, at)]


square = lambda r: [(-r, -r), (r, -r), (r, r), (-r, r)]
walls = [prism(square(SIDE), -3, ROOF), *around(prism([(-SIDE, -SIDE), (SIDE, -SIDE), (SIDE, 0.5 - SIDE), (-SIDE, 0.5 - SIDE)], ROOF, ROOF + 1))]
trim = [prism(square(SIDE + 0.35), z, z + 0.35, [square(SIDE - 0.5)]) for z in (4.4, ROOF - 0.3)]
paving = [prism(square(SIDE - 0.5), ROOF, ROOF + 0.1), prism(ring(8, 8, 22.5), ROOF, ROOF + 0.6)]
grass = around(prism([(1.8, 1.8), (16, 1.8), (16, 16), (1.8, 16)], ROOF, ROOF + 0.2))
dark = []

for x in np.linspace(-23, 23, 13):
    dark += around(panel(2, 0.8, 3.6, SIDE + 0.04, thick=0.3, at=(0, 0)).apply_translation([x, 0, 0]))
for x in (-19, -14.5, -10, 10, 14.5, 19):
    dark += around(panel(1.2, 5.6, 7.8, SIDE + 0.04, thick=0.3).apply_translation([x, 0, 0]))

# The room in the middle of each side
walls += around(box(11, 4.5, ROOF - 5, ROOF + 3.6, (0, -SIDE + 1.2)))
trim += around(box(12, 5.4, ROOF + 3.6, ROOF + 3.9, (0, -SIDE + 1.2)))
roof = [(5.6 * np.cos(a), ROOF + 3.9 + 2.9 * np.sin(a)) for a in np.radians(np.linspace(0, 180, 13))]
curved = prism(roof, 0, 4.7).apply_transform([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
trim += around(curved.apply_translation([0, 1.2 + 2.35 - SIDE, 0]))
for x in (-3.6, -1.2, 1.2, 3.6):
    dark += around(panel(1.5, ROOF + 0.6, ROOF + 3.1, SIDE + 1.1, thick=0.3).apply_translation([x, 0, 0]))
    dark += around(panel(1.5, ROOF - 3.8, ROOF - 1.4, SIDE + 1.1, thick=0.3).apply_translation([x, 0, 0]))

for corner in square(SIDE + 1.6):
    walls.append(turned([(0, -3), (4.3, -3), (4.3, ROOF + 0.6), (0, ROOF + 0.6)], 8, corner))
    trim.append(turned([(0, ROOF + 0.4), (4.7, ROOF + 0.4), (4.7, ROOF + 0.9), (0, ROOF + 0.9)], 8, corner))
    posts, tops = pavilion(corner, 3.4, ROOF + 0.9, 8)
    walls += posts
    trim += tops

save(__file__, {WALL: walls, TRIM: trim, DARK: dark, PAVING: paving, GRASS: grass}, turn=-7)
