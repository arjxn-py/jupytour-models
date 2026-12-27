import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[2]))
from shapes import box, prism, ring, save, turned

# 45 m high, with a white egg, a bronze lotus and a glass star on top. The place and the width are from OpenStreetMap.
STONE, RED, WHITE, BRONZE, GLASS = '#dcc399', '#ad6249', '#f0ece2', '#6d6a55', '#bfd4dc'

red = [box(12, 12, -3, 0.8), box(9.6, 9.6, 0.8, 1.6), box(7, 7, 1.6, 4)]
stone = [box(5.6, 5.6, 4, 8.6), box(6.4, 6.4, 8.2, 8.8), box(4.2, 4.2, 8.8, 9.8)]
stone += [turned([(1.7, 9.8), (1.7, 10.4), (1.4, 10.8), (1.15, 35.4), (1.5, 35.8), (1.9, 36.6), (0, 36.6)], 24), box(3.6, 3.6, 36.6, 37.2)]
white = [turned([(0.5, 37.2), (1.1, 38), (1.25, 38.9), (1, 40), (0.5, 40.8), (0, 41)], 20)]
bronze = [turned([(0.3, 40.8), (0.35, 41.4), (1.2, 42.4), (0.9, 42.5), (0, 42)], 12)]
star = [corner for a, b in zip(ring(1.3, 6), ring(0.7, 6, 30)) for corner in (a, b)]
glass = [prism(star, -0.2, 0.2)]
glass[0].apply_transform([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 43.7], [0, 0, 0, 1]])

save(__file__, {STONE: stone, RED: red, WHITE: white, BRONZE: bronze, GLASS: glass}, turn=-3.6)
