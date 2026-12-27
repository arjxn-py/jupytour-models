import math
import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import battlements, chhatri, finial, niche, onion
from shapes import box, panel, prism, ring, save, turned

# The Lahori Gate with the wall on both sides. The plan is from OpenStreetMap, and the heights are measured in a photo.
# Here the front is in the south, and it is turned to the west at the end.
RED, LIGHT, WHITE, SHADE = '#a9553d', '#bd6d50', '#e9e2d6', '#4e261c'

red, light, white, shade = [], [], [], []


def wall(start, end, high, thick):
    (x, y), (u, v) = start, end
    long = math.hypot(u - x, v - y)
    turn = math.degrees(math.atan2(v - y, u - x))
    middle = ((x + u) / 2, (y + v) / 2)
    red.append(panel(long, -7, high, thick / 2, middle, turn, arched=False, thick=thick))
    light.append(panel(long, high * 0.62, high * 0.66, thick / 2 + 0.25, middle, turn, arched=False, thick=0.4))
    light.append(panel(long, high - 0.6, high - 0.2, thick / 2 + 0.25, middle, turn, arched=False, thick=0.4))
    side = (thick / 2 - 0.4) / long
    shift = ((v - y) * side, -(u - x) * side)
    red.extend(battlements((x + shift[0], y + shift[1]), (u + shift[0], v + shift[1]), high, 1.9, width=1.9, thick=0.8, gap=0.7))


wall((-325, 34.7), (-22, 27), 16, 4)
wall((27, 27), (325, 22.4), 16, 4)
for x, y in ((-325, 34.7), (325, 22.4)):
    red.append(turned([(6.4, -7), (5.6, 17.6), (0, 17.6)], 16, (x, y)))
    body, top = chhatri(6, 17.6, 7, (x, y))
    red += body
    white += top

# The outer wall that hides the gate, with a small tower at both ends
wall((-34, -20), (36, -20), 10.4, 4)
wall((-34, 24), (-34, -20), 10.4, 4)
wall((36, -20), (36, 24), 10.4, 4)
for x in (-34, 34.6):
    red.append(turned([(5.2, -7), (4.8, 12), (0, 12)], 8, (x, -20)))
    red.append(turned([(5.3, 11), (5.3, 12), (0, 12)], 8, (x, -20)))
    body, top = chhatri(6.4, 12, 6.4, (x, -20))
    red += body + top[:1]
    white += top[1:]

# The gate, with a tower on each side
red += [box(41.4, 9, -4, 18, (2, 29.6)), box(49, 14, -4, 13, (2, 39)), box(17, 3, 0, 22, (2, 24.4))]
light += [panel(14.6, 1, 21, 1.56, (2, 24.4), arched=False)]
red += [panel(13.4, 1, 20, 1.62, (2, 24.4), arched=False)]
shade += [niche(7.4, 0, 12.8, 1.74, (2, 24.4))]
light += [niche(8.6, 0, 13.8, 1.68, (2, 24.4))]
for x in (-3.8, 7.8):
    shade += [niche(1.8, 14.4, 18, 1.68, (x, 24.4))]
shade += [niche(1.8, 14.6, 18.2, 1.68, (2, 24.4))]
for x in (-13.4, 17.4):
    corners = [(x + a, 25 + b) for a, b in ring(6.8, 8, 22.5)]
    red += [prism(corners, -4, 22), *[m for a, b in zip(corners, [*corners[1:], corners[0]]) for m in battlements(a, b, 22, 1.4)]]
    for turn in (-45, 0, 45):
        for low, high in ((3, 9), (12.4, 18.4)):
            light += [niche(3.8, low - 0.3, high + 0.6, 6.34, (x, 25), turn)]
            shade += [niche(3, low, high, 6.4, (x, 25), turn)]
    light += [prism([(x + a * 1.03, 25 + b * 1.03) for a, b in ring(6.8, 8, 22.5)], 10.4, 11)]
    body, top = chhatri(7.4, 22, 8.4, (x, 25))
    red += body
    white += top
for x in (-5.8, 9.8):
    red.append(turned([(1.1, 0), (0.9, 27.6), (1.3, 27.8), (0, 27.8)], 10, (x, 23.4)))
    body, top = chhatri(2.4, 27.6, 4, (x, 23.4), posts=6, sides=12)
    red += body
    white += top

# Seven small domes between the two thin towers
for i in range(7):
    x = 2 + (i - 3) * 1.95
    white += [onion(0.86, 25.4, 1.7, (x, 24), 12), finial(27, 0.7, (x, 24))]
    shade += [niche(1.3, 22.4, 24.8, 1.06, (x, 24))]
red += [box(14, 2, 22, 25.4, (2, 24))]

save(__file__, {RED: red, LIGHT: light, WHITE: white, SHADE: shade}, turn=-92.7)
