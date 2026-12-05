"""Thin complete leaves that overlap the sky opening at the rain-garden review camera."""
from math import cos, radians, sin, tan
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_bamboo_depth import GROVES

ART = Path(__file__).resolve().parent
# Mesh name, placed X/Z in metres, and lateral scale in L_RainGardenTarget.
CROWNS = (
    ("CourtyardBambooDepthFoliage", 29.2, 0., 1.38),
    ("CourtyardWoodlandBroadleafCrowns", 36., 0., 1.55),
    ("CourtyardGroveSaplingLeaves", 43.9, .03, 1.55),
    ("CourtyardGladeCrowns", 50.3, -.01, 1.11),
)


def project(points, world_x, world_height, lateral_scale):
    x = points[:, 0] + world_x - 12.
    z = points[:, 1] + world_height - 1.77
    pitch = radians(10.4)
    focal = 960. / tan(radians(77.) / 2.)
    depth = x*cos(pitch) - z*sin(pitch)
    return (960. + focal*points[:,2]*lateral_scale/depth,
            540. - focal*(x*sin(pitch)+z*cos(pitch))/depth)


def flank_last_bamboo(vertices, group_size):
    count = sum(grove[2] for grove in GROVES)
    last_count = GROVES[-1][2]
    culms = vertices.reshape(count, group_size, 3)[-last_count:]
    offsets = np.array((-1.72,1.59,-1.38,1.74,-1.82,1.47,-1.59,1.92,1.33))
    culms[:,:,2] += offsets[:,None]


def prune(name, offset, height, scale):
    vertices, faces, uv, colors = read_surface(ART/(name+".glb"))
    if name == "CourtyardBambooDepthFoliage":
        flank_last_bamboo(vertices, 480)
    # The lance generator uses one connected group of five vertices per leaf.
    leaves = vertices.reshape(-1, 5, 3)
    parts = faces.reshape(-1, 4, 3)
    assert len(leaves) == len(parts)
    assert np.array_equal(parts//5, np.broadcast_to(
        np.arange(len(leaves))[:,None,None], parts.shape))
    columns, rows = project(leaves.mean(axis=1), offset, height, scale)
    center = np.interp(rows, (179,213,249,281,324), (973,975,987,977,966))
    width = np.interp(rows, (179,213,249,281,324), (0,41,42,24,0))
    distance = np.abs(columns-center)
    chance = np.clip((width+13-distance)/23, 0., 1.)
    chance *= np.clip((rows-182)/17,0.,1.) * np.clip((327-rows)/19,0.,1.)
    keep = np.random.default_rng(82453+len(leaves)).random(len(leaves)) >= chance
    removed = int(np.count_nonzero(~keep))
    if removed:
        points_in_kept_leaves = np.repeat(keep,5)
        remap = np.cumsum(points_in_kept_leaves)-1
        mesh(name+"SkyGap", vertices[points_in_kept_leaves], remap[parts[keep].reshape(-1,3)],
             uv[points_in_kept_leaves], colors[points_in_kept_leaves])
    print(f"{name}: removed {removed} of {len(leaves)} whole leaves")


if __name__ == "__main__":
    bark = read_surface(ART/"CourtyardBambooDepthCulms.glb")
    flank_last_bamboo(bark[0], 756)
    mesh("CourtyardBambooDepthCulmsSkyGap", *bark)
    for crown in CROWNS:
        prune(*crown)
