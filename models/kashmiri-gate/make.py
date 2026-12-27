import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import arch, battlements, niche
from shapes import box, front, save

# The plan is from OpenStreetMap, and the heights are measured in photos. The front is turned to the west at the end.
BRICK, PLASTER, SHADE = '#a87b5c', '#c9ad8a', '#4a3426'

brick, plaster, shade = [], [], []
right, left = [[(x + shift, y) for x, y in arch(3.3, -3, 4.3)[2:]] for shift in (-4.1, 4.1)]
brick.append(front([(-9.9, -3), (-5.75, -3), *right[::-1], (-2.45, -3), (2.45, -3), *left[::-1], (5.75, -3), (9.9, -3), (9.9, 7.4), (-9.9, 7.4)], 4.9, 9.8))
for turn in (0, 180):
    for x in (-4.1, 4.1):
        big = [(a + x, b) for a, b in arch(5.2, 0, 5.8)]
        small = [(a + x, b) for a, b in arch(3.3, 0, 4.3)]
        plaster.append(front([*big[2:], *small[2:][::-1]], 5.1, 0.25, turn=turn))
    for x in (-8.4, 0, 8.4):
        shade += [niche(1.3, 3.8, 6.2, 4.96, turn=turn, x=x), niche(1.3, 0, 2.2, 4.96, turn=turn, x=x)]
    plaster += [box(20.2, 0.3, 7, 7.4, (0, -5 if turn else 5))]
brick += battlements((-9.9, -4.6), (9.9, -4.6), 7.4, 1.2, width=0.95, gap=0.15) + battlements((-9.9, 4.6), (9.9, 4.6), 7.4, 1.2, width=0.95, gap=0.15)
brick += [box(5, 4, -3, 4.8, (x, 0)) for x in (-12.4, 12.4)]

save(__file__, {BRICK: brick, PLASTER: plaster, SHADE: shade}, turn=-64.9)
