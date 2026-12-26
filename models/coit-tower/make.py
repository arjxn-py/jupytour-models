import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, panel, prism, save, turned

# 64 m high in OpenStreetMap. The other sizes are measured in photos.
CONCRETE, TRIM, DARK = '#d6cfc0', '#c4bcab', '#55565a'
FLUTES = 24


def fluted(radius, bottom, top):
    corners = []
    for i in range(FLUTES * 4):
        angle = i * math.pi / FLUTES / 2
        r = radius - 0.28 * abs(math.sin(FLUTES * angle / 2))
        corners.append((r * math.cos(angle), r * math.sin(angle)))
    return prism(corners, bottom, top)


walls = [box(20, 20, -4, 1.6), box(15.5, 15.5, 1.6, 9.5), fluted(5.9, 9.5, 57.2)]
walls += [turned([(0, 57.2), (4.9, 57.2), (4.9, 63), (4.3, 64), (0, 64)])]
trim = [box(16.2, 16.2, 9.5, 10.1), turned([(0, 56.6), (6.05, 56.6), (6.05, 57.4), (0, 57.4)])]
trim += [box(6.6, 1.2, 1.6, 8, (0, -8))]
dark = around(panel(2.6, 46, 53.4, 5.92, thick=0.4), 8) + around(panel(0.9, 54.4, 55.6, 5.92, arched=False, thick=0.4), 24)
dark += around(panel(2, 58, 62.2, 4.95, thick=0.4), 8)
dark += [panel(2.4, 1.6, 5.4, 8.65, arched=False)]
dark += [panel(1.4, 3, 7, 7.8, turn=turn, arched=False) for turn in (90, 180, 270)]

save(__file__, {CONCRETE: walls, TRIM: trim, DARK: dark}, turn=14.5)
