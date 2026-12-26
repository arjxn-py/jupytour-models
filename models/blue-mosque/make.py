import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, dome, panel, prism, ring, row, save, turned

# The plan is from OpenStreetMap, and the minarets are 64 m high. The main dome is 43 m high inside,
# so it is 45 m here: the 62 m in OpenStreetMap do not fit the photos.
STONE, LEAD, GOLD, DARK = '#cdc8bc', '#8b959d', '#cfa03a', '#4b545c'
stone, lead, gold, dark = [], [], [], []


def tip(at, z, size=1.0):
    gold.append(turned([(0.12 * size, z - 0.2), (0.3 * size, z + 0.5 * size), (0.1 * size, z + size), (0.2 * size, z + 1.4 * size), (0, z + 2.4 * size)], 8, at))


def cap(at, r, z, tall, sides=24, drum=0.0):
    """A lead dome on a low round wall, with a gold tip."""
    if drum:
        stone.append(turned([(0, z - drum), (r, z - drum), (r, z), (0, z)], sides, at))
        lead.append(turned([(0, z - 0.1), (r * 1.05, z - 0.1), (r * 1.05, z + 0.15), (0, z + 0.15)], sides, at))
    lead.append(dome(r, z, tall, sides, at))
    tip(at, z + tall, 0.35 + r / 14)


def windows(half, z, tall, wide, places, turn, at=(0, 0)):
    for x in places:
        part = row(panel(wide, z, z + tall, half + 0.06), [(x, 0)])[0]
        dark.append(row(around(part)[turn], [at])[0])


# The prayer hall climbs in steps to the big dome
for half, low, high in ((27.6, -14, 17), (24.6, 17, 20.5), (14.2, 20.5, 31)):
    stone.append(box(2 * half, 2 * half, low, high))
    lead.append(box(2 * half + 0.7, 2 * half + 0.7, high - 0.1, high + 0.25))
for turn in range(4):
    windows(27.6, 2, 3.4, 1.8, np.arange(-22.5, 23, 5), turn)
    windows(27.6, 7.4, 3, 1.5, np.arange(-22.5, 23, 3.75), turn)
    windows(27.6, 12.4, 2.6, 1.3, np.arange(-22.5, 23, 3.75), turn)
    windows(24.6, 17.6, 2, 1, np.arange(-21, 22, 3), turn)

stone.append(turned([(0, 31), (13.6, 31), (13.6, 34.6), (0, 34.6)], 48))
stone += around(box(1.1, 1.5, 31, 34.4, (13.6, 0)), 28)
dark += around(panel(1, 31.8, 34, 13.7, turn=360 / 56), 28)
cap((0, 0), 13.9, 34.6, 10.4, 56)

for turn in range(4):
    spin = lambda x, y: [(x, y), (-y, x), (-x, -y), (y, -x)][turn]
    at = spin(0, -13)
    stone.append(turned([(0, 20), (11.8, 20), (11.8, 24), (0, 24)], 40, at))
    dark += [panel(0.9, 21, 23.3, 11.85, at, turn * 90 + side) for side in range(-77, 78, 14)]
    cap(at, 12, 24, 8.6, 40)
    for x, y in ((-10.2, -18.6), (0, -21.6), (10.2, -18.6)):
        cap(spin(x, y), 5.2, 20.6, 4.2, 24, 1.6)
        dark += [panel(0.7, 19.2, 20.4, 5.24, spin(x, y), turn * 90 + side) for side in (-50, -25, 0, 25, 50)]
    corner = spin(-15, -15)
    stone.append(turned([(0, 20), (2.9, 20), (2.9, 33.6), (0, 33.6)], 8, corner))
    cap(corner, 2.9, 33.6, 3.6, 16)
    cap(spin(-21, -21), 3.4, 22.4, 3, 20, 2.4)


def minaret(at, high, balconies):
    stone.append(box(4.4, 4.4, -14, 14, at))
    stone.append(turned([(2.2, 14), (1.75, 17), (1.75, high * 0.42), (1.45, high * 0.6), (1.25, high * 0.84), (0, high * 0.84)], 16, at))
    for z in balconies:
        stone.append(turned([(1.5, z - 2), (2.5, z - 0.2), (2.5, z + 1.1), (2.3, z + 1.1), (2.3, z), (0, z)], 16, at))
    lead.append(turned([(1.5, high * 0.84), (1.35, high * 0.87), (0.15, high - 2), (0, high - 2)], 16, at))
    tip(at, high - 2.1, 0.85)


for at in ((-31.2, 25.6), (29.4, 24.8), (-31.8, -29.2), (30.2, -28.6)):
    minaret(at, 64, (27, 36, 45))
for at in ((-32.4, 81.6), (32.2, 81.8)):
    minaret(at, 55, (27, 36))

# The courtyard with its thirty small domes
rect = lambda x, near, far: [(-x, near), (x, near), (x, far), (-x, far)]
stone.append(prism(rect(32, 27.6, 83), -14, 9.6, [rect(23.4, 36, 74.4)]))
lead.append(prism(rect(32.3, 27.6, 83.3), 9.5, 9.8, [rect(23.1, 36.3, 74.1)]))
for x in np.linspace(-27.6, 27.6, 9):
    for y in (32, 78.6):
        if y == 32 or abs(x) > 1:
            cap((x, y), 2.9, 10.4 if y > 40 else 12, 2.1, 16, 1 if y > 40 else 2.4)
for y in np.linspace(38.8, 71.8, 6):
    for x in (-27.6, 27.6):
        cap((x, y), 2.9, 10.4, 2.1, 16, 1)
stone.append(box(8, 9.6, -14, 12.6, (0, 79)))
cap((0, 79), 3.2, 14.4, 2.8, 16, 1.8)
dark += [panel(3, 0, 8.4, 83.9, turn=180), panel(3.4, 0, 8, 36.1, turn=180)]
for turn, reach, places in ((90, 32, np.arange(-79, -29, 5.4)), (270, 32, np.arange(30, 80, 5.4))):
    for y in places:
        for z, tall in ((1.6, 2.6), (5.8, 1.9)):
            dark.append(panel(1.5, z, z + tall, reach + 0.06, (0, abs(y)), turn))
for x in (*np.arange(-28, -6, 5.2), *np.arange(7.2, 29, 5.2)):
    dark += [panel(1.5, z, z + tall, 83.06, (x, 0), 180) for z, tall in ((1.6, 2.6), (5.8, 1.9))]
for x in np.arange(-19, 20, 5.4):
    dark += [panel(3.2, 0, 6.6, -74.34, (x, 0)), panel(3.2, 0, 6.6, 36.06, (x, 0), 180)]
stone.append(turned([(0, 0), (3, 0), (3, 4), (0, 4)], 6, (0, 55)))
cap((0, 55), 3, 4, 1.9, 12)

save(__file__, {STONE: stone, LEAD: lead, GOLD: gold, DARK: dark}, turn=47)
