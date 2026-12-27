"""Shapes for the make.py scripts. Everything is in metres: x is east, y is north, z is up."""

import math
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import Polygon
from trimesh.visual import TextureVisuals
from trimesh.visual.material import PBRMaterial

SHARP = math.radians(35)


def prism(corners, bottom, top, holes=()):
    """An outline on the ground, pulled up from bottom to top."""
    mesh = trimesh.creation.extrude_polygon(Polygon(corners, holes), top - bottom)
    return mesh.apply_translation([0, 0, bottom])


def box(width, depth, bottom, top, at=(0, 0)):
    x, y = at
    w, d = width / 2, depth / 2
    return prism([(x - w, y - d), (x + w, y - d), (x + w, y + d), (x - w, y + d)], bottom, top)


def ring(radius, sides=48, turn=0):
    """The corners of a circle, or of any regular shape with few sides."""
    angles = np.radians(turn) + np.arange(sides) * 2 * math.pi / sides
    return [(radius * math.cos(a), radius * math.sin(a)) for a in angles]


def turned(profile, sides=48, at=(0, 0)):
    """A profile of (radius, height) points, turned around like on a lathe."""
    mesh = trimesh.creation.revolve(np.array(profile, float), sections=sides)
    return mesh.apply_translation([*at, 0])


def beam(start, end, thick):
    """A square bar between two points. It has no ends, because nobody sees them."""
    start, end = np.array(start, float), np.array(end, float)
    along = (end - start) / np.linalg.norm(end - start)
    side = np.cross(along, [0, 0, 1] if abs(along[2]) < 0.9 else [1, 0, 0])
    side *= thick / 2 / np.linalg.norm(side)
    up = np.cross(along, side)
    corners = [side + up, up - side, -side - up, side - up]
    points = [start + corner for corner in corners] + [end + corner for corner in corners]
    faces = [face for i in range(4) for j in [(i + 1) % 4] for face in ((i, j, j + 4), (i, j + 4, i + 4))]
    return trimesh.Trimesh(points, faces, process=False)


def dome(radius, bottom, height, sides=24, at=(0, 0)):
    """Half a ball, squeezed or stretched to the height."""
    angles = np.radians(np.linspace(0, 90, 7))
    return turned([(radius * math.cos(a), bottom + height * math.sin(a)) for a in angles], sides, at)


def front(corners, out, thick=0.12, at=(0, 0), turn=0):
    """An outline of (x, height) points on a wall. It faces south, out metres from at, before the turn."""
    mesh = prism(corners, 0, thick)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    mesh.apply_translation([0, thick - out, 0])
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1]))
    return mesh.apply_translation([*at, 0])


def panel(width, bottom, top, out, at=(0, 0), turn=0, arched=True, thick=0.12):
    """A window or a door, placed like front."""
    w = width / 2
    corners = [(-w, bottom), (w, bottom)]
    if arched:
        corners += [(w * math.cos(a), top - w + w * math.sin(a)) for a in np.radians(np.linspace(0, 180, 9))]
    else:
        corners += [(w, top), (-w, top)]
    return front(corners, out, thick, at, turn)


def loft(rings):
    """A skin over rings of points, for bodies that are not round. All rings need as many points."""
    count = len(rings[0])
    points = [*np.vstack(rings), np.mean(rings[0], axis=0), np.mean(rings[-1], axis=0)]
    faces = []
    for i in range(count):
        j = (i + 1) % count
        for k in range(0, (len(rings) - 1) * count, count):
            faces += [(k + i, k + j, k + count + j), (k + i, k + count + j, k + count + i)]
        last = (len(rings) - 1) * count
        faces += [(j, i, len(points) - 2), (last + i, last + j, len(points) - 1)]
    mesh = trimesh.Trimesh(points, faces, process=False)
    mesh.fix_normals()
    return mesh


def tube(points, radii, sides=12):
    """A round pipe along points, with a radius at each of them."""
    points = np.array(points, float)
    along = np.gradient(points, axis=0)
    along /= np.linalg.norm(along, axis=1)[:, None]
    side = np.cross(along[0], [0, 0, 1] if abs(along[0][2]) < 0.9 else [0, 1, 0])
    rings = []
    for point, way, radius in zip(points, along, radii):
        side = side - way * np.dot(side, way)
        side /= np.linalg.norm(side)
        up = np.cross(side, way)
        angles = np.arange(sides) * 2 * math.pi / sides
        rings.append(point + radius * (np.outer(np.cos(angles), side) + np.outer(np.sin(angles), up)))
    return loft(rings)


def wall(line, thick, low, high, aside=0):
    """A wall along (x, y, ground) points, from low to high above the ground, and aside metres to the left."""
    line = np.array(line, float)
    along = np.gradient(line[:, :2], axis=0)
    left = np.stack([-along[:, 1], along[:, 0]], axis=1) / np.linalg.norm(along, axis=1)[:, None]
    rings = []
    for (x, y, ground), way in zip(line, left):
        near, far = (np.array([x, y]) + way * (aside + side * thick / 2) for side in (-1, 1))
        rings.append([(*near, ground + low), (*far, ground + low), (*far, ground + high), (*near, ground + high)])
    return loft(rings)


def lattice(low, high, thick):
    """Crossed bars between two rings of points, with thicker bars at the corners."""
    bars = [beam(a, b, thick * 1.7) for a, b in zip(low, high)]
    for i in range(len(low)):
        j = (i + 1) % len(low)
        bars += [beam(low[i], high[j], thick), beam(low[j], high[i], thick), beam(high[i], high[j], thick)]
    return bars


def row(mesh, places):
    """The same shape at several (x, y) places."""
    return [mesh.copy().apply_translation([*place, 0]) for place in places]


def placed(shapes, at, turn):
    """Shapes made around 0, 0, turned counter-clockwise and moved to (x, y, ground)."""
    turning = trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1])
    return [mesh.apply_transform(turning).apply_translation(at) for mesh in shapes]


def around(mesh, times=4):
    """The same shape, repeated around the middle."""
    return [
        mesh.copy().apply_transform(trimesh.transformations.rotation_matrix(2 * math.pi * i / times, [0, 0, 1]))
        for i in range(times)
    ]


def save(script, parts, turn=0):
    """Write model.glb next to the script. Parts are lists of shapes by colour, and turn is in degrees."""
    scene = trimesh.Scene()
    to_gltf = trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0])
    turning = trimesh.transformations.rotation_matrix(math.radians(turn), [0, 0, 1])
    for colour, shapes in parts.items():
        mesh = trimesh.util.concatenate(shapes).apply_transform(to_gltf @ turning)
        mesh = trimesh.graph.smooth_shade(mesh, angle=SHARP)
        rgb = [(int(colour[i : i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)]
        material = PBRMaterial(name=colour, baseColorFactor=[*rgb, 1.0], metallicFactor=0, roughnessFactor=0.9)
        mesh.visual = TextureVisuals(material=material)
        scene.add_geometry(mesh, geom_name=colour)
    file = Path(script).with_name('model.glb')
    file.write_bytes(scene.export(file_type='glb', include_normals=True))
    print(f'{sum(len(g.faces) for g in scene.geometry.values()):,} triangles, {file.stat().st_size / 1e6:.1f} MB')
