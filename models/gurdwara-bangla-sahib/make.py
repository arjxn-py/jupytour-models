import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import chhatri, finial, niche, onion
from shapes import box, prism, ring, save, turned

# The plan is from OpenStreetMap, and the heights are measured in two photos. The front is in the south before the turn.
MARBLE, EDGE, GOLD, SHADE = '#f1eee7', '#d9d3c6', '#d6a02f', '#6b6558'

marble = [box(45.2, 26.6, -3, 12), box(24.5, 32, -3, 17.4, (-1, -1.4)), box(50, 38, -3, 1.4, (0, -2)), box(54, 42, -3, 0.7, (0, -2))]
edge = [box(46.4, 27.8, 11.2, 11.8), box(26, 33.4, 16.4, 17, (-1, -1.4)), box(45.8, 27.2, 6.2, 6.6), box(25, 32.6, 6.2, 6.6, (-1, -1.4))]
gold, shade = [], []
for turn, wall in ((0, 13.3), (180, 13.3)):
    for x in (-20, -16, 16, 20):
        for low, high in ((1.6, 5), (7.6, 10.6)):
            edge.append(niche(2.6, low - 0.2, high + 0.5, wall + 0.06, turn=turn, x=x))
            shade.append(niche(1.7, low, high, wall + 0.14, turn=turn, x=x))
for turn, wall in ((90, 22.6), (-90, 22.6)):
    for y in (-10, -5, 0, 5, 10):
        for low, high in ((1.6, 5), (7.6, 10.6)):
            edge.append(niche(2.6, low - 0.2, high + 0.5, wall + 0.06, turn=turn, x=y))
            shade.append(niche(1.7, low, high, wall + 0.14, turn=turn, x=y))
for turn, wall, middle in ((0, 17.4, -1), (180, 14.6, 1)):
    for x in (-9, -5.4, 5.4, 9):
        for low, high in ((1.6, 5), (7.6, 10.6), (12.4, 15.4)):
            edge.append(niche(2.4, low - 0.2, high + 0.5, wall + 0.06, turn=turn, x=x + middle))
            shade.append(niche(1.5, low, high, wall + 0.14, turn=turn, x=x + middle))
    edge.append(niche(7, 1.4, 11.6, wall + 0.1, turn=turn, x=middle))
    shade.append(niche(5, 1.4, 9.8, wall + 0.2, turn=turn, x=middle))

# The big golden dome on a drum with eight sides, and four small ones around it
at = (-1, -1.4)
marble += [prism([(x - 1, y - 1.4) for x, y in ring(7.4, 8, 22.5)], 17, 23.6), box(16, 16, 17, 18.6, at)]
edge += [prism([(x - 1, y - 1.4) for x, y in ring(8.2, 8, 22.5)], 22.8, 23.4)]
shade += [niche(3, 19, 22.4, 6.9, at, turn) for turn in range(0, 360, 45)]
marble.append(turned([(5.6, 23.4), (5.4, 25), (0, 25)], 32, at))
gold += [onion(5.4, 25, 7.6, at, 32, bulge=1.1), finial(32.2, 4, at)]
for x, y in ((-11.4, -15.4), (9.4, -15.4), (-11.4, 12.6), (9.4, 12.6)):
    body, top = chhatri(4.4, 17.4, 5.6, (x, y))
    marble += body
    gold += [onion(1.9, 20.6, 2.9, (x, y), 20, bulge=1.1), finial(23.3, 1.6, (x, y))]
for x in (-21, 21):
    for y in (-11.6, 11.6):
        body, top = chhatri(3, 12, 4.4, (x, y))
        marble += body + top
gold += [prism([(-5, -24), (3, -24), (3, -16), (-5, -16)], 5.6, 6.4)]
marble += [box(0.6, 0.6, 0, 5.8, (x, -23.4)) for x in (-4.6, 2.6)]

save(__file__, {MARBLE: marble, EDGE: edge, GOLD: gold, SHADE: shade}, turn=148)
