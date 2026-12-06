"""Set the east slate into shallow basins and rebuild water against its actual height."""
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_water import build_water
from courtyard_runnel_damp_mask import build as build_damp_mask
from courtyard_stone_runnel import separated_shore


ART = Path(__file__).resolve().parent
POOLS = (
    # World X, world Y, longitudinal and lateral radius, skew, maximum depth.
    (15.53, 2.14, .57, .39, -.23, .014),
    (17.79, 2.30, .77, .49, -.36, .018),
    (19.99, 2.12, .63, .41, -.15, .016),
    (22.12, 2.02, .58, .33, -.29, .014),
)
SLATE = "CourtyardEastRainBasinSlate"
JOINTS = "CourtyardEastRainBasinJoints"
WATER = "CourtyardEastRainBasins"
DAMP = "CourtyardEastRainBasinDampMask"


def pool_profile(x, y):
    footprint = np.zeros(np.broadcast_shapes(np.shape(x), np.shape(y)))
    depth = np.zeros_like(footprint)
    for i, (center_x, center_y, radius_x, radius_y, skew, amplitude) in enumerate(POOLS):
        along = x - center_x
        across = y - center_y - skew * along
        angle = np.arctan2(across / radius_y, along / radius_x)
        outline = 1. + .095 * np.sin(3. * angle + i) + .041 * np.cos(7. * angle - i)
        distance = np.hypot(along / radius_x, across / radius_y) / outline
        shoulder = smooth((1. - distance) / .49)
        depth = np.maximum(depth, amplitude * shoulder)
        footprint = np.maximum(footprint, shoulder)
    outside_roll_line = smooth((y - 1.87) / .26)
    return depth * outside_roll_line, footprint * outside_roll_line


def displace(source, name):
    positions, faces, uv, color = read_surface(ART / f"{source}.glb")
    y, up, local_z = positions.T
    depth, _ = pool_profile(MESH_ORIGIN_X - local_z, y)
    assert not np.any(depth[y <= 1.87])
    up -= depth
    mesh(name, positions, faces, uv, color)


def shore(y, local_z):
    _, profile = pool_profile(MESH_ORIGIN_X - local_z, y)
    return np.maximum(separated_shore(y, local_z), smooth((profile - .14) / .46))


def main():
    displace("CourtyardWornPaving", SLATE)
    displace("CourtyardWornPavingJoints", JOINTS)
    build_water(ART / f"{SLATE}.glb", WATER, near_length=5.69, shore_weight=shore)
    build_damp_mask(WATER, DAMP)


if __name__ == "__main__":
    main()
