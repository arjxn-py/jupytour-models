import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import beam, box, front, panel, prism, row, save, turned

# The plan and the height of 18 m, or 21 m with the roof, are from OpenStreetMap. Windows are measured in photos.
WALL, TRIM, ROOF, GLASS, DOOR = '#f1f0ec', '#dedcd5', '#c9cacb', '#4c5a66', '#7a6a55'
WIDE, NORTH, SOUTH = 25.7, 13.4, -12.4
BAYS = [9.2, 13.8, 18.4, 23]

wall = [box(2 * WIDE, NORTH - SOUTH, -3, 16.2, (0, (NORTH + SOUTH) / 2))]
trim, roof, glass, door = [], [], [], []


def bow(r, y=-9.6):
    """The round middle of the south side."""
    return [(r * math.cos(a), y + r * math.sin(a)) for a in np.radians(np.linspace(180, 360, 25))]


wall.append(prism(bow(7.6), -3, 16.2))
for low, high, out in ((4.1, 4.4, 0.15), (15.2, 15.6, 0.35), (15.6, 16.2, 0.75)):
    trim.append(box(2 * (WIDE + out), NORTH - SOUTH + 2 * out, low, high, (0, (NORTH + SOUTH) / 2)))
    trim.append(prism(bow(7.6 + out), low, high))

# The railing on the roof
for y in (SOUTH + 0.2, NORTH - 0.2):
    trim += [box(2 * WIDE, 0.35, z, z + 0.25, (0, y)) for z in (16.2, 17.5)]
    trim += row(box(0.18, 0.25, 16.4, 17.5), [(x, y) for x in np.arange(-WIDE, WIDE, 0.62)])
    trim += row(box(1, 0.45, 16.2, 17.9), [(x, y) for x in (-25.2, -16.1, -7.6, 7.6, 16.1, 25.2)])
for x in (-WIDE + 0.2, WIDE - 0.2):
    trim += [box(0.35, NORTH - SOUTH, z, z + 0.25, (x, (NORTH + SOUTH) / 2)) for z in (16.2, 17.5)]
    trim += row(box(0.25, 0.18, 16.4, 17.5), [(x, y) for y in np.arange(SOUTH, NORTH, 0.62)])


def window(at, turn, out, low, tall, hood):
    trim.append(panel(1.95, low - 0.25, low + tall + 0.25, out + 0.06, at, turn, arched=False))
    glass.append(panel(1.35, low, low + tall, out + 0.11, at, turn, arched=False))
    trim.extend(panel(w, low + z, low + z + h, out + 0.15, at, turn, arched=False) for w, z, h in ((0.1, 0, tall), (1.35, tall * 0.33, 0.1), (1.35, tall * 0.66, 0.1)))
    if hood == 'flat':
        trim.append(panel(2.3, low + tall + 0.35, low + tall + 0.6, out + 0.35, at, turn, arched=False, thick=0.4))
    if hood == 'gable':
        trim.append(front([(-1.25, low + tall + 0.35), (1.25, low + tall + 0.35), (0, low + tall + 1.05)], out + 0.35, 0.4, at, turn))


for i, x in enumerate(BAYS):
    for side in (-x, x):
        for turn, out, at in ((0, -SOUTH, (side, 0)), (180, NORTH, (side, 0))):
            window(at, turn, out, 5.2, 3.5, 'gable' if i % 2 else 'flat')
            window(at, turn, out, 10.6, 2.6, None)
            window(at, turn, out, 0.6, 2.2, None)
for y in (-9, -4.4, 0.5, 5.4, 10):
    for turn in (90, 270):
        window((0, y), turn, WIDE, 5.2, 3.5, 'gable')
        window((0, y), turn, WIDE, 10.6, 2.6, None)
        window((0, y), turn, WIDE, 0.6, 2.2, None)
for turn in (-52, 0, 52):
    for low, tall in ((5, 4), (10.6, 2.8), (0.6, 2.6)):
        window((0, -9.6), turn, 7.6, low, tall, None)


