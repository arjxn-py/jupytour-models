import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, front, panel, ring, save, turned

# 38 m high with the terrace. Widths are from OpenStreetMap and the satellite photo, and the roofs from a photo.
WHITE, BLUE, RED, PAINT, GOLD, DARK = '#e8e4d9', '#2c4670', '#9c3325', '#2f7d7c', '#dba93c', '#3a2320'
STEPS = [(45, 0), (39, 1.85), (33, 3.7)]
FLOOR = 5.55

white, blue, red, paint, gold, dark = [], [], [], [], [], []

for radius, z in STEPS:
    top = z + 1.85
    white.append(turned([(0, z - (8 if z == 0 else 0)), (radius, z - (8 if z == 0 else 0)), (radius, top), (0, top)], 96))
    posts = round(2 * math.pi * radius / 2.6)
    white += around(box(0.28, 0.28, top, top + 1.35, (radius - 0.3, 0)), posts)
    white.append(turned([(radius - 0.36, top + 0.15), (radius - 0.24, top + 0.15), (radius - 0.24, top + 0.95), (radius - 0.36, top + 0.95), (radius - 0.36, top + 0.15)], 96))

stairs = [(32, FLOOR + 0.05), (32, -8), (53, -8), (53, 0.1)]
white += [front([(-x, z) for x, z in stairs], 3.2, 6.4, turn=turn) for turn in (0, 90, 180, 270)]
for turn in (0, 90, 180, 270):
    for side in (3.2, -2.8):
        white.append(front([(-32, FLOOR), (-53, 0), (-53, 1), (-32, FLOOR + 1.1)], side, 0.4, turn=turn))


def roof(profile, ribs):
    blue.append(turned([*profile, (0, profile[-1][1])], 72))
    for (a, low), (b, high) in zip(profile, profile[1:]):
        blue.extend(around(beam((a, 0, low + 0.08), (b, 0, high + 0.08), 0.22), ribs))
    edge, z = profile[0]
    gold.append(turned([(0, z - 0.35), (edge - 0.15, z - 0.35), (edge, z), (0, z)], 72))
    paint.append(turned([(profile[-1][0], z - 0.2), (edge - 0.4, z - 0.36), (edge * 0.8, z - 1.1), (0, z - 1.1)], 72))


roof([(18, 12.2), (16.6, 12.9), (15.2, 14.2), (14, 16)], 72)
roof([(15.3, 19.7), (14, 20.4), (12.6, 21.8), (11.4, 23.8)], 60)
roof([(11, 27.3), (9, 28.3), (6.6, 29.9), (4, 31.8), (2, 33.4), (1.1, 34.2)], 48)

red.append(turned([(0, FLOOR), (12.9, FLOOR), (12.9, 9.6), (0, 9.6)], 48))
paint += [turned([(0, 9.6), (13.6, 9.6), (13.6, 11.4), (0, 11.4)], 48), turned([(0, 16), (13, 16), (13, 18.8), (0, 18.8)], 48)]
paint.append(turned([(0, 23.6), (10.2, 23.6), (10.2, 26.4), (0, 26.4)], 48))
gold += [turned([(0, z), (r, z), (r, z + 0.25), (0, z + 0.25)], 48) for r, z in ((13.7, 9.5), (13.1, 16.2), (13.1, 18), (10.3, 24), (10.3, 25.7))]
red += around(turned([(0.5, FLOOR), (0.5, 11), (0, 11)], 12, (13.9, 0)), 24)
red += around(turned([(0.3, 16), (0.3, 18.8), (0, 18.8)], 8, (13.1, 0)), 24) + around(turned([(0.25, 23.6), (0.25, 26.4), (0, 26.4)], 8, (10.3, 0)), 24)
dark += around(panel(1.9, 6.3, 9.1, 12.97, turn=7.5, arched=False), 24)

gold.append(turned([(1.3, 34), (1.5, 34.5), (0.8, 35), (0.9, 35.5), (1.35, 36.3), (1.3, 37.1), (0.8, 37.7), (0, 38)], 24))
gold.append(front([(-1.5, 23.7), (1.5, 23.7), (1.5, 27.4), (-1.5, 27.4)], 11.4, 0.3))
blue.append(front([(-1, 24.2), (1, 24.2), (1, 26.9), (-1, 26.9)], 11.45))

save(__file__, {WHITE: white, BLUE: blue, RED: red, PAINT: paint, GOLD: gold, DARK: dark}, turn=0)
