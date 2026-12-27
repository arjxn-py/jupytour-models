import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import battlements, crown, finial, four, niche
from shapes import box, dome, panel, prism, ring, save, turned

# The dome is 29 m high. The plan is from OpenStreetMap, and the rest is measured in photos.
STONE, RED, DARK, SHADE = '#a88868', '#8f5a45', '#8c7763', '#3f3028'
MIDDLE = (3.4, -13.6)

# The square tomb with its big dome
stone = [box(19.6, 19.6, -3, 13)]
red = four([box(8.6, 1, -3, 14.2, (0, -9.8)), panel(18.6, 6.4, 6.8, 9.86, arched=False)])
stone += four([niche(6.4, 0, 12.4, 10.36)])
shade = four([niche(5.2, 0, 11.4, 10.42)])
red += four([niche(3.4, 0, 6.6, 10.48)])
shade += four([niche(1.6, 0, 3.4, 10.54)])
for x in (-7.8, -5.6, 5.6, 7.8):
    shade += four([niche(1.3, 8, 11.6, 9.88, x=x), niche(1.3, 1.6, 4.4, 9.88, x=x)])
stone += crown([(-9.6, -9.6), (9.6, -9.6), (9.6, 9.6), (-9.6, 9.6)], 13, 1.1)
stone += [turned([(0.6, 13), (0.5, 15.6), (0.8, 15.8), (0, 16.6)], 8, at) for at in ring(9.5 * 2**0.5, 4, 45)]
stone += [prism(ring(8.7, 16, 11.25), 13, 16.6), *crown(ring(8.6, 16, 11.25), 16.6, 0.8)]
dark = [dome(8.2, 16.4, 10.8, 40)]
stone.append(finial(27, 2, thick=0.5))
for shape in stone + red + shade + dark:
    shape.apply_translation([*MIDDLE, 0])

# The mosque in the west and the guest house in the east, around a yard
stone += [box(46.7, 26.8, -3, 1.6, (0.5, 8.9)), box(8.6, 26.8, 1.6, 9, (-18.5, 8.9)), box(7, 24, 1.6, 7.4, (20.4, 9))]
stone += battlements((-14.2, 22.3), (-14.2, -4.5), 9, 0.9) + battlements((16.9, -3), (16.9, 21), 7.4, 0.8)
shade += [niche(3.6, 1.6, 7, -14.16, at=(0, 8.9), turn=90, x=5.2 * i) for i in range(-2, 3)]
shade += [niche(2.6, 1.6, 6, 16.86, at=(0, 9), turn=-90, x=4.2 * i) for i in range(-2, 3)]
dark += [dome(3.2, 9, 3.6, 24, (-18.5, y)) for y in (0.6, 8.9, 17.2)]
stone += [turned([(3.4, 8.6), (3.4, 9.4), (0, 9.4)], 24, (-18.5, y)) for y in (0.6, 8.9, 17.2)]

save(__file__, {STONE: stone, RED: red, DARK: dark, SHADE: shade}, turn=3.6)
