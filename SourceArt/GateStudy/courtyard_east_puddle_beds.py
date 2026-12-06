"""Shape separated shallow puddles along the outer edge of the apron slate."""

import argparse

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_water import build_water
from courtyard_east_rain_basins import ART, JOINTS, SLATE
from courtyard_east_water_margins import tapered_shore
from courtyard_runnel_damp_mask import build as build_damp_mask

# World X and Y, longitudinal and lateral radius, lateral skew, depth in metres.
POCKETS = (
    (14.96, 2.47, .58, .28, -.31, .017),
    (15.87, 2.32, .61, .32, -.24, .020),
    (16.86, 2.31, .43, .33, -.21, .018),
    (18.06, 2.33, .82, .39, -.35, .020),
    (20.13, 2.08, .78, .32, -.21, .016),
)
NAME = "CourtyardEastPuddleBeds"


def pocket_fields(x, y, spread):
    shore = np.zeros(np.broadcast_shapes(np.shape(x), np.shape(y)))
    depth = np.zeros_like(shore)
    for index, (cx, cy, length, width, skew, cut) in enumerate(POCKETS):
        along = (x - cx) / length
        cross = (y - cy - skew * (x - cx)) / (width * spread)
        angle = np.arctan2(cross, along)
        edge = 1 + .12 * np.sin(3 * angle + index) + .055 * np.sin(9 * angle + 2 * index)
        distance = np.hypot(along, cross) / edge
        shore = np.maximum(shore, smooth((1 - distance) / .32))
        depth = np.maximum(depth, cut * smooth((1 - distance) / .69))
    clearance = smooth((y - 1.89) / .20)
    return shore * clearance, depth * clearance


def shore_weight(y, z, spread=1.):
    x = MESH_ORIGIN_X - z
    pockets, _ = pocket_fields(x, y, spread)
    distant = smooth((x - 20.55) / .74) * tapered_shore(y, z, .70)
    return np.maximum(pockets, distant)


def build(name, spread):
    for source, suffix in ((SLATE, "Slate"), (JOINTS, "Joints")):
        positions, faces, uv, color = read_surface(ART / f"{source}.glb")
        y, height, length = positions.T
        _, depth = pocket_fields(MESH_ORIGIN_X - length, y, spread)
        assert not np.any(depth[y <= 1.89])
        height -= depth
        mesh(name + suffix, positions, faces, uv, color)

    build_water(ART / f"{name}Slate.glb", name + "Water", near_length=5.69,
                shore_weight=lambda y, z: shore_weight(y, z, spread))
    build_damp_mask(name + "Water", name + "DampMask")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", action="store_true", help="Also export a narrower variation.")
    args = parser.parse_args()
    build(NAME, 1.)
    if args.trial:
        build(NAME + "Narrow", .81)
