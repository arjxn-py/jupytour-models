import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import arch, battlements, crown, niche
from shapes import front, ring, save, turned

# The plan is from OpenStreetMap, and the heights are measured in photos.
RUBBLE, RED, SHADE = '#94705f', '#b0725a', '#402b22'

hole = [(x, y) for x, y in arch(4, -3, 5.6)[2:]]
rubble = [front([(-6.9, -3), (-2, -3), *hole[::-1], (2, -3), (6.9, -3), (6.9, 9), (-6.9, 9)], 3.4, 10.6)]
rubble += battlements((-6.8, -3.1), (6.8, -3.1), 9, 1.1, width=0.9, gap=0.3) + battlements((-6.8, 6.9), (6.8, 6.9), 9, 1.1, width=0.9, gap=0.3)
red, shade = [], []
for out, turn in ((3.6, 0), (7.4, 180)):
    red.append(front([*arch(6, 0, 7.4)[2:], *hole[::-1]], out, 0.3, turn=turn))
    red.append(front([(-3.7, 7.8), (3.7, 7.8), (3.7, 8.7), (-3.7, 8.7)], out, 0.3, turn=turn))
for x in (-6.3, 6.3):
    corners = [(x + a, b - 4.6) for a, b in ring(2.9, 8, 22.5)]
    rubble += [turned([(3.2, -3), (2.9, 10), (0, 10)], 8, (x, -4.6)), *crown(corners, 10, 1.1, width=0.9, gap=0.2)]
    shade += [niche(0.5, low, low + 1.1, 2.86, (x, -4.6), turn) for turn in (-45, 0, 45) for low in (4.4, 7.8)]
    red.append(turned([(3.1, 6), (3.1, 6.3), (0, 6.3)], 8, (x, -4.6)))

save(__file__, {RUBBLE: rubble, RED: red, SHADE: shade}, turn=2.2)
