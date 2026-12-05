"""Make irregular saplings for the mid and far banks of the moon-gate trail.

Distances are metres relative to world X=46 m. Centre of the stone trail
is reserved for the player. These two separable meshes share one origin.
"""
from random import Random

from courtyard_target import Surface
from courtyard_woodland_crowns import tree

# Distance, lateral offset, height, canopy radius and trunk radius.
SAPLINGS = (
    (1.05, -1.55, 4.05, 1.13, .061),
    (2.46, 1.45, 4.29, 1.22, .074),
    (3.79, -1.35, 3.57, .96, .048),
    (5.55, 2.08, 5.09, 1.37, .085),
    (6.81, -2.29, 4.62, 1.32, .080),
    (8.48, 1.34, 3.72, 1.04, .052),
    (9.76, -1.22, 4.45, 1.18, .065),
)

def build():
    rng = Random(48729)
    branches, leaves = Surface(), Surface()
    for sapling in SAPLINGS:
        tree(branches, leaves, rng, *sapling)
    branches.export('CourtyardGroveSaplingBranches')
    leaves.export('CourtyardGroveSaplingLeaves')


if __name__ == '__main__':
    build()
