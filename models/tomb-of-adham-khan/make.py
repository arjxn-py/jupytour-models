import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import crown, finial, verandah
from shapes import dome, prism, ring, save, turned

# The plan is from OpenStreetMap, and the heights are measured in photos.
STONE, DARK, SHADE = '#b59d80', '#8a7a68', '#4a3b2e'

stone, shade = verandah(17.6, 2.4, 10.4, 1.4, 4.2, buttress=1.2)
stone += [prism(ring(19.6, 8, 22.5), -4, 2.4), prism(ring(17.2, 8, 22.5), 10.4, 11.2)]
stone += [turned([(0.7, 10.4), (0.6, 13.4), (0.9, 13.6), (0, 14.6)], 8, at) for at in ring(17, 8, 22.5)]
stone += [prism(ring(10.4, 16, 11.25), 11.2, 15.4), *crown(ring(10.3, 16, 11.25), 15.4, 0.8)]
stone += [turned([(0.5, 11.2), (0.4, 16.8), (0, 17.3)], 8, at) for at in ring(10.5, 16, 11.25)]
stone.append(finial(22.6, 1.8, thick=0.5))

save(__file__, {STONE: stone, DARK: [dome(8.8, 15.2, 7.6, 32)], SHADE: shade})
