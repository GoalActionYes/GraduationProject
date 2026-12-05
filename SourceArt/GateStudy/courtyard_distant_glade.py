"""Build staggered trees and understory beyond the moon-gate path, in metres."""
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


def build():
    rng = Random(503167)
    branches, leaves, shrubs = Surface(), Surface(), Surface()
    for x, side, height, crown, radius in DISTANT_TREES:
        tree(branches, leaves, rng, x, side, height, crown, radius)
    for x, side, height in UNDERSTORY:
        root = array((x, -.10, side))
        for shoot in range(7):
            heading = shoot*2.39996+rng.uniform(-.35,.35)
            tip = root+vector(heading,rng.uniform(.24,.63),height*rng.uniform(.46,1.))
            tube(branches,root,tip,.013,.003,(.112,.099,.058,1.))
            spray(shrubs,rng,tip,heading,.41,(.092,.162,.063))
    branches.export("CourtyardGladeBranches")
    leaves.export("CourtyardGladeCrowns")
    shrubs.export("CourtyardGladeUnderstory")


if __name__ == "__main__":
    build()
