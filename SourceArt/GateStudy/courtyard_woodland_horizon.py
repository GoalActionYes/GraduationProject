"""Build the rising soil and staggered trees behind the playable woodland."""
import argparse
from math import exp, sin
from random import Random

import numpy as np

from courtyard_target import Surface
from courtyard_woodland_crowns import tree


# Meshes use metres from X=52 m. Leave the continuation of the walk open.
INNER_TREES = (
    (1.50, -3.52, 5.20, 1.66, .112),
    (2.83, 3.67, 5.78, 1.72, .108),
    (4.20, -.77, 4.10, 1.10, .115),
    (5.40, 2.68, 4.78, 1.36, .082),
    (6.80, -4.88, 6.16, 1.88, .129),
    (7.42, 4.72, 5.81, 1.78, .112),
    (8.17, -.82, 4.40, 1.31, .084),
    (6.15, 1.34, 4.45, 1.18, .105),
)
OUTER_TREES = (
    (10.82, -4.94, 5.08, 1.64, .097),
    (12.29, -2.93, 4.66, 1.54, .074),
    (13.58, -.38, 4.34, 1.40, .073),
    (14.32, 2.27, 4.89, 1.48, .082),
    (12.68, 4.74, 5.18, 1.63, .084),
    (16.23, -5.96, 4.98, 1.58, .085),
    (17.71, -3.39, 4.32, 1.52, .079),
    (19.15, 1.08, 4.10, 1.56, .084),
    (18.20, 4.07, 5.47, 1.58, .100),
    (16.83, 6.51, 5.38, 1.76, .113),
)


def soil_height(x, y):
    slope = min(1., max(0., (x - 2.3) / 10.6))
    edge = min(1., max(0., (abs(y - .18 * x) - .35) / 3.2))
    mound = .57 * exp(-((x - 12.) / 8.) ** 2 - ((y + 3.3) / 3.1) ** 2)
    return -.23 + slope * (.37 + .46 * edge + mound + .12 * sin(.39 * y + .62 * x))


def soil():
    part = Surface()
    across = np.linspace(-11., 11., 67)
    along = np.linspace(0., 24., 79)
    for x in along:
        for y in across:
            part.pos.append((x, soil_height(x, y), y))
            part.uv.append((x / 1.9, y / 1.9))
            moss = .5 + .5 * sin(.88 * x - .73 * y)
            part.color.append((.21 + .07 * moss, .22 + .08 * moss, .12 + .03 * moss, 1.))
    columns = len(across)
    for row in range(len(along) - 1):
        for col in range(columns - 1):
            a = row * columns + col
            b, c, d = a + 1, a + columns, a + columns + 1
            part.tris.extend(((a, b, c), (b, d, c)))
    part.export('CourtyardWoodlandHorizonSoil')


def grove(name, layout, seed, tint):
    rng = Random(seed)
    trunks, leaves = Surface(), Surface()
    for x, y, height, reach, radius in layout:
        first_trunk, first_leaf = len(trunks.pos), len(leaves.pos)
        tree(trunks, leaves, rng, x, y, height, reach, radius,
             branch_count=5, first_branch=.52 + rng.uniform(-.06, .08))
        base = soil_height(x, y) + .21
        for part, start in ((trunks, first_trunk), (leaves, first_leaf)):
            part.pos[start:] = [(a, b + base, c) for a, b, c in part.pos[start:]]
        leaves.color[first_leaf:] = [
            (r * tint[0], g * tint[1], b * tint[2], alpha)
            for r, g, b, alpha in leaves.color[first_leaf:]
        ]
    trunks.export(name + 'Trunks')
    leaves.export(name + 'Canopy')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Export an extra outer row for comparison.')
    soil()
    grove('CourtyardWoodlandHorizonInner', INNER_TREES, 77358, (.81, .70, .73))
    if parser.parse_args().trial:
        grove('CourtyardWoodlandHorizonOuter', OUTER_TREES, 77359, (.69, .67, .71))
