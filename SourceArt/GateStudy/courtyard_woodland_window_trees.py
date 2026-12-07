"""Build broadleaf trunks along the banks visible through the moon gate."""
import argparse
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from courtyard_sky_pruning import project
from settled_litter import surface_lookup

from courtyard_target import Surface
from courtyard_woodland_crowns import tree

# Distances from world X=30.50 m. Keep all roots outside the walk.
TREES = (
    (.52, -1.34, 4.94, 1.08, .148),
    (1.21, 1.68, 5.23, 1.12, .164),
    (2.72, -1.59, 5.39, 1.18, .107),
    (4.36, 1.36, 4.65, .92, .112),
    (6.10, -1.34, 5.26, 1.13, .122),
    (7.49, 1.74, 5.52, 1.14, .125),
    (9.18, -1.51, 4.64, .98, .105),
)

# The narrower foreground stems overlap at different depths. The last value
# bends the upper trunk and all attached branches together, in metres.
STAGGERED_BANKS = (
    (.41, -1.47, 4.82, .92, .066, -.18),
    (1.67, -1.94, 5.11, 1.14, .086, .25),
    (3.28, -1.39, 4.61, .86, .060, -.13),
    (5.27, -2.18, 5.36, 1.23, .076, .16),
    (7.74, -1.60, 4.79, .96, .067, .19),
    (.92, 1.68, 4.97, 1.08, .075, .17),
    (2.39, 1.96, 5.56, 1.02, .078, -.30),
    (3.60, 1.42, 4.68, .89, .062, .17),
    (6.24, 1.88, 5.28, 1.05, .079, -.21),
    (8.62, 1.48, 4.73, 1.04, .064, -.15),
)


# Near trunks frame the opening; narrower stems overlap behind them.
FRAMED_BANKS = (
    (.54, -1.50, 5.62, .86, .115, -.05),
    (1.96, -2.06, 4.98, .95, .081, .11),
    (3.14, -1.59, 5.25, .82, .095, -.08),
    (5.43, -2.13, 5.05, .97, .064, .14),
    (7.62, -1.58, 4.64, 1.04, .071, .21),
    (.81, 1.63, 5.48, .88, .120, .08),
    (2.61, 2.06, 5.47, 1.07, .082, -.12),
    (3.81, 1.46, 4.88, .83, .103, .09),
    (6.49, 1.89, 5.09, 1.08, .071, -.18),
    (8.85, 1.53, 4.53, 1.11, .070, -.14),
)


def keep_sky_open(leaves, name):
    points = np.asarray(leaves.pos)
    groups = points.reshape(-1, 5, 3)
    columns, rows = project(groups.mean(axis=1), 30.5, 0., 1.)
    center = np.interp(rows, (166, 221, 284, 337, 403), (964, 968, 970, 983, 977))
    width = np.interp(rows, (166, 221, 284, 337, 403), (22, 57, 74, 58, 19))
    side_fade = np.clip((width + 25 - abs(columns - center)) / 30, 0., 1.)
    top_fade = np.clip((rows - 161) / 25, 0., 1.)
    bottom_fade = np.clip((403 - rows) / 42, 0., 1.)
    keep = np.random.default_rng(306195).random(len(groups)) >= side_fade * top_fade * bottom_fade
    active = np.repeat(keep, 5)
    new_index = np.cumsum(active) - 1
    triangles = np.asarray(leaves.tris).reshape(-1, 4, 3)
    colors = np.asarray(leaves.color)[active].copy()
    colors[:, :3] *= (0.62, 0.59, 0.53)
    mesh(name, points[active],
         new_index[triangles[keep].reshape(-1, 3)], np.asarray(leaves.uv)[active], colors)


def build(staggered=False, *, framed=False, raised=False):
    random = Random(306144)
    branches, leaves = Surface(), Surface()
    root_dir = Path(__file__).resolve().parent
    ground = surface_lookup(root_dir / "CourtyardWoodlandBank.glb")
    if raised:
        layout, prefix = FRAMED_BANKS, "CourtyardRaisedBank"
    elif framed:
        layout, prefix = FRAMED_BANKS, "CourtyardFramedBank"
    elif staggered:
        layout, prefix = STAGGERED_BANKS, "CourtyardStaggeredBank"
    else:
        layout, prefix = TREES, "CourtyardWindowBroadleaf"
    for dimensions in layout:
        x, lateral, tree_height = dimensions[:3]
        height = ground(x + 2.60, lateral)
        tree_branches, tree_leaves = Surface(), Surface()
        branch_count = 7 if framed or raised else 10
        first_branch = .35
        if raised:
            first_branch = .47 if lateral < 0 else .55
        tree(tree_branches, tree_leaves, random, *dimensions[:5],
             branch_count=branch_count, first_branch=first_branch)
        offset = max(-.10, min(.27, height + .15)) if height is not None else 0.
        bend = dimensions[5] if staggered or framed or raised else 0.
        for dest, part in ((branches, tree_branches), (leaves, tree_leaves)):
            i = len(dest.pos)
            dest.pos.extend(
                (x0, y0 + offset, z0 + bend * min(1., max(0., (y0 + .23) / tree_height)) ** 1.45)
                for x0, y0, z0 in part.pos
            )
            dest.uv.extend(part.uv)
            dest.color.extend(part.color)
            dest.tris.extend(tuple(v+i for v in face) for face in part.tris)
    branches.export(prefix + "Trunks")
    keep_sky_open(leaves, prefix + "Canopies")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    layout = parser.add_mutually_exclusive_group()
    layout.add_argument("--staggered", action="store_true", help="Build the staggered bank trees.")
    layout.add_argument("--framed", action="store_true", help="Build the framed woodland entrance.")
    layout.add_argument("--raised", action="store_true", help="Build a woodland entrance with higher branches.")
    args = parser.parse_args()
    build(args.staggered, framed=args.framed, raised=args.raised)
