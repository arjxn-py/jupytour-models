import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from shapes import around, beam, box, dome, panel, ring, save, turned

# 26 m high in OpenStreetMap. The other sizes are measured in photos.
CONCRETE, TRIM, DARK, IRON = '#cfcabd', '#b9b3a4', '#3d4044', '#6d7175'
SIDES = 8

walls = [box(5.2, 5.2, -2, 9.2)]
trim = [box(5.8, 5.8, 9.2, 9.8), box(5.5, 5.5, -2, 0.4)]
walls += [turned([(0, 9.8), (2.3, 9.8), (1.75, 20.2), (0, 20.2)], SIDES), turned([(0, 20.6), (2, 20.6), (2, 22.6), (0, 22.6)], SIDES)]
trim += [turned([(0, 20), (1.8, 20), (2.35, 20.6), (0, 20.6)], SIDES), turned([(0, 22.6), (2.7, 22.6), (2.7, 22.9), (0, 22.9)], SIDES)]
dark = [part for z in (3, 7) for part in around(panel(1.1, z, z + 1.7, 2.63, arched=False))]
dark += [part for z in (12, 16.5) for part in around(panel(0.6, z, z + 1.4, 2.15 - (z - 9.8) * 0.045, turn=22.5, arched=False))]
dark += [turned([(0, 22.9), (1.15, 22.9), (1.15, 24.8), (0, 24.8)], SIDES)]
iron = [dome(1.35, 24.8, 0.9, SIDES), box(0.12, 0.12, 25.6, 26)]
posts = ring(2.6, SIDES)
for a, b in zip(posts, posts[1:] + posts[:1]):
    iron += [beam((*a, 22.9), (*a, 24), 0.1), *(beam((*a, z), (*b, z), 0.08) for z in (23.4, 24))]

save(__file__, {CONCRETE: walls, TRIM: trim, DARK: dark, IRON: iron}, turn=52.5)
