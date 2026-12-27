import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import arch, battlements, chhatri, niche
from shapes import box, front, panel, ring, save, turned

# The Bada Darwaza, the big gate in the west. The walls are 18 m high. The plan is from OpenStreetMap, and the rest is
# measured in a photo. Here the front is in the south, and it is turned to the west at the end.
RED, RUBBLE, PALE, SHADE = '#a5583e', '#b09a7c', '#ddd0b8', '#40281f'

rubble, red, pale, shade = [box(47.3, 11, -5, 17, (0.3, 2.5))], [], [], []
for x in (-15.4, 16.2):
    rubble.append(turned([(9, -5), (8.6, 0), (7.9, 17.6), (7.9, 18), (0, 18)], 28, (x, -5)))
    corners = [(x + a, b - 5) for a, b in ring(7.6, 14)]
    rubble += [m for a, b in zip(corners, [*corners[1:], corners[0]]) for m in battlements(a, b, 18, 1.2, width=1.2)]
    shade += [niche(1, 9.4, 11.4, 8.3, (x, -5), turn) for turn in (-40, 0, 40)]
rubble += battlements((-7, -2.9), (7, -2.9), 17, 1.1)

# The red middle between the two towers
red += [box(14, 5, -5, 19.4, (0.4, -4.6)), *battlements((-6.5, -7), (7.3, -7), 19.4, 1)]
red += [front([(a + 0.4, b) for a, b in arch(8.6, 0, 14)], 7.2, 0.2)]
shade += [front([(a + 0.4, b) for a, b in arch(7, 0, 12.8)], 7.3, 0.2)]
red += [front([(a + 0.4, b) for a, b in arch(5.6, 0, 9.4)], 7.4, 0.2)]
shade += [front([(a + 0.4, b) for a, b in arch(3.8, 0, 7)], 7.5, 0.2)]
pale += [panel(8, 14.1, 16, 7.16, at=(0.4, 0), arched=False), panel(3, 8, 8.7, 7.56, at=(0.4, 0), arched=False)]
for x in (-4.6, 0.4, 5.4):
    shade += [niche(1.1, 16.6, 18.4, 7.22, x=x)]
    if x != 0.4:
        red += [box(2.2, 1.2, 16, 16.4, (x, -7.6)), box(2.4, 1.6, 18.7, 19, (x, -7.6))]
body, top = chhatri(6, 18, 8, (16.2, 3), posts=8)
rubble += body + top

save(__file__, {RED: red, RUBBLE: rubble, PALE: pale, SHADE: shade}, turn=-51.4)
