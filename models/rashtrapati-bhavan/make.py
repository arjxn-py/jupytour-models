import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
import trimesh

from mughal import chhatri, grown, windows
from shapes import box, dome, panel, prism, ring, row, save, turned

# About 55 m high with the flag. The plan is from OpenStreetMap, and the heights are measured in a photo.
RED, CREAM, SHADE, COPPER = '#ad6249', '#dfc89f', '#54402f', '#6d7468'

PLAN = [(-82.5, 94.2), (-20.5, 94.8), (-20.5, 99.9), (20, 100.3), (20.1, 95.6), (84.3, 96.3), (84.5, 73.4), (36.4, 72.9), (37.5, -32.9), (37.9, -74), (77.5, -73.5), (77.8, -96.3), (20.2, -96.9), (19.9, -64.4), (26.4, -64.3), (26.1, -36.7), (-34.2, -37.3), (-33.9, -66.8), (-27.6, -66.7), (-27.3, -97.9), (-84.2, -98.5), (-84.5, -65), (-53.2, -64.7), (-54.5, 59.4), (-82.2, 59.1)]
plan = grown(PLAN, 0)

red = [prism(grown(plan, 0.5), -5, 5.4)]
cream = [prism(plan, 5.4, 19), prism(grown(plan, 1.3), 16, 16.6), prism(grown(plan, -4), 19, 20.4)]
shade = windows(plan, 1.6, 7, 13.4, 5) + windows(plan, 1.4, 17.2, 18.4, 5) + windows(plan, 1.8, 0.6, 3.6, 5, 0.58, arched=True)

# The front in the east: wide stairs, and twelve columns before a dark hall
red += [box(16 - 1.4 * i, 62 - 1.5 * i, -5, 0.6 * (i + 1), (44 - 0.7 * i, 0)) for i in range(9)]
cream += row(turned([(1, 5.4), (0.85, 14.4), (1.3, 15), (1.3, 15.8), (0, 15.8)], 14), [(40.6, 5 * i) for i in (-5.5, -4.5, -3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5, 4.5, 5.5)])
cream += [box(6, 60, 15.8, 19, (39.6, 0)), box(8.4, 62, 16, 16.6, (39.6, 0)), box(5, 6, 5.4, 19, (39.4, 31.6)), box(5, 6, 5.4, 19, (39.4, -31.6))]
shade.append(panel(57, 5.5, 15.7, 37.8, turn=90, arched=False))
for y in (-85, 85):
    at = (79, y)
    cream += row(turned([(0.9, 5.4), (0.8, 14.6), (1.2, 15), (0, 15)], 12), [(86, y + 4 * i) for i in (-2, -1, 0, 1, 2)])
    cream.append(box(6, 21, 15, 19, (85, y)))
    red.append(box(6, 21, -5, 5.4, (85, y)))

# The dome, on a drum with a stone fence like the one in Sanchi
at = (11, 0)
cream += [box(32, 32, 19, 26, at), box(35, 35, 24, 24.7, at), box(28, 28, 26, 27.4, at)]
for x, y in ring(14.6 * 2**0.5, 4, 45):
    body, top = chhatri(5, 26, 6.6, (11 + x, y))
    cream += body + top
red.append(turned([(13.4, 27), (13.4, 33.4), (0, 33.4)], 48, at))
cream += [trimesh.creation.annulus(13.3, 13.8, 0.5).apply_translation([*at, z]) for z in (28.4, 30.2, 32)]
cream += [box(0.5, 0.5, 27.4, 32.6, (11 + x, y)) for x, y in ring(13.7, 48)]
cream.append(turned([(14.4, 33), (14.4, 33.8), (12.4, 34.4), (0, 34.4)], 48, at))
copper = [turned([(12.2, 34), (12.2, 36), (11.6, 36.2)], 48, at), dome(11.6, 36, 9.6, 48, at)]
copper += [turned([(0.9, 45.4), (0.5, 46.4), (0.12, 46.6), (0.08, 55), (0, 55)], 10, at)]
for x in (-30, -8):
    for y in (-52 if x > -20 else -80, 80):
        body, top = chhatri(5, 19, 7, (x, y))
        cream += body + top

save(__file__, {RED: red, CREAM: cream, SHADE: shade, COPPER: copper}, turn=-3.6)
