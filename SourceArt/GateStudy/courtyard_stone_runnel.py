"""Narrow the visible apron water to an irregular runnel over the existing paving."""
import argparse
from pathlib import Path

import numpy as np

from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_water import build_water
from courtyard_worn_paving import east_drainage

ART = Path(__file__).resolve().parent
# World X, lateral centre and half width in metres, sampled along the wet course.
CHANNEL = np.array([
    (14.41,1.39,.09),(14.82,1.59,.20),(15.30,1.79,.26),
    (15.74,1.99,.21),(16.18,1.86,.27),(16.53,1.72,.22),
    (16.96,1.77,.12),(17.32,1.92,.16),(17.84,1.90,.24),
    (18.28,1.85,.32),(18.72,1.78,.22),(19.12,1.55,.12),
    (19.58,1.26,.105),(20.04,1.48,.16),(20.53,1.62,.12),
    (21.04,1.68,.29),(21.42,1.54,.14),(21.82,1.35,.095),
    (22.26,1.30,.12),(22.69,1.28,.27),(23.13,1.44,.10),
    (23.54,1.63,.21),(24.02,1.67,.07),
])


def shore(y, z, width_scale):
    x = MESH_ORIGIN_X-z
    stations, lateral, widths = CHANNEL.T
    center = np.interp(x, stations, lateral)+.027*np.sin(13.1*x)
    span = np.interp(x, stations, widths)*width_scale
    span *= 1.+.12*np.sin(25.7*x+19.1*y)+.051*np.cos(51*x-32*y)
    # True shallow depth still determines whether water can exist here.
    edge = smooth((span-abs(y-center))/.082)
    breaks = (1.-.83*np.exp(-((x-17.15)/.059)**2))
    breaks *= (1.-.90*np.exp(-((x-19.36)/.068)**2))
    breaks *= (1.-.84*np.exp(-((x-21.72)/.054)**2))
    return edge*breaks


def separated_shore(y, z):
    """Place several standing pools between stone crowns in the east runnel."""
    x = MESH_ORIGIN_X-z
    mask = shore(y, z, 1.12)
    for center, half_gap, skew in (
        (15.76, .13, -.31), (17.20, .15, .36),
        (19.40, .14, -.26), (21.70, .095, .38),
    ):
        along = x-center+skew*(y-1.75)+.019*np.sin(42*y+11*x)
        mask *= smooth((abs(along)-half_gap)/.095)
    return mask


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trial", action="store_true", help="Export a narrower trial alongside the production mesh.")
    parser.add_argument("--pockets", action="store_true", help="Export the separated pool variant.")
    args = parser.parse_args()
    if args.pockets:
        build_water(
            ART/"CourtyardWornPaving.glb", "CourtyardStonePockets",
            near_length=5.69,
            wet_region=lambda y,z: east_drainage(MESH_ORIGIN_X-z,y)>.004,
            shore_weight=separated_shore,
        )
        return
    builds = [("CourtyardStoneRunnel", 1.12)]
    if args.trial:
        builds.append(("CourtyardStoneRunnelNarrow", .84))
    for name, width in builds:
        build_water(
            ART/"CourtyardWornPaving.glb", name, near_length=5.69,
            wet_region=lambda y,z: east_drainage(MESH_ORIGIN_X-z,y)>.004,
            shore_weight=lambda y,z: shore(y,z,width),
        )


if __name__ == "__main__":
    main()
