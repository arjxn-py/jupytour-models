import math
import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, front, panel, ring, save, turned

# 42 m high, with an arch of 9.1 m. The plan is from OpenStreetMap, and the rest is measured in a photo.
STONE, LIGHT, SHADE = '#c9a981', '#d8bd98', '#9c7f5c'
WIDE, DEEP, ARCH, SPRING = 27.3, 17.7, 4.55, 19.8


def arc(radius):
    return [(radius * math.cos(a), SPRING + radius * math.sin(a)) for a in np.radians(np.linspace(180, 0, 25))]


def around_all(low, high, out):
    """A ledge around both legs, and not across the arch."""
    legs = (WIDE / 2 - ARCH)
    return [box(legs + out, DEEP + 2 * out, low, high, (side * (ARCH + legs / 2 + out / 2), 0)) for side in (-1, 1)]


half = WIDE / 2
body = [(-half, -3), (-ARCH, -3), *arc(ARCH), (ARCH, -3), (half, -3), (half, 29), (-half, 29)]
stone = [front(body, DEEP / 2, DEEP)]
light = around_all(-3, 1.6, 0.5) + around_all(13.6, 14.6, 0.35) + around_all(19, 19.8, 0.25)

# The big ledge and the steps on top
light += [box(WIDE + 0.8, DEEP + 0.8, 27.4, 28.2), box(WIDE + 1.4, DEEP + 1.4, 29, 29.8), box(WIDE + 2.4, DEEP + 2.4, 29.8, 30.7)]
stone += [box(25.8, 16.4, 30.7, 33.2), box(24.4, 15.2, 33.2, 35.2), box(19.4, 12.4, 35.2, 40.2)]
light += [box(24.9, 15.7, 34.6, 35.2), box(20, 13, 39.4, 40.2)]
stone += [box(9, 9, 40.2, 40.9), turned([(3.6, 40.9), (3.3, 41.5), (1.8, 42), (0, 42)], 24)]

shade = []
for turn in (0, 180):
    light.append(front([*arc(5.7), *reversed(arc(ARCH))], DEEP / 2 + 0.25, 0.3, turn=turn))
    light.append(front([(-0.7, 24.2), (0.7, 24.2), (0.95, 27.4), (-0.95, 27.4)], DEEP / 2 + 0.5, 0.6, turn=turn))
    light.append(panel(12, 36, 38.8, 6.35, turn=turn, arched=False))
    for x in (-9.4, 9.4):
        light.append(front([(x + a, 23.8 + b) for a, b in ring(1.35, 24)], DEEP / 2 + 0.25, 0.3, turn=turn))
        shade.append(front([(x + a, 23.8 + b) for a, b in ring(0.95, 24)], DEEP / 2 + 0.32, 0.1, turn=turn))
    # Letters are too small to see, so they are one dark line.
    shade.append(panel(7.4, 37, 37.9, 6.45, turn=turn, arched=False))

save(__file__, {STONE: stone, LIGHT: light, SHADE: shade}, turn=87.7)
