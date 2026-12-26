import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, dome, panel, prism, ring, save, turned

# The bays are measured in a photo of the front, where 1 pixel is 2.15 cm. The width is from the satellite photo.
PIXEL, MIDDLE, STREET = 0.0215, 798, 1235
WALL, BAY, TRIM, DOME, DARK, GREEN = '#d27d64', '#e5a48f', '#f6dccf', '#dd8f76', '#7d463b', '#23896b'
BIG, WIDE, SMALL = 148, 118, 72

across = lambda x: (x - MIDDLE) * PIXEL
up = lambda y: (STREET - y) * PIXEL

walls, bays, trim, domes, dark, green = [], [], [], [], [], []


def bay(x, foot, top, wide, shutters=True):
    at, r = (across(x), 0), wide * PIXEL / 2
    z, height = up(foot), up(top) - up(foot)
    eave = z + height * (0.66 if wide > SMALL else 0.6)
    bays.append(turned([(0, z), (r, z), (r, eave), (0, eave)], 8, at))
    walls.append(turned([(0, z - 1), (0.55 * r, z - 0.9), (0.75 * r, z - 0.45), (1.02 * r, z), (0, z)], 8, at))
    trim.append(turned([(0, z), (1.08 * r, z), (1.08 * r, z + 0.14), (0, z + 0.14)], 8, at))
    trim.append(turned([(0, eave), (1.3 * r, eave - 0.12), (1.06 * r, eave + 0.18), (0, eave + 0.18)], 16, at))
    high = up(top) - eave - 0.18
    domes.append(dome(1.04 * r, eave + 0.18, high * 0.85, 16, at))
    domes.append(turned([(0.1, eave + high * 0.95), (0, eave + high * 0.95 + 0.7)], 6, at))
    side, out = 0.765 * r, 0.924 * r
    for turn in (-45, 0, 45):
        low, end = z + 0.2 * (eave - z), eave - 0.18
        trim.append(panel(0.86 * side, low - 0.12, end + 0.06, out + 0.03, at, turn))
        dark.append(panel(0.68 * side, low, end, out + 0.06, at, turn))
        if shutters:
            green.append(panel(0.3 * side, low, low + 0.36 * (end - low), out + 0.09, at, turn))


FLOOR = [(798, BIG), (545, BIG), (1053, BIG), (190, WIDE), (1407, WIDE)]
FLOOR += [(x, SMALL) for x in (72, 312, 408, 672, 928, 1187, 1283, 1523)]
for x, wide in FLOOR:
    lift = 0 if wide > SMALL else 8
    bay(x, 895, 705 + lift, wide)
    bay(x, 662, 472 + lift, wide)
    if 480 < x < 1120 or x in (408, 1187):
        bay(x, 440, 252 + lift, wide)
for x in (312, 1283):
    bay(x, 462, 325, SMALL)
for x in (205, 1387):
    bay(x, 468, 285, WIDE)
for x in (97, 1500):
    bay(x, 480, 345, SMALL)
for x in (545, 798, 1048):
    bay(x, 234, 40 if x == 798 else 75, 132)
for x in (672, 922):
    bay(x, 205, 62, 60)
for x in (420, 1170):
    bay(x, 276, 135, 64)
for x in (330, 1262):
    bay(x, 322, 193, 62)

# The street floor
for x, wide in FLOOR:
    trim.append(panel(wide * PIXEL * 1.05, up(1135), up(960 if wide > SMALL else 985), 0.75, (across(x), 0)))
    bays.append(panel(wide * PIXEL * 0.9, up(1130), up(970 if wide > SMALL else 995), 0.82, (across(x), 0)))
    dark.append(panel(wide * PIXEL * 0.26, up(1090), up(1035), 0.9, (across(x), 0), arched=False))


def wall(left, right, low, top, front, back):
    walls.append(box(across(right) - across(left), back - front, up(low), up(top), ((across(left) + across(right)) / 2, (front + back) / 2)))


wall(26, 1570, 1235, 945, -0.65, 6)
wall(30, 1565, 945, 480, 0, 5.5)
wall(58, 1535, 480, 400, 0, 4)
wall(268, 1328, 400, 322, 0, 3.6)
wall(385, 1215, 322, 278, 0, 3.4)
wall(460, 1135, 278, 236, 0, 3.2)
wall(480, 1115, 236, 130, 0.8, 2.6)
trim += [box(34, 1.6, up(948), up(936), (0, -0.7)), box(33.8, 1.2, up(1150), up(1138), (0, -0.5))]
for y, left, right in ((900, 28, 1567), (668, 32, 1563), (446, 460, 1135), (240, 460, 1135)):
    trim.append(box(across(right) - across(left), 0.5, up(y) - 0.1, up(y) + 0.1, ((across(left) + across(right)) / 2, -0.1)))

# The two courtyards behind, from the satellite photo
rect = lambda left, right, near, far: [(left, near), (right, near), (right, far), (left, far)]
walls.append(prism(rect(-19, 14, 5.5, 57), 0, 8.5, [rect(-11.5, 10, 13, 32), rect(-16, 4.5, 38, 54)]))
trim.append(prism(rect(-19.3, 14.3, 5.6, 57.3), 8.5, 8.8, [rect(-11.2, 9.7, 13.3, 31.7), rect(-15.7, 4.2, 38.3, 53.7)]))
domes += [dome(1.1, 8.8, 1.2, 12, (x, 9)) for x in (-4, -1.7, 0.6, 2.9, 5.2)]

save(__file__, {WALL: walls, BAY: bays, TRIM: trim, DOME: domes, DARK: dark, GREEN: green}, turn=77)
