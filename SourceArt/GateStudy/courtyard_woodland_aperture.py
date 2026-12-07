"""Open the inner crowns over the playable grove while retaining whole leaves."""
import argparse
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import smooth


ART = Path(__file__).resolve().parent
# Source and output names, world origin and placed lateral scale in UE.
CROWNS = (
    ('CourtyardGroveSaplingLeavesCurved', 'CourtyardOpenSaplingCanopy', (43.9, .03, 1.55)),
    ('CourtyardLayeredGladeCrownsCurved', 'CourtyardOpenGladeCanopy', (50.3, -.01, 1.2876)),
    ('CourtyardLayeredGladeUnderstoryCurved', 'CourtyardOpenGladeUnderstory', (50.3, -.01, 1.2876)),
)


def leaf_sections(faces, point_count):
    # The curved and original leaves have different vertex counts, but each
    # complete leaf occupies an independent and consecutive vertex range.
    face_max = np.maximum.accumulate(faces.max(axis=1))
    starts = np.r_[0, np.flatnonzero(faces[1:].min(axis=1) > face_max[:-1]) + 1]
    ranges = np.r_[faces[starts].min(axis=1), point_count]
    assert ranges[0] == 0 and np.isin(np.diff(ranges), (5, 17)).all()
    return ranges[:-1], np.diff(ranges)


def open_crown(source, name, placement, amount, seed):
    points, faces, uv, color = read_surface(ART / f'{source}.glb')
    starts, counts = leaf_sections(faces, len(points))
    centers = np.add.reduceat(points, starts, axis=0) / counts[:, None]
    origin, elevation, lateral_scale = placement
    x = centers[:, 0] + origin
    y = centers[:, 2] * lateral_scale
    z = centers[:, 1] + elevation

    # Offset the gap as the trail enters the glade so its boundary never reads
    # as a vertical cut when viewed from the gate or from inside the trees.
    axis = .38 * np.sin((x - 44.) * .33) + .25 * np.sin(z * 2.3)
    half_width = 1.50 + .05 * (x - 43.) + .32 * np.sin(x * .55)
    opening = 1. - smooth((abs(y - axis) - half_width) / 1.55)
    reach = smooth((x - 43.) / 2.4) * (1. - smooth((x - 60.) / 4.))
    low = smooth((z - .60) / .75) * (1. - smooth((z - 3.9) / 1.45))
    strength = amount * opening * reach * low
    keep = np.random.default_rng(seed).random(len(starts)) >= strength
    vertices = np.repeat(keep, counts)
    remap = np.cumsum(vertices) - 1
    retained_faces = faces[vertices[faces].all(axis=1)]
    assert np.all(vertices[faces].sum(axis=1) % 3 == 0)
    # A warm gradation in the lower foliage keeps the brightest side sprays
    # from reading as a uniform wall of green.
    shade = np.repeat(opening * reach * low * amount, counts)
    color[:, :3] *= 1. - shade[:, None] * np.array((.10, .24, .10))
    mesh(name, points[vertices], remap[retained_faces], uv[vertices], color[vertices])
    print(f'{name}: removed {np.count_nonzero(~keep)} of {len(keep)} leaves')


def build(suffix, strength):
    for index, (source, name, placement) in enumerate(CROWNS):
        layer_strength = strength if index != 2 else strength * .64
        open_crown(source, name + suffix, placement, layer_strength, 403539 + index)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Export a more open variation too.')
    build('', .76)
    if parser.parse_args().trial:
        build('Wide', 1.)
