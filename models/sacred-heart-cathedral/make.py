import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, dome, front, panel, prism, ring, row, save, turned

# The plan is from OpenStreetMap, and the heights are measured in a photo. The front faces south after the turn.
RED, CREAM, SHADE, ROOF = '#a8402f', '#e8d3a4', '#3b2c28', '#8d5a45'

red = [box(28.2, 11.8, -2, 16, (0, -17.6)), box(21.4, 42, -2, 14, (0, 9)), box(21.4, 4, -2, 17, (0, -21.4))]
roof = [front([(-10.9, 14), (10.9, 14), (0, 18.4)], 12, 42)]
cream, shade = [], []
for high in (5, 5.6, 11, 15.6):
    cream.append(box(28.9 if high > 5.6 else 29.2, 12.5, high, high + 0.45, (0, -17.6)))
cream.append(box(22, 5, 16.6, 17.2, (0, -21.4)))

# The middle: four white columns, a gable and a clock
cream += row(turned([(0.55, 5.8), (0.5, 12.6), (0.75, 13), (0, 13)], 12), [(x, -24.4) for x in (-4.4, -2.6, 2.6, 4.4)])
cream += [box(11, 2.6, 13, 14, (0, -24)), front([(-5.8, 14), (5.8, 14), (0, 16.4)], 25.2, 2)]
cream += [front([(x, 20 + y) for x, y in ring(2.5, 24)], 23.8, 1.4), box(8, 1.6, 17, 18.2, (0, -23))]
shade += [front([(x, 20 + y) for x, y in ring(1.6, 24)], 23.9, 0.2), panel(3, 6, 11.4, 23.56)]
cream += [turned([(0.7, 22), (0.5, 24), (0.7, 25), (0, 25.6)], 10, (0, -22.6)), panel(3.8, 5.8, 12, 23.5)]
for x in (-3.8, 0, 3.8):
    cream.append(panel(3, 0, 4.4, 23.5, at=(x, 0)))
    shade.append(panel(2.3, 0, 3.9, 23.6, at=(x, 0)))
for x in (-10.8, 10.8):
    cream += [panel(3, 0.6, 4.2, 23.56, at=(x, 0)), panel(3, 7, 10.4, 23.56, at=(x, 0), arched=False), panel(2.6, 12, 14.8, 23.56, at=(x, 0), arched=False)]
    shade += [panel(2, 0.6, 3.6, 23.66, at=(x, 0)), panel(1.8, 7.4, 10, 23.66, at=(x, 0)), panel(1.5, 12.3, 14.4, 23.66, at=(x, 0), arched=False)]
    cream += [box(0.9, 0.7, -2, 16, (x + side * 2.7, -23.6)) for side in (-1, 1)]

    # The towers, smaller on each floor
    at = (x, -19.6)
    red += [box(5.6, 5.6, 16, 22.4, at), prism([(x + a, b - 19.6) for a, b in ring(2.3, 8, 22.5)], 23, 27.4)]
    cream += [box(6.6, 6.6, 22, 23, at), turned([(2.9, 27.2), (3, 27.8), (1.9, 28), (1.7, 30), (2, 30.2), (0, 30.2)], 16, at)]
    cream += [box(1, 1, 16, 22.4, (x + a, b - 19.6)) for a, b in ring(3.9, 4, 45)]
    cream += [turned([(0.35, 23), (0.3, 27), (0.5, 27.3), (0, 27.3)], 8, (x + a, b - 19.6)) for a, b in ring(2.6, 8, 22.5)]
    red += [dome(1.7, 30.2, 2.2, 16, at)]
    cream += [turned([(0.3, 32), (0.2, 33.4), (0, 34)], 8, at)]
    for turn in range(0, 360, 90):
        shade += [panel(2, 17.4, 21.4, 2.86, at, turn), panel(1.1, 23.6, 26.6, 2.2, at, turn)]
for turn, out in ((90, 10.76), (-90, 10.76)):
    for y in (-6, -0.6, 4.8, 10.2, 15.6, 21, 26.4):
        cream.append(panel(2.6, 3, 10.4, out, (0, y), turn))
        shade.append(panel(1.9, 3.4, 9.8, out + 0.08, (0, y), turn))

save(__file__, {RED: red, CREAM: cream, SHADE: shade, ROOF: roof}, turn=178.2)
