"""Cut local chips in the paving and derive puddle geometry from the result."""
import argparse
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_shore_distance import build as pack_shore
from courtyard_apron_water import build_water
from courtyard_east_puddle_beds import shore_weight
from courtyard_runnel_damp_mask import build as build_damp_mask


ART = Path(__file__).resolve().parent
BASE = 'CourtyardCrownedRainPockets'
NAME = 'CourtyardChippedApron'


def chip_perimeters(points, triangles, color, scale):
    inside = color[:, 2] > .3
    adjacent = [[] for _ in points]
    for a, b, c in triangles:
        adjacent[a].extend((b, c))
        adjacent[b].extend((c, a))
        adjacent[c].extend((a, b))

    upper = points.copy()
    x = MESH_ORIGIN_X - upper[:, 2]
    y = upper[:, 0]
    focus = smooth((x - 12.6) / .52) * (1. - smooth((x - 17.8) / 1.60))
    shape = .50 + .25 * np.sin(45.1*x + 29.5*y) + .25 * np.sin(63.9*x - 39.3*y)
    chips = focus * smooth((shape - .42) / .40)
    for vertex in np.flatnonzero((color[:, 2] < .01) & (chips > .01)):
        neighbors = np.unique(adjacent[vertex])
        neighbors = neighbors[inside[neighbors]]
        if not len(neighbors):
            continue
        # The top retreats while the base is left seated in the mortar.
        direction = upper[neighbors][:, (0, 2)].mean(axis=0) - upper[vertex, (0, 2)]
        length = np.linalg.norm(direction)
        if length < .001:
            continue
        amount = chips[vertex] * scale
        points[vertex, (0, 2)] += direction * (amount * min(.027, .32 * length) / length)
        points[vertex, 1] -= amount * .009


def shallow_sill(x, y):
    """Broaden the shallow shoulders while leaving the dry rolling lane clear."""
    result = np.zeros_like(x)
    for cx, cy, length, width, depth in (
        (14.98, 2.52, .36, .23, .010),
        (15.89, 2.39, .43, .23, .012),
        (17.89, 2.40, .48, .21, .009),
    ):
        along = (x - cx) / length
        across = (y - cy + .28 * (x - cx)) / width
        result = np.maximum(result, depth * smooth((1. - np.hypot(along, across)) / .8))
    return result * smooth((y - 1.98) / .21)


def build(name, strength, spread):
    points, triangles, uv, color = read_surface(ART / f'{BASE}.glb')
    original = points.copy()
    chip_perimeters(points, triangles, color, strength)
    x, y = MESH_ORIGIN_X - points[:, 2], points[:, 0]
    points[:, 1] -= strength * shallow_sill(x, y)
    assert np.max(np.linalg.norm(points - original, axis=1)) < .065
    path = ART / f'{name}.glb'
    mesh(name, points, triangles, uv, color, destination=path)
    water = name + 'Water'
    build_water(path, water, near_length=5.69, shore_weight=lambda y, z: shore_weight(y, z, spread))
    pack_shore(ART, water, name + 'Shore')
    build_damp_mask(water, name + 'DampMask')
    print(f'{name}: {np.count_nonzero(np.any(points != original, axis=1))} modified vertices')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Export a stronger chipped edge as well.')
    build(NAME, 1., 1.12)
    if parser.parse_args().trial:
        build(NAME + 'Wide', 1.65, 1.28)
