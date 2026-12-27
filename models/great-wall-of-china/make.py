import json
import math
import sys
from pathlib import Path

import numpy as np
from trimesh.transformations import rotation_matrix

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, front, panel, placed, save, wall

# The Mutianyu part, from the Great Corner Tower to Tower 14. plan.json has the course of the wall and the outlines
# of the towers. The wall is 7 to 8 m high and 4 to 5 m wide (English Wikipedia), and the towers are measured in
# photos. Which towers carry a small house is partly a guess. Only the main wall has battlements, to keep the file small.
BRICK, LIGHT, PATH, DARK, ROOF = '#a89e8d', '#bdb3a1', '#8d867a', '#38322b', '#66655f'
WALK, PARAPET, WIDE = 6.5, 7.6, 4.8
HOUSES = (2, 4, 9, 11)
brick, light, path, dark, roof = [], [], [], [], []
plan = json.loads(Path(__file__).with_name('plan.json').read_text())

for line in plan['walls']:
    brick.append(wall(line, WIDE, -7, WALK - 0.05))
    path.append(wall(line, WIDE - 0.8, WALK - 0.3, WALK))
    for side in (-1, 1):
        out = side * (WIDE / 2 - 0.2)
        brick.append(wall(line, 0.45, WALK - 0.1, PARAPET, out))

main = np.array(plan['walls'][0])
steps = np.linalg.norm(np.diff(main[:, :2], axis=0), axis=1)
reached = np.concatenate([[0], steps.cumsum()])
for start in np.arange(1, reached[-1] - 2.5, 3.1):
    points = [[np.interp(at, reached, main[:, i]) for i in range(3)] for at in (start, start + 1.9)]
    light += [wall(points, 0.45, PARAPET - 0.05, PARAPET + 0.75, side * (WIDE / 2 - 0.2)) for side in (-1, 1)]

for number, tower in enumerate(plan['towers']):
    spot = tower['at'], tower['turn']
    long, wide = max(tower['long'], 9), max(tower['wide'], 8.5)
    top = WALK + 5.6
    walls = [box(long, wide, -9, top), box(long + 0.5, wide + 0.5, -9, WALK - 1)]
    trim = [box(long + 0.4, wide + 0.4, top - 0.3, top)]
    holes = []
    for turn, out, across in ((0, wide / 2, long), (180, wide / 2, long), (90, long / 2, wide), (270, long / 2, wide)):
        count = 3 if across > 8 else 2
        for i in range(count):
            x = (i - (count - 1) / 2) * across / (count + 0.4)
            is_door = turn in (90, 270) and i == count // 2
            hole = panel(1.5 if is_door else 1, WALK if is_door else WALK + 1, WALK + 2.9, 0.06, thick=0.3)
            turned = rotation_matrix(math.radians(turn), [0, 0, 1])
            holes.append(hole.apply_translation([x, -out, 0]).apply_transform(turned))
        count = round(across / 2.1)
        for i in range(count):
            x = (i + 0.5) * across / count - across / 2
            merlon = box(across / count * 0.62, 0.45, top - 0.05, top + 1.5, (x, 0.22 - out))
            walls.append(merlon.apply_transform(rotation_matrix(math.radians(turn), [0, 0, 1])))
    low = [box(long, 0.45, top - 0.05, top + 0.75, (0, side * (wide / 2 - 0.22))) for side in (-1, 1)]
    low += [box(0.45, wide, top - 0.05, top + 0.75, (side * (long / 2 - 0.22), 0)) for side in (-1, 1)]
    brick += placed(walls + low, *spot)
    light += placed(trim, *spot)
    dark += placed(holes, *spot)
    if number in HOUSES:
        length, depth = long * 0.62, wide * 0.5
        gable = [(-depth / 2 - 0.7, top + 2.5), (depth / 2 + 0.7, top + 2.5), (0.15, top + 4.7), (-0.15, top + 4.7)]
        brick += placed([box(length, depth, top, top + 2.6)], *spot)
        roof += placed([front(gable, length / 2 + 0.5, length + 1).apply_transform(rotation_matrix(math.pi / 2, [0, 0, 1]))], *spot)
        dark += placed([panel(1.1, top, top + 2, depth / 2 + 0.05, thick=0.2)], *spot)

save(__file__, {BRICK: brick, LIGHT: light, PATH: path, DARK: dark, ROOF: roof})
