import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from mughal import arch, chhatri, niche
from shapes import box, front, panel, ring, row, save, turned

# The highest tower is 49 m. The plan is from OpenStreetMap, and the other heights are measured in a photo. Here the
# front is in the south, and it is turned to the street at the end.
RED, CREAM, SHADE, WHITE = '#a03a2e', '#ecd592', '#5b2a22', '#efe8da'

red, cream, shade, white = [], [], [], []


def tower(radius, low, high, at):
    """A tall tower that bends inwards, red with yellow ribs."""
    tall = high - low
    profile = [(1, 0), (1.02, 0.2), (0.97, 0.4), (0.84, 0.6), (0.62, 0.77), (0.42, 0.87), (0, 0.87)]
    skin = turned([(radius * r, low + tall * z) for r, z in profile], 48, at)
    middle = skin.triangles_center - [*at, 0]
    rib = np.floor((np.degrees(np.arctan2(middle[:, 1], middle[:, 0])) + 360) / 7.5) % 6 < 2
    red.append(skin.submesh([~rib], append=True))
    cream.append(skin.submesh([rib], append=True))
    top = [(0.4, 0.86), (0.56, 0.875), (0.56, 0.9), (0.3, 0.92), (0.24, 0.94), (0.1, 0.96), (0.1, 0.98), (0, 1)]
    cream.append(turned([(radius * r, low + tall * z) for r, z in top], 20, at))


# The low front with the shops, and the main body behind it
red += [box(72, 54, -3, 4.6, (-2, 3)), box(60, 34, 4.6, 9, (-2, 10))]
cream += [box(72.6, 54.6, 4.4, 7, (-2, 3)), box(60.6, 34.6, 8.4, 9.4, (-2, 10)), box(32, 34, 7, 15.4, (-2, 0)), box(33.4, 35.4, 14.4, 15, (-2, 0))]
for x in np.arange(-34, 31, 4):
    if abs(x + 2) > 9 and abs(x + 2) < 30:
        shade.append(panel(2.6, 0, 3.6, 24.06, (x, 0), arched=False))
        red.append(panel(2.6, 5, 6.4, 24.4, (x, 0), arched=False))
        white.append(turned([(0.7, 7), (0.6, 8), (0.9, 8.4), (0, 9.4)], 8, (x, -23.4)))

# The porch in the middle, with a round gable
white += [box(15, 7, -3, 11, (-2, -23)), front([(x - 2, z) for x, z in [(-7.4, 11), (7.4, 11), *[(7.4 * math.cos(a), 11 + 5 * math.sin(a)) for a in np.radians(np.linspace(15, 165, 13))]]], 26.7, 7)]
shade += [front([(x - 2, z) for x, z in arch(7, 0, 9.6)], 26.62, 0.1), front([(x - 2, z + 13.2) for x, z in ring(1.6, 20)], 26.8, 0.1)]
white += row(turned([(0.7, 0), (0.6, 7.6), (1, 8), (0, 8)], 10), [(-7.6, -27), (3.6, -27), (-5.4, -27.4), (1.4, -27.4)])
red += [box(5, 5, 14, 17, (-2, -21))]
tower(2.6, 17, 24.6, (-2, -21))
for x in (-12, 8):
    body, top = chhatri(4.6, 15.4, 6.6, (x, -14))
    cream += body + top
    shade += [niche(3, 9, 13.4, 17.06, (x, 0)), panel(2.6, 0, 3.6, 24.06, (x, 0), arched=False)]
    body, top = chhatri(3.4, 15.4, 5, (x, -4))
    cream += body + top

# The three high towers
cream += [box(15, 15, 15, 24, (-2, 12)), box(16, 16, 23, 23.6, (-2, 12))]
tower(6.2, 24, 49, (-2, 12))
for x, y in ring(6.6 * 2**0.5, 4, 45):
    tower(1.9, 24, 33, (x - 2, y + 12))
for x in (-15.6, 11.6):
    cream += [box(8.6, 8.6, 9, 17.4, (x, 8)), box(9.4, 9.4, 16.6, 17.2, (x, 8))]
    shade += [niche(3, 10.4, 15.4, 4.36, (x, 8), turn) for turn in range(0, 360, 90)]
    tower(3.6, 17.4, 32, (x, 8))

# The square towers at both ends
for x in (-33, 29):
    red.append(box(10.6, 10.6, -3, 7, (x, -19)))
    cream += [box(10, 10, 7, 17, (x, -19)), box(11.4, 11.4, 16.6, 17.2, (x, -19)), box(8, 8, 17, 19.4, (x, -19))]
    for turn in range(0, 360, 90):
        red.append(panel(4, 8.6, 14.4, 5.06, (x, -19), turn, arched=False))
        white.append(niche(2.6, 9, 13.4, 5.14, (x, -19), turn))
    red.append(turned([(4.4, 19.4), (4.2, 21), (3.2, 22.6), (0, 22.6)], 16, (x, -19)))
    cream += [turned([(3.4, 22.4), (3.4, 23), (1.8, 24), (1.8, 24.4), (0.8, 25.2), (0, 26.6)], 16, (x, -19))]
    for a, b in ring(4.4 * 2**0.5, 4, 45):
        body, top = chhatri(2, 17.2, 3.4, (x + a, b - 19), posts=4, sides=10)
        cream += body + top

save(__file__, {RED: red, CREAM: cream, SHADE: shade, WHITE: white}, turn=59.1)
