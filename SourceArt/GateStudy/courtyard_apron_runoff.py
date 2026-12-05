"""Build the narrow connected runoff along the outer half of the stone apron."""
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_basins import MESH_ORIGIN_X, ROLL_LANE_HALF_WIDTH, build_foundation, depressions
from courtyard_apron_water import build_water


ROOT = Path(__file__).resolve().parent
LONGITUDINAL = (15.10, 15.66, 16.32, 17.2, 18.12, 19.04, 20.03, 20.97, 21.85, 22.66, 23.42, 24.0)
LATERAL = (2.08, 2.22, 1.77, 1.94, 1.94, 1.52, 1.54, 1.68, 1.37, 1.26, 1.51, 1.68)
HALF_WIDTH = (.11, .52, .42, .26, .56, .24, .35, .48, .18, .35, .34, .09)
DEPTH = (.0, .031, .024, .017, .040, .014, .020, .035, .012, .024, .018, .0)


def smooth(value):
    t = np.clip(value, 0., 1.)
    return t*t*(3.-2.*t)


def runoff_depth(x, y):
    centerline = np.interp(x, LONGITUDINAL, LATERAL) + .044*np.sin(9.1*x)
    width = np.interp(x, LONGITUDINAL, HALF_WIDTH) * (1. + .15*np.sin(13.*x))
    extent = np.interp(x, LONGITUDINAL, DEPTH)
    drain = extent * smooth((1. - abs(y-centerline)/width) / .76)
    drain *= smooth((y-ROLL_LANE_HALF_WIDTH)/.21)
    return np.maximum(drain, depressions(x, y))


def main():
    positions, faces, uv, color = read_surface(ROOT / "CourtGateApproach.glb")
    lateral, up, longitudinal = positions.T
    longitudinal *= 1.328
    depth = runoff_depth(MESH_ORIGIN_X-longitudinal, lateral)
    assert np.all(depth[lateral <= ROLL_LANE_HALF_WIDTH] == 0)
    up -= depth
    color[:, 1] = np.minimum(color[:, 1], np.clip(1-depth/.065, 0, 1))
    name = "CourtyardRunoffCourse"
    mesh(name, positions, faces, uv, color)
    build_water(ROOT / (name + ".glb"), "CourtyardRunoffWater",
                wet_region=lambda lateral, length: runoff_depth(MESH_ORIGIN_X-length, lateral) > .004)
    build_foundation(runoff_depth, "CourtyardRunoffFoundation", fine_start=15.)


if __name__ == "__main__":
    main()
