"""Model the sparse gate-side bamboo that casts light across the near stones."""
from math import cos, sin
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
    for x,z,height,lean_x,lean_z,radius in culms:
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

        # The open side bears a few sparse sprays at the heights struck by the key light.
        for level,t in enumerate((.41,.50,.59,.71,.83)):
            base = position(t)
            length = rng.uniform(.52,.82)
            heading = (.96 if z<0 else -.96) + (-1)**level*rng.uniform(.09,.61)
            branch = np.array((cos(heading)*length,rng.uniform(.075,.235),sin(heading)*length))
            tube(stem,base,base+branch*.48,radius*.35,.009,bark)
            tube(stem,base+branch*.48,base+branch,.009,.0035,bark)
            for twig in range(3):
                first = base+branch*(.30+.23*twig)
                spread = heading + (-1)**twig*rng.uniform(.54,1.01)
                travel = np.array((.22*cos(spread),.04,.22*sin(spread)))
                tube(stem,first,first+travel,.004,.0018,bark)
                for blade in range(4):
                    place = first+travel*(.20+.25*blade)
                    shade = rng.uniform(.76,1.24)
                    tint = (.133*shade,.218*shade,.067*shade,1.)
                    lance(foliage,place,spread+(-1)**blade*rng.uniform(.35,.86),
                          rng.uniform(.159,.283),rng.uniform(.023,.042),rng.uniform(-.06,.018),tint)

    stem.export(stem_name)
    foliage.export(foliage_name)


if __name__ == "__main__":
    build()
