"""Raise two shoulders in the nearest stone course and re-cut its settled rain."""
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
BASE = 'CourtyardStaggeredFlags'
NAME = 'CourtyardCrownedRainPockets'


def surface_raise(x, y, height):
    lateral = smooth((y - 1.94) / .14) * (1. - smooth((y - 2.68) / .23))
    drift = .024 * np.sin(y * 31. + x * 8.) + .012 * np.sin(y * 58. - x * 13.)
    across_join = x - 15.46 - .23 * (y - 2.37) + drift
    pot_edge = x - 14.76 + .33 * (y - 2.50) + drift
    crown = 1. - smooth(np.abs(across_join) / .29)
    end = 1. - smooth(np.abs(pot_edge) / .33)
    return lateral * height * np.maximum(crown, .57 * end)


def build(name=NAME, height=.023):
    pos, faces, uv, color = read_surface(ART / (BASE + '.glb'))
    y, elevation, z = pos.T
    elevation += surface_raise(MESH_ORIGIN_X - z, y, height)
    path = ART / (name + '.glb')
    mesh(name, pos, faces, uv, color, destination=path)

    water = name + 'Water'
    build_water(path, water, near_length=5.69, shore_weight=shore_weight)
    pack_shore(ART, water, name + 'Shore')
    build_damp_mask(water, name + 'DampMask')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Export a lower stone shoulder too.')
    build()
    if parser.parse_args().trial:
        build(NAME + 'Low', .014)
