"""Pack distance from a playable courtyard pool boundary into its vertex red channel."""
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface


def build(directory, source='CourtyardStaggeredFlagsWater', name='CourtyardShoreDistanceWater'):
    positions, faces, uv, color = read_surface(directory / (source + '.glb'))
    edges = np.sort(np.concatenate((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]])), axis=1)
    edges, instances = np.unique(edges, axis=0, return_counts=True)
    boundary = np.unique(edges[instances == 1])
    plane = positions[:, [0, 2]]

    # In the flat water plane, boundary vertices are at most one mesh cell apart.
    distance = np.empty(len(plane), dtype=np.float32)
    for start in range(0, len(plane), 256):
        offset = plane[start:start + 256, None, :] - plane[boundary]
        distance[start:start + 256] = np.sqrt(np.min(np.sum(offset**2, axis=-1), axis=1))
    packed = color.copy()
    packed[:, 0] = np.clip(distance / .22, 0., 1.)
    mesh(name, positions, faces, uv, packed, destination=directory / (name + '.glb'))


if __name__ == '__main__':
    build(Path(__file__).resolve().parent)
