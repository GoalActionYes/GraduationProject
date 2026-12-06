"""Rebuild the east puddles with shallower margins over the existing slate."""
import argparse

import numpy as np

from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_water import build_water
from courtyard_east_rain_basins import ART, SLATE, shore
from courtyard_runnel_damp_mask import build as build_damp_mask


def tapered_shore(y, z, strength):
    x = MESH_ORIGIN_X - z
    bank = shore(y, z)
    # Thin the extreme foreground and vary the margin on the scale of a flagstone.
    bank *= smooth((x - 14.67) / .43)
    edge = smooth((bank - .06 * strength) / .94)
    # Leave wet transitions near two transverse stone crowns.
    for center, skew, width in ((16.23, -.23, .16), (17.61, .18, .19)):
        distance = x - center + skew * (y - 2.0) + .033 * np.sin(y * 27. + x * 11.)
        exposed = 1. - smooth(abs(distance) / width)
        edge *= 1. - strength * exposed
    return edge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trials', action='store_true', help='Build two shoreline trial meshes.')
    args = parser.parse_args()
    if args.trials:
        variants = (('CourtyardEastWaterMarginsSoft', .70),
                    ('CourtyardEastWaterMarginsSplit', 1.))
    else:
        variants = (('CourtyardEastWaterMargins', .70),)
    for name, strength in variants:
        build_water(ART / f'{SLATE}.glb', name, near_length=5.69,
                    shore_weight=lambda y, z: tapered_shore(y, z, strength))
        if not args.trials:
            build_damp_mask(name, name + 'DampMask')


if __name__ == '__main__':
    main()
