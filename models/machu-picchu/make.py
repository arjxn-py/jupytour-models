import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, box, front, panel, placed, save, wall

# plan.json has the outlines of the houses and the terraces. Their heights are measured in photos. All larger houses
# get the same gables and doors, although every real one is a little different.
STONE, LIGHT, SHADE, THATCH, DARK = '#a39c8f', '#b5ae9f', '#8b8477', '#9c8456', '#3b362f'
THICK, HIGH = 0.8, 2.8
stone, light, shade, thatch, dark = [], [], [], [], []
plan = json.loads(Path(__file__).with_name('plan.json').read_text())

for house in plan['houses']:
    long, wide, spot = house['long'], house['wide'], (house['at'], house['turn'])
    walls = [box(long, THICK, -9, HIGH, (0, side * (wide - THICK) / 2)) for side in (-1, 1)]
    walls += [box(THICK, wide, -9, HIGH, (side * (long - THICK) / 2, 0)) for side in (-1, 1)]
    stone += placed(walls, *spot)
    if wide < 3.5:
        continue
    rise = wide * 0.42
    gable = front([(-wide / 2, HIGH), (wide / 2, HIGH), (0.3, HIGH + rise), (-0.3, HIGH + rise)], long / 2, THICK, turn=90)
    light += placed(around(gable, 2), *spot)
    doors = max(1, round(long / 5))
    for i in range(doors):
        x = (i + 0.5) * long / doors - long / 2
        door = panel(1, -0.5, 1.9, wide / 2 + 0.04, (x, 0), arched=False, thick=0.2)
        dark += placed(around(door, 2), *spot)
    if house.get('roof'):
        roof = [(-wide / 2 - 0.7, HIGH - 0.3), (wide / 2 + 0.7, HIGH - 0.3), (0, HIGH + rise + 1)]
        thatch += placed([front(roof, long / 2 + 0.7, long + 1.4, turn=90)], *spot)

for line in plan['walls']:
    if len(line) > 1:
        shade.append(wall(line, 0.8, -4, 2))

save(__file__, {STONE: stone, LIGHT: light, SHADE: shade, THATCH: thatch, DARK: dark})
