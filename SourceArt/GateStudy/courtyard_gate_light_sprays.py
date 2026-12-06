"""Model two gate bamboo sprays with room for light between the leaf groups."""
from math import atan2
from random import Random

import numpy as np

from courtyard_bamboo_depth import lance, tube
from courtyard_target import Surface


def build():
    rng = Random(107221)
    stems, leaves = Surface(), Surface()
    # Same pivot as CourtyardGateSideCulms. Keep the tips on the west bank
    # when the follow camera passes between the gate and the first trees.
    for coordinates in (
        ((.262,1.38,-1.06),(.62,1.53,-.95),(.91,1.64,-.84),(1.09,1.60,-.74)),
        ((.839,1.70,-1.176),(.91,1.75,-1.06),(1.11,1.87,-.95),(1.37,1.85,-.82)),
    ):
        root, joint, bend, tip = (np.array(point) for point in coordinates)
        color = (.106, .146, .051, 1.)
        tube(stems, root, joint, .013, .008, color)
        tube(stems, joint, bend, .008, .0048, color)
        tube(stems, bend, tip, .0048, .0026, color)
        forks = (joint + (bend - joint) * .34,
                 joint + (bend - joint) * .82,
                 bend + (tip - bend) * .60)
        for index, node in enumerate(forks):
            fork = np.array((rng.uniform(.11, .21), rng.uniform(.014, .051),
                             (-1)**index * rng.uniform(.044, .095)))
            tube(stems, node, node + fork, .0039, .0016, color)
            heading = atan2(fork[2], fork[0])
            for leaf, travel in enumerate((.20, .48, .78)):
                angle = heading + (-1)**leaf * rng.uniform(.46, .85)
                tint = rng.uniform(.78, 1.17)
                lance(leaves, node + fork * travel, angle, rng.uniform(.10, .17),
                      rng.uniform(.020, .031), rng.uniform(-.047, .025),
                      (.128*tint, .204*tint, .067*tint, 1.))

    stems.export("CourtyardGateLightSprayTwigs")
    leaves.export("CourtyardGateLightSprayLeaves")


if __name__ == "__main__":
    build()
