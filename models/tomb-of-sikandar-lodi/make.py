import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from mughal import crown, finial, verandah
from shapes import dome, prism, ring, save, turned

# The plan is from OpenStreetMap, and the heights are measured in a photo.
STONE, DARK, SHADE = '#b3a28c', '#7a7065', '#463a30'

stone, shade = verandah(12.4, 1, 7.6, 1.5, 3)
stone += [prism(ring(13.6, 8, 22.5), -3, 1), prism(ring(11.4, 8, 22.5), 7.6, 8.6)]
stone += [prism(ring(8.2, 16, 11.25), 8.6, 11), *crown(ring(8.1, 16, 11.25), 11, 0.9)]
stone += [turned([(0.45, 8.6), (0.35, 12.6), (0, 13)], 8, at) for at in ring(8.2, 16, 11.25)]

save(__file__, {STONE: [*stone, finial(17, 1, thick=0.8)], DARK: [dome(6.9, 10.8, 6.4, 32)], SHADE: shade})
