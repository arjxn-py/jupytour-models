import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from mughal import chhatri, crown, finial, verandah
from shapes import dome, prism, ring, save

# The plan is from OpenStreetMap, and the heights are measured in a photo.
STONE, DARK, BLUE, SHADE = '#b89d80', '#7d7266', '#4f7fae', '#4a3a2d'

stone, shade = verandah(12.4, 1.5, 9, 1.5, 3)
stone += [prism(ring(14, 8, 22.5), -3, 1.5), prism(ring(12, 8, 22.5), 9, 9.6), *crown(ring(12, 8, 22.5), 9.6, 1)]
stone += [prism(ring(6.6, 16, 11.25), 9, 11.4), *crown(ring(6.5, 16, 11.25), 11.4, 0.8)]
blue = []
for x, y in ring(9.4, 8):
    body, top = chhatri(3.2, 9.2, 4.2, (x, y), posts=6, sides=12)
    stone += body + top[1:]
    blue += top[:1]

stone.append(finial(15.9, 1.8))

save(__file__, {STONE: stone, DARK: [dome(5.7, 11.2, 4.9, 32)], BLUE: blue, SHADE: shade}, turn=0)
