import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import chhatri, finial, grown, niche, windows
from shapes import box, dome, panel, prism, ring, row, save, turned

# The North Block and the South Block. The plan and the heights of the domes are from OpenStreetMap, and the rest is
# measured in photos.
RED, CREAM, SHADE = '#ad6249', '#dcc299', '#5b4336'

NORTH = [(15, 155), (50, 155), (50, 168), (41, 168), (40, 192), (171, 192), (174, 107), (166, 107), (166, 82), (173, 82), (173, 69), (100, 68), (100, 50), (88, 50), (88, 67), (62, 67), (62, 50), (50, 49), (50, 98), (-28, 96), (-28, 46), (-40, 45), (-41, 65), (-69, 65), (-70, 48), (-84, 47), (-84, 96), (-179, 96), (-179, 106), (-171, 106), (-171, 131), (-181, 131), (-180, 143), (-171, 143), (-171, 148), (-82, 149), (-82, 188), (-33, 188), (-32, 154)]
SOUTH = [(10, -154), (-28, -155), (-27, -178), (-20, -178), (-25, -191), (-75, -192), (-76, -150), (-178, -149), (-178, -139), (-170, -139), (-170, -112), (-181, -112), (-182, -101), (-80, -99), (-81, -48), (-67, -47), (-67, -66), (-40, -65), (-40, -49), (-28, -49), (-28, -92), (50, -90), (50, -44), (65, -44), (65, -63), (94, -63), (94, -44), (105, -43), (106, -63), (181, -64), (181, -76), (173, -76), (173, -102), (181, -102), (182, -113), (176, -113), (178, -184), (110, -184), (110, -190), (56, -191), (56, -176), (55, -154)]

red, cream, shade = [], [], []
for outline in (NORTH, SOUTH):
    outline = grown(outline, 0)
    red.append(prism(grown(outline, 0.5), -5, 6))
    cream += [prism(outline, 6, 20), prism(grown(outline, 0.9), 17, 17.6), prism(grown(outline, -5), 20, 21.4)]
    shade += windows(outline, 1.4, 8, 11.4, 6.2) + windows(outline, 1.1, 13.2, 15.4, 6.2) + windows(outline, 1.6, 0.6, 3.6, 6.2, 0.58, arched=True)

for y, way in ((120.4, 1), (-122, -1)):
    # The big dome over the gate, with four small ones around it
    at = (17, y)
    cream += [box(34, 34, 18, 25, at), box(35.4, 35.4, 23.6, 24.2, at), turned([(12.4, 25), (12.4, 28), (10.6, 28.4), (10.6, 38), (11.6, 38.4), (10.8, 39.6), (0, 39.6)], 32, at)]
    shade += [niche(2.2, 29.4, 36.4, 10.64, at, turn) for turn in range(0, 360, 30)]
    cream += [turned([(0.6, 28.4), (0.5, 37), (0.8, 37.6), (0, 37.6)], 8, (at[0] + a, at[1] + b)) for a, b in ring(11.6, 16)]
    cream += [dome(10.4, 39.4, 12, 40, at), turned([(2, 50.8), (1.6, 54), (2.2, 54.4), (0, 56)], 12, at), finial(55.4, 4.6, at)]
    for x, z in ring(12 * 2**0.5, 4, 45):
        body, top = chhatri(6, 25, 9.4, (at[0] + x, at[1] + z))
        cream += body + top
    gate, turn = (11, y - way * 24.4), 0 if way > 0 else 180
    red += [box(20, 5, -5, 19, gate), niche(9, 0, 15, 2.6, gate, turn)]
    shade.append(niche(7.4, 0, 14, 2.7, gate, turn))

    # Pillars and a small pavilion at both ends of the yard, and at the ends in the east
    for x, z in ((57, way * 55), (-34.4, way * 52), (160.4, way * 92), (-172, way * 118)):
        red.append(box(15, 15, -5, 6.4, (x, z)))
        cream += [box(11, 11, 6, 19, (x, z)), box(15.4, 15.4, 18, 20, (x, z)), box(17, 17, 20, 20.6, (x, z)), box(12, 12, 20, 24, (x, z))]
        cream += row(turned([(0.75, 6.4), (0.65, 17.4), (0.95, 18), (0, 18)], 7), [(x + a, z + b) for a in (-6.6, -2.2, 2.2, 6.6) for b in (-6.6, -2.2, 2.2, 6.6) if max(abs(a), abs(b)) > 5])
        shade += [panel(8, 6.6, 17.6, 5.56, (x, z), side, arched=False) for side in range(0, 360, 90)]
        body, top = chhatri(8, 24, 11, (x, z))
        cream += body + top

save(__file__, {RED: red, CREAM: cream, SHADE: shade}, turn=-4)
