import math
import sys
from pathlib import Path


sys.path.append(str(Path(__file__).parents[2]))
from mughal import finial, grown, niche, windows
from shapes import prism, save, turned

# 43 m high. The plan is from OpenStreetMap, and the other heights are measured in photos.
PINK, PALE, SHADE, GOLD = '#d09a7c', '#e4c4ac', '#7a4c3a', '#c9a045'

PLAN = [(-11.9, 19.5), (-11.9, 37.6), (7.6, 37.6), (7.6, 19.6), (15, 19.6), (15, 14.2), (19.3, 14.2), (19.3, 6.2), (29.4, 6.3), (29.4, -13.8), (19.3, -13.9), (19.3, -22.1), (15, -22.1), (15, -26.2), (7.5, -26.2), (7.5, -35), (-11.9, -35.1), (-11.9, -26.3), (-19.9, -26.3), (-19.9, -22.2), (-25.6, -22.2), (-25.6, -14), (-33.9, -14), (-33.9, 6.1), (-25.6, 6.1), (-25.6, 14.1), (-19.9, 14.1), (-19.9, 19.5)]
plan = grown(PLAN, 0)
MIDDLE = (-2.2, -3)


def roof(radius, low, high, at, steps=7):
    """A round roof made of many small steps, with a gold point."""
    profile = [(radius * 1.12, low - 0.6), (radius * 1.12, low)]
    for i in range(steps):
        a, b = math.radians(90 * i / steps), math.radians(90 * (i + 1) / steps)
        z = low + (high - low) * 0.86 * math.sin(b)
        profile += [(radius * math.cos(a), z - 0.35), (radius * math.cos(a), z), (radius * math.cos(b) + 0.15, z)]
    profile += [(radius * 0.2, high - (high - low) * 0.1), (0, high)]
    pale.append(turned(profile, 32, at))
    gold.append(finial(high - 0.4, (high - low) * 0.28, at, thick=0.2))
    for turn in range(0, 360, 45):
        a = math.radians(turn)
        spot = (at[0] + radius * 0.86 * math.cos(a), at[1] + radius * 0.86 * math.sin(a))
        pink.append(turned([(radius * 0.17, low), (radius * 0.17, low + radius * 0.24), (0, low + radius * 0.5)], 8, spot))


pink = [prism(grown(plan, 7), -4, 1.2), prism(grown(plan, 5.6), 1.2, 3)]
pale, shade, gold = [prism(grown(plan, 7.3), 0.9, 1.2)], [], []
pink += [prism(plan, 3, 14)]
for z, by in ((3.2, 0.7), (4.4, 0.45), (5.4, 0.7), (8.6, 0.35), (11.6, 0.6), (13.4, 1.5)):
    (pale if by in (0.7, 1.5) else pink).append(prism(grown(plan, by), z, z + 0.5))
shade += windows(plan, 1.5, 6, 11.4, 2.5, shortest=4, arched=True)
pink += [prism(grown(plan, -3), 14, 17), prism(grown(plan, -6.5), 17, 20.6)]
pale += [prism(grown(plan, -2.4), 16.4, 17), prism(grown(plan, -6), 20, 20.6)]
shade += windows(grown(plan, -3), 1.1, 14.4, 16.2, 2.2, shortest=4, arched=True) + windows(grown(plan, -6.5), 1.1, 17.4, 19.6, 2.2, shortest=4, arched=True)

# Nine domes: one in the middle, four around it, and one on each arm
x, y = MIDDLE
pink.append(turned([(9.4, 18), (9.4, 27), (0, 27)], 24, MIDDLE))
shade += [niche(1.6, 21.4, 25.8, 9.36, MIDDLE, turn) for turn in range(0, 360, 20)]
roof(9.2, 27, 40, MIDDLE)
for a, b in ((-15, -13), (15, -13), (15, 13), (-15, 13)):
    at = (x + a, y + b)
    pink.append(turned([(6.4, 13), (6.4, 20.4), (0, 20.4)], 20, at))
    shade += [niche(1.4, 16.4, 19.4, 6.36, at, turn) for turn in range(0, 360, 30)]
    roof(6.3, 20.4, 28.6, at)
for a, b in ((0, -26), (0, 34), (-25, 0), (25, 0)):
    at = (x + a, y + b)
    roof(4.6, 16.8 if a else 14.4, 22.6 if a else 20, at, 5)

save(__file__, {PINK: pink, PALE: pale, SHADE: shade, GOLD: gold}, turn=-59.8)
