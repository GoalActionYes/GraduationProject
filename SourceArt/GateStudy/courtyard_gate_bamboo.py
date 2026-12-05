"""Model the sparse gate-side bamboo that casts light across the near stones."""
from math import cos, sin, tau
from random import Random

import numpy as np

from courtyard_bamboo_depth import lance, tube
from courtyard_target import Surface


# Local pivot is 27.0 m along the courtyard. Roots sit beyond the stone path.
CULMS = (
    (.20,-1.45,2.83,-.06,.66,.043),
    (.31,-1.36,2.97,-.12,.75,.037),
    (.81,-1.36,3.36,.09,.57,.031),
    (.47,-1.62,3.14,.06,.52,.028),
    (1.04,-1.79,3.55,-.14,.46,.031),
    (1.32,-1.43,3.74,.33,.65,.045),
    (1.48,1.52,3.63,.14,-.38,.037),
    (1.06,1.43,3.11,-.14,-.33,.029),
)


def build(culms=CULMS, stem_name="CourtyardGateSideCulms", foliage_name="CourtyardGateSideSprays"):
    rng = Random(270498)
    stem, foliage = Surface(), Surface()
    for stem_index, (x,z,height,lean_x,lean_z,radius) in enumerate(culms):
        root = np.array((x,-.21,z))
        drift = np.array((lean_x,0,lean_z))
        green = rng.uniform(.77,1.05)
        bark = (.112*green,.164*green,.057*green,1.)

        def position(t):
            # The two stems nearest the gate grow into the opening higher up,
            # with their roots still outside the edge of the stone path.
            bend = t*(.46+.54*t) if x<.35 else t*t
            return root + np.array((0,height*t,0)) + drift*bend

        for i in range(8):
            a,b = i/8,(i+1)/8
            r = radius*(1.-.68*a)
            tube(stem,position(a),position(b),r,radius*(1.-.68*b),bark)
            tube(stem,position(a),position(a+.004),r*1.11,r*1.11,(.08,.115,.042,1.))

        # Vary both height and azimuth so neighboring culms do not form
        # parallel shelves of leaves across the gate opening.
        phase = rng.uniform(0., tau)
        for level, height_fraction in enumerate((.43,.56,.69,.80,.90)):
            if level == (stem_index + 1) % 5:
                continue
            t = height_fraction + rng.uniform(-.040, .037)
            base = position(t)
            heading = phase + 2.39 * level + rng.uniform(-.28, .28)
            points_inward = sin(heading)*z < 0.
            length = rng.uniform(.26,.47) if points_inward else rng.uniform(.43,.74)
            branch = np.array((cos(heading)*length,rng.uniform(.085,.31),sin(heading)*length))
            tube(stem,base,base+branch*.48,radius*.35,.009,bark)
            tube(stem,base+branch*.48,base+branch,.009,.0035,bark)
            for twig, twig_fraction in enumerate((.36,.67,.89)):
                first = base + branch*twig_fraction
                spread = heading + (-1)**twig*rng.uniform(.54,1.01)
                shoot = rng.uniform(.13,.25)
                travel = np.array((shoot*cos(spread),rng.uniform(-.016,.096),shoot*sin(spread)))
                tube(stem,first,first+travel,.004,.0018,bark)
                for blade, leaf_fraction in enumerate((.23,.50,.78)):
                    place = first + travel*leaf_fraction
                    shade = rng.uniform(.76,1.24)
                    tint = (.107*shade,.163*shade,.059*shade,1.)
                    lance(foliage,place,spread+(-1)**blade*rng.uniform(.35,.86),
                          rng.uniform(.124,.232),rng.uniform(.015,.033),rng.uniform(-.095,.064),tint)

    stem.export(stem_name)
    foliage.export(foliage_name)


if __name__ == "__main__":
    build()
