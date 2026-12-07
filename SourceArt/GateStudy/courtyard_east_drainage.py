"""Extend the chain of shallow basins along the east courtyard drainage."""
import argparse
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_apron_shore_distance import build as pack_shore
from courtyard_apron_water import build_water
from courtyard_east_puddle_beds import shore_weight
from courtyard_runnel_damp_mask import build as build_damp_mask


ART = Path(__file__).resolve().parent
BASE = 'CourtyardChippedApron'
OUTPUT = 'CourtyardEastDrainage'
# Courtyard station and channel dimensions in world metres.
STATIONS = (14.72, 15.17, 15.68, 16.31, 17.00, 17.60, 18.45, 19.19, 20.15, 21.50, 22.02)
CENTERS = (2.63, 2.57, 2.44, 2.30, 2.20, 2.30, 2.67, 2.73, 2.56, 2.35, 2.29)
RADII = (.06, .33, .39, .35, .38, .28, .45, .42, .30, .31, .05)
DEPTH = (0., .011, .017, .015, .019, .016, .022, .018, .012, .013, 0.)


def drainage(x, y, extent):
    center = np.interp(x, STATIONS, CENTERS) + .028 * np.sin(x * 18.)
    radius = np.interp(x, STATIONS, RADII) * extent
    distance = abs(y - center) / radius
    envelope = smooth((1. - distance) / .67)
    length = smooth((x - STATIONS[0]) / .18) * (1. - smooth((x - 21.74) / .28))
    outer = smooth((3.08 - y) / .20) * smooth((y - 1.76) / .25)
    # Keep irregular dry shoulders across the run where stone crowns rise.
    sills = np.ones_like(x)
    for center_x, width, height, slant in ((15.43, .12, .56, .35),
                                           (16.43, .18, .69, -.27),
                                           (17.57, .21, .71, .39),
                                           (19.73, .31, .78, -.20)):
        axis = center_x + slant * (y - 2.3)
        sills *= 1. - height * np.exp(-((x - axis) / width) ** 2)
    return envelope * length * outer, np.interp(x, STATIONS, DEPTH) * envelope * length * outer * sills


def build(name, extent):
    points, faces, uv, color = read_surface(ART / f'{BASE}.glb')
    lateral, height, length = points.T
    _, cut = drainage(MESH_ORIGIN_X - length, lateral, extent)
    assert not np.any(cut[lateral <= 1.76]) and cut.max() <= .022
    height -= cut
    mesh(name, points, faces, uv, color)

    def shore(y, z):
        x = MESH_ORIGIN_X - z
        apron, _ = drainage(x, y, extent)
        return np.maximum(shore_weight(y, z, 1.12), apron)

    water = name + 'Water'
    build_water(ART / f'{name}.glb', water, near_length=5.69, shore_weight=shore, lateral_limit=3.09)
    pack_shore(ART, water, name + 'Shore')
    build_damp_mask(water, name + 'DampMask')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Also build a wider drainage band.')
    build(OUTPUT, 1.0)
    if parser.parse_args().trial:
        build(OUTPUT + 'Wide', 1.30)
