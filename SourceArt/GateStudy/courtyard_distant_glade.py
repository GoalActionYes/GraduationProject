"""Build staggered trees and understory beyond the moon-gate path, in metres."""
import argparse
from random import Random

from numpy import array

from courtyard_bamboo_depth import tube
from courtyard_target import Surface
from courtyard_woodland_crowns import spray, tree, vector

DISTANT_TREES = (
    (.65, -1.63, 5.46, 1.34, .103),
    (1.30, 2.41, 5.95, 1.52, .104),
    (2.88, -2.68, 4.77, 1.20, .073),
    (4.25, 1.54, 4.95, 1.31, .079),
    (5.79, -.91, 4.67, 1.46, .076),
    (7.04, 2.82, 5.30, 1.47, .082),
    (7.81, -2.15, 5.83, 1.33, .085),
    (9.60, .49, 4.72, 1.42, .070),
    (10.37, -1.43, 5.64, 1.58, .079),
)

UNDERSTORY = (
    (2.45, -2.12, .72), (3.22, 2.25, .95),
    (4.81, -1.49, 1.19), (5.45, 1.17, .74),
    (6.62, -.81, 1.09), (7.33, 1.00, 1.31),
    (8.35, -1.61, .94), (9.21, .40, 1.18),
    (9.57, 1.89, .87), (10.04, -2.31, 1.26),
)

# Keep the tallest crowns apart and place lower foliage behind the clearing.
# Length, lateral offset, height, crown radius, trunk radius, main branches.
LAYERED_TREES = (
    (.66, -1.74, 4.73, 1.27, .096, 7),
    (1.40, 2.44, 5.31, 1.44, .095, 7),
    (2.82, -2.70, 4.24, 1.19, .072, 6),
    (4.16, 1.76, 4.22, 1.23, .074, 6),
    (5.91, -1.67, 3.68, 1.40, .067, 6),
    (7.17, 2.33, 5.08, 1.42, .079, 7),
    (7.86, -2.39, 5.01, 1.38, .079, 7),
    (9.64, .84, 3.44, 1.34, .062, 6),
    (10.67, -1.17, 4.26, 1.55, .074, 7),
)


def build(layered=False):
    rng = Random(503167)
    branches, leaves, shrubs = Surface(), Surface(), Surface()
    if layered:
        for *dimensions, branch_count in LAYERED_TREES:
            tree(branches, leaves, rng, *dimensions, branch_count=branch_count)
    else:
        for dimensions in DISTANT_TREES:
            tree(branches, leaves, rng, *dimensions)
    for x, side, height in UNDERSTORY:
        root = array((x, -.10, side))
        for shoot in range(7):
            heading = shoot*2.39996+rng.uniform(-.35,.35)
            tip = root+vector(heading,rng.uniform(.24,.63),height*rng.uniform(.46,1.))
            tube(branches,root,tip,.013,.003,(.112,.099,.058,1.))
            spray(shrubs,rng,tip,heading,.41,(.092,.162,.063))
    prefix = "CourtyardLayeredGlade" if layered else "CourtyardGlade"
    branches.export(prefix + "Branches")
    leaves.export(prefix + "Crowns")
    shrubs.export(prefix + "Understory")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--layered", action="store_true", help="Build the varied far crowns.")
    build(parser.parse_args().layered)
