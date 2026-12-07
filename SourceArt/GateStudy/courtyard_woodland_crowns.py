"""Build the broadleaf canopy and low woodland backdrop beyond the moon gate.

Coordinates are metres from the shared pivot at world X=36.00 m. The
rocks and walk collisions remain separate from these foliage meshes.
"""
from math import cos, sin, tau
from random import Random

import numpy as np

from courtyard_bamboo_depth import lance, tube
from courtyard_target import Surface


# Longitudinal position, displacement from the trail, height, crown radius.
TREES = (
    (1.8, 2.85, 4.4, 1.68), (4.4, -2.7, 4.1, 1.77),
    (6.8, 2.62, 4.85, 2.1), (8.1, -3.3, 5.7, 2.1),
    (12., -2.42, 4.56, 1.86), (12.8, 2.95, 5.2, 2.25),
    (16.3, -2.6, 4.04, 1.8), (17.5, 2.2, 4.38, 1.95),
    (19.9, -.94, 4., 1.72), (21.2, 1.8, 4.55, 1.82),
    (23., -3.25, 5.18, 2.0), (24.1, -.35, 4.03, 1.73),
)
UNDERSTORY = (
    (7.3, -2.1), (9.6, 2.4), (11.7, -1.9), (13.1, 2.0),
    (14.4, -2.3), (16.4, 1.84), (18.2, -1.32), (19.9, .6),
    (20.6, 3.05), (21.1, -2.9), (23.6, -.9), (24.9, 1.1),
)


def vector(heading, reach, rise):
    return np.array((cos(heading) * reach, rise, sin(heading) * reach))


def spray(leaves, rng, root, heading, spread, tint):
    for i in range(15):
        a = heading + rng.uniform(-1.3, 1.3)
        position = root + vector(a, rng.uniform(.04, spread), rng.uniform(-.24, .25))
        tone = rng.uniform(.68, 1.19)
        lance(leaves, position, a + (-1)**i * rng.uniform(.28, 1.28),
              rng.uniform(.15, .31), rng.uniform(.056, .123),
              rng.uniform(-.13, .11), (*[value * tone for value in tint], 1.))


def tree(trunks, leaves, rng, x, side, height, radius, trunk_radius=.105, *,
         branch_count=10, first_branch=.35):
    root = np.array((x, -.23, side))
    lean = vector(rng.uniform(0, tau), rng.uniform(.17, .54), 0.)
    bark = (.118, .096, .061, 1.)
    leaf_tone = rng.uniform(.80, 1.12)
    tint = (.153 * leaf_tone, .222 * leaf_tone, .074 * leaf_tone)

    def center(t):
        return root + lean * t * t + np.array((0., t * height, 0.))

    for j in range(7):
        a, b = j / 7., (j + 1) / 7.
        tube(trunks, center(a), center(b),
             trunk_radius * (1. - .89 * a), trunk_radius * (1. - .89 * b), bark)

    turn = rng.uniform(0., tau)
    for j in range(branch_count):
        crown_level = j / (branch_count - 1)
        tier = first_branch + (.89 - first_branch) * crown_level + rng.uniform(-.027, .017)
        a = turn + 2.39996 * j
        reach = radius * rng.uniform(.59, 1.04) * (1. - .34 * crown_level)
        root_branch = center(tier)
        elbow = root_branch + vector(a, reach * .48, .33)
        tip = root_branch + vector(a + .17, reach, .69)
        tube(trunks, root_branch, elbow, .033, .021, bark)
        tube(trunks, elbow, tip, .021, .006, bark)
        for index, sign in enumerate((-1, 1, -1, 1, 0)):
            root_twig = elbow + (tip - elbow) * (.08 + .20 * index)
            direction = a + sign * rng.uniform(.30, 1.10)
            end = root_twig + vector(direction, rng.uniform(.28, .66), rng.uniform(.18, .36))
            tube(trunks, root_twig, end, .012, .004, bark)
            spray(leaves, rng, end, direction, .42, tint)


def main():
    rng = Random(21690)
    trunks, leaves = Surface(), Surface()
    for parameters in TREES:
        tree(trunks, leaves, rng, *parameters)
    for x, side in UNDERSTORY:
        root = np.array((x, -.16, side))
        for j in range(7):
            heading = j * 2.39996 + rng.uniform(-.3, .3)
            tip = root + vector(heading, rng.uniform(.18, .7), rng.uniform(.35, 1.34))
            tube(trunks, root, tip, .018, .003, (.125, .099, .059, 1.))
            spray(leaves, rng, tip, heading, .46, (.125, .196, .079))
    trunks.export('CourtyardWoodlandBroadleafBranches')
    leaves.export('CourtyardWoodlandBroadleafCrowns')


if __name__ == '__main__':
    main()
