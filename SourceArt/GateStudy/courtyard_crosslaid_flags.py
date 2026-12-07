"""Lay shallower crosswise stone courses around the existing rain pockets."""

import argparse

from courtyard_apron_runoff import smooth
from courtyard_apron_water import build_water
from courtyard_east_puddle_beds import ART, pocket_fields, shore_weight
from courtyard_east_rain_basins import pool_profile
from courtyard_runnel_damp_mask import build as build_damp_mask
from courtyard_worn_paving import grade_sampler, stones

NAME = "CourtyardCrosslaidFlags"


def build(name, compression, joint_stagger=0.):
    base = grade_sampler()

    def grade(x, y):
        basin, _ = pool_profile(x, y)
        _, pocket = pocket_fields(x, y, 1.)
        return base(x, y) - float(basin + pocket)

    def depth(x):
        strip = smooth((x - 13.5) / .83) * (1 - smooth((x - 19.2) / 3.7))
        return 1 - compression * float(strip)

    stones(grade, name=name, course_depth=depth, joint_stagger=joint_stagger)
    build_water(ART / f"{name}.glb", name + "Water", near_length=5.69, shore_weight=shore_weight)
    build_damp_mask(name + "Water", name + "DampMask")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", action="store_true", help="Also export a shallower course arrangement.")
    parser.add_argument("--staggered", action="store_true", help="Build the alternate dry-lane joints.")
    args = parser.parse_args()
    if args.staggered:
        build("CourtyardStaggeredFlags", .23, 1.)
        if args.trial:
            build("CourtyardStaggeredFlagsQuiet", .23, .67)
    else:
        build(NAME, .23)
        if args.trial:
            build(NAME + "Shallow", .34)