def column(at, low, high, r=0.62):
    trim.append(turned([(r * 1.45, low), (r * 1.45, low + 0.3), (r * 1.1, low + 0.6), (r, low + 0.8), (r * 0.85, high - 0.8), (0, high - 0.8)], 18, at))
    trim.append(box(r * 2.6, r * 2.6, high - 0.8, high, at))


# The north entrance
wall.append(box(16.4, 13, -3, 4.1, (0, 19.6)))
for x in (-7.1, -2.4, 2.4, 7.1):
    column((x, 25.2), 4.1, 15.2)
for x in (-7.1, 7.1):
    column((x, 20), 4.1, 15.2)
wall.append(box(16.4, 13.4, 15.2, 17, (0, 19.4)))
trim.append(box(17.4, 13.9, 16.6, 17.1, (0, 19.6)))
gable = [(-8.7, 17.1), (8.7, 17.1), (0, 21)]
roof.append(front(gable, 26.4, 25.4, turn=180))
trim += [front(gable, 26.6, 0.4, turn=180)]
wall.append(front([(-6.8, 17.5), (6.8, 17.5), (0, 20.4)], 26.65, 0.2, turn=180))
door += [panel(2.4, 4.2, 9.2, NORTH + 0.1, turn=180)]
for x in (-4.6, 4.6):
    window((x, 0), 180, NORTH, 5.2, 3.5, None)
for x in (-4.6, 0, 4.6):
    window((x, 0), 180, NORTH, 10.6, 2.6, None)

# The round south porch with its balcony
wall.append(prism(bow(10.6), -3, 4.1))
door += [panel(2, 0, 3.2, 10.65, (0, -9.6), turn) for turn in (-60, -36, -12, 12, 36, 60)]
trim += [prism(bow(10.6), 9.6, 9.95), prism(bow(10.9), 15.2, 16.2), prism(bow(11.2), 16, 16.4), prism(bow(10.9), 17.5, 17.75, [bow(10.6)[1:-1]])]
for a in np.radians((188, 216, 252, 288, 324, 352)):
    column((9.9 * math.cos(a), -9.6 + 9.9 * math.sin(a)), 4.1, 15.2)
for low in (4.1, 9.95):
    edge = [(10.4 * math.cos(a), -9.6 + 10.4 * math.sin(a), low + 1) for a in np.radians(np.linspace(182, 358, 33))]
    trim += [beam(a, b, 0.12) for a, b in zip(edge, edge[1:])]
trim += row(box(0.16, 0.25, 16.4, 17.5), [(10.75 * math.cos(a), -9.6 + 10.75 * math.sin(a)) for a in np.radians(np.linspace(182, 358, 50))])
for side in (-1, 1):
    wall += [box(1, 6 - i * 0.6, -3, 4 - i * 0.5, (side * (6.4 + i * 0.9), -21)) for i in range(8)]

# The top floor
wall.append(box(45, 19.4, 16.2, 19.3, (-0.3, 0.7)))
roof += [box(45.6, 20, 19.3, 19.6, (-0.3, 0.7)), box(42, 16.4, 19.6, 20.4, (-0.3, 0.7))]
glass += [part for turn, y in ((0, 9.1), (180, 10.5)) for part in row(panel(1.2, 17.8, 19.1, y, turn=turn, arched=False), [(x, 0) for x in np.arange(-20, 21, 3.3)])]
wall += [box(2.2, 1.3, 17, 22.4, (x, y)) for x in (-19, -9.5, 9.5, 19) for y in (-5.6, 7)]
trim += [box(2.5, 1.6, 22.2, 22.6, (x, y)) for x in (-19, -9.5, 9.5, 19) for y in (-5.6, 7)]
trim.append(box(0.16, 0.16, 20, 29, (0, 0.7)))

save(__file__, {WALL: wall, TRIM: trim, ROOF: roof, GLASS: glass, DOOR: door}, turn=0)
