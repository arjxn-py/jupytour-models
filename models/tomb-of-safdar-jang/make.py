import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from mughal import chhatri, finial, four, niche, onion
from shapes import box, panel, ring, save, turned

# 28 m square and about 40 m high. The plan is from OpenStreetMap, and the rest is measured in a photo from the front.
RED, BUFF, MARBLE, SHADE = '#a9583f', '#d8b48c', '#ebe4d8', '#54301f'
TERRACE, ROOF = 4.8, 19.4

red = [box(50, 50, -4, TERRACE), box(50.8, 50.8, TERRACE - 0.5, TERRACE), box(27.4, 27.4, TERRACE, ROOF)]
buff, marble, shade = [], [], []
buff += four([niche(2.7, 0.4, 3.9, 25.06, x=3.55 * i) for i in range(-6, 7)])
shade += four([niche(1.9, 0.4, 3.4, 25.12, x=3.55 * i) for i in range(-6, 7)])

red += four([box(12.4, 1.6, TERRACE, 21, (0, -13.7))])
buff += four([panel(11, 5.4, 20.2, 14.56, arched=False), box(12.8, 2, 20.8, 21.2, (0, -13.7))])
red += four([niche(8.6, TERRACE, 18.2, 14.64)])
shade += four([niche(7.2, TERRACE, 17.2, 14.7)])
buff += four([panel(6.6, 11.4, 12, 14.78, arched=False)])
for x in (-9.2, 9.2):
    for low, high in ((5.4, 11.2), (12.4, 18)):
        buff += four([panel(5, low - 0.3, high + 0.6, 13.78, at=(0, 0), arched=False).apply_translation([x, 0, 0])])
        red += four([niche(4, low, high, 13.84, x=x)])
        shade += four([niche(3.1, low, high - 0.6, 13.9, x=x)])
buff += four([box(28, 0.6, ROOF - 0.4, ROOF, (0, -13.9))])

for x, y in ring(13.7 * 2**0.5, 4, 45):
    red.append(turned([(2.6, TERRACE), (2.3, 12), (2.3, ROOF), (0, ROOF)], 12, (x, y)))
    for high in (9.4, 12, 15.6, ROOF):
        buff.append(turned([(2.4, high - 0.5), (3, high - 0.2), (3, high), (2.3, high)], 12, (x, y)))
    body, top = chhatri(4.6, ROOF, 6.2, (x, y))
    red += body + top[:1]
    marble += top[1:]
for x in (-5.6, 5.6):
    buff += four([turned([(0.4, 21), (0.4, 23), (0.7, 23.2), (0, 24)], 8, (x, -13.6))])

red.append(turned([(8, ROOF), (8, 21), (7.2, 21), (7.2, 24.2), (0, 24.2)]))
marble += [turned([(7.4, 23.4), (7.8, 24.2), (6.6, 24.4), (0, 24.4)]), onion(6.7, 24.2, 12.4, bulge=1.12), finial(36.2, 3.6)]
shade += [niche(1.6, 21.4, 23.4, 7.22, turn=i * 22.5) for i in range(16)]

save(__file__, {RED: red, BUFF: buff, MARBLE: marble, SHADE: shade}, turn=3.2)
