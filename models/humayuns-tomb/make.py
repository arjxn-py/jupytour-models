import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from mughal import chhatri, finial, four, niche, onion
from shapes import box, panel, prism, ring, save, turned

# 47 m high with the terrace. The plan is from OpenStreetMap, and the heights are measured in a photo from the front.
RED, MARBLE, SHADE, METAL = '#b5674c', '#ece6da', '#5a3428', '#8a7a4e'
TERRACE, ROOF = 7.4, 21.4

red = [box(98, 96, -4, 0.8), box(93, 93, 0.8, TERRACE), box(94, 94, TERRACE - 0.5, TERRACE - 0.1)]
marble, shade, metal = [], [], []

# The arcade of the terrace, with 17 arches on each side
arches = [niche(3.7, 0.9, 5.9, 46.56, x=5.35 * i) for i in range(-8, 9)]
marble += four(arches)
shade += four([niche(2.4, 0.9, 4.9, 46.7, x=5.35 * i) for i in range(-8, 9)])

# The body: a square of eight-sided corners, with a tall gate on each side
corner = 25.4
for x in (-1, 1):
    for y in (-1, 1):
        a, b, c = 6.6, corner, 4.3
        red.append(prism([(x * a, y * a), (x * a, y * b), (x * (b - c), y * b), (x * b, y * (b - c)), (x * b, y * a)][:: x * y], TERRACE, ROOF))
red += [box(45, 45, TERRACE, ROOF)]
red += four([box(17.4, 3, TERRACE, 24.9, (0, -22.6))])
marble += four([box(17.8, 3.4, 24.6, 25, (0, -22.6)), niche(12.4, TERRACE, 22.6, 24.16)])
red += four([niche(11.2, TERRACE, 21.8, 24.22)])
shade += four([niche(9.6, TERRACE, 20.6, 24.3), niche(3.2, TERRACE, 12, 24.36)])
marble += four([panel(7, 13.4, 14, 24.4, arched=False), box(43, 0.5, ROOF - 0.5, ROOF, (0, -22.5))])

# Two rows of arches on the corners, on their front and on their cut edge
for low, high in ((8.2, 13.2), (14.6, 19.8)):
    for x in (-15, 15):
        marble += four([niche(6.2, low, high, 25.46, x=x)])
        shade += four([niche(4.8, low, high - 0.8, 25.54, x=x)])
    marble += [niche(4.2, low, high, 33.02, turn=45 + 90 * i) for i in range(4)]
    shade += [niche(3, low, high - 0.8, 33.1, turn=45 + 90 * i) for i in range(4)]

for x, y in ring(17 * 2**0.5, 4, 45):
    body, top = chhatri(7.6, ROOF, 8, (x, y))
    red += body
    marble += top[:1]
    metal += top[1:]
for x in (-8, 8):
    for tower in four([turned([(0.5, 24.9), (0.5, 27.6), (0.8, 27.8), (0.5, 28.6), (0, 29)], 8, (x, -23))]):
        marble.append(tower)

red.append(turned([(12.4, ROOF), (12.4, 24.4), (0, 24.4)]))
marble.append(turned([(11, 24.4), (11, 29.4), (11.5, 29.8), (10.4, 30), (0, 30)]))
shade += [niche(2.2, 25.2, 28.6, 11.02, turn=i * 22.5) for i in range(16)]
marble.append(onion(10.6, 30, 11.6, bulge=1.03))
metal.append(finial(41.2, 5.8))

save(__file__, {RED: red, MARBLE: marble, SHADE: shade, METAL: metal}, turn=1.4)
