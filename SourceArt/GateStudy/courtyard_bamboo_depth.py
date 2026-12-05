"""Model two layers of bamboo around the wet path outside the moon gate."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_target import Surface


# Metres from the shared import pivot. A gap along the road is kept at every depth.
GROVES = (
    (3.0, -2.8, 5), (4.4, 2.6, 6), (5.8, -2.1, 7), (7.1, 2.25, 6),
    (8.6, -2.4, 7), (9.3, 3.5, 5), (10.3, 1.88, 6), (11.7, -1.95, 5),
    (13.5, 2.0, 6), (14.6, -2.24, 6), (16.1, 2.4, 6), (17.5, -2.1, 7),
    (19.0, 2.4, 7), (20.4, -2.9, 5), (22.1, 2.5, 6), (23.0, -2.55, 6),
    (24.9, 1.95, 8), (25.3, -1.8, 8), (27.8, .27, 9),
)
ART = Path(__file__).resolve().parent


def lance(surface, position, heading, length, width, lift, tint):
    x, z = cos(heading), sin(heading)
    forward = np.array((x*length, lift, z*length))
    side = np.array((-z*width, width*.39*sin(heading*1.7), x*width))
    tip = position + forward
    mid = position + forward*.43
    ridge = mid + (0, width*.27, 0)
    first = len(surface.pos)
    surface.pos.extend((position, mid-side, tip, mid+side, ridge))
    surface.uv.extend(((.5,0.),(0.,.43),(.5,1.),(1.,.43),(.5,.43)))
    surface.color.extend([tint]*5)
    for i in range(4):
        surface.tris.append((first+i,first+(i+1)%4,first+4))


def tube(surface, start, end, first_radius, second_radius, tint):
    axis = end-start
    distance = np.linalg.norm(axis)
    axis /= distance
    across = np.cross(axis, (0,0,1))
    across /= np.linalg.norm(across)
    other = np.cross(axis, across)
    first = len(surface.pos)
    for p, radius, height in ((start,first_radius,0.),(end,second_radius,distance)):
        for i in range(7):
            angle = tau*i/6
            surface.pos.append(p+radius*(cos(angle)*across+sin(angle)*other))
            surface.uv.append((i/6,height))
            surface.color.append(tint)
    for i in range(first,first+6):
        surface.tris.extend(((i,i+1,i+8),(i,i+8,i+7)))


def culm(trunks, leaves, rng, x, z, height):
    foot = np.array((x, -.30, z))
    drift = np.array((rng.uniform(-.46, .52), 0, rng.uniform(-.64, .49)))
    radius = rng.uniform(.040, .071)
    tone = rng.uniform(.67, 1.)
    stem_tint = (.109*tone,.151*tone,.054*tone,1.)
    node_tint = (.083*tone,.109*tone,.041*tone,1.)

    def at(t):
        return foot + np.array((0, t*height, 0)) + t*t*drift

    for level in range(9):
        a, b = level/9, (level+1)/9
        r = radius*(1-.72*a)
        tube(trunks,at(a),at(b),r,radius*(1-.72*b),stem_tint)
        tube(trunks,at(a),at(a+.004),r*1.12,r*1.12,node_tint)

    angle = rng.uniform(0, tau)
    for layer in range(6):
        height_t = .47 + layer*.077 + rng.uniform(-.025,.018)
        branch = at(height_t)
        theta = angle + layer*2.39
        length = rng.uniform(.62, 1.36) * (1.-.049*layer)
        spread = np.array((length*cos(theta), rng.uniform(.13,.45), length*sin(theta)))
        middle = branch+spread*.51
        tube(trunks,branch,middle,radius*.27,radius*.18,stem_tint)
        tube(trunks,middle,branch+spread,radius*.18,.004,stem_tint)
        for twig in range(4):
            start = branch + spread*(.24+.17*twig)
            # Several contrasting sprays, separated by gaps to keep a clear tree line.
            bud_direction = theta + (-1)**twig * rng.uniform(.49,1.38)
            reach = rng.uniform(.19,.36)
            shoot = np.array((reach*cos(bud_direction),rng.uniform(-.04,.12),reach*sin(bud_direction)))
            tube(trunks,start,start+shoot,.006,.0025,stem_tint)
            for blade in range(4):
                root = start + shoot * (.23+.23*blade)
                shade = tone*rng.uniform(.68,1.2)
                leaf_tint = (.145*shade,.245*shade,.071*shade,1.)
                heading = bud_direction + (-1)**blade * rng.uniform(.44,1.03)
                lance(leaves, root, heading, rng.uniform(.14,.27), rng.uniform(.026,.054),
                      rng.uniform(-.06,.025), leaf_tint)


def build():
    rng = Random(26400)
    trunks, leaves = Surface(), Surface()
    for center_x, center_z, count in GROVES:
        for _ in range(count):
            x = center_x+rng.uniform(-.62,.66)
            z = center_z+rng.uniform(-.63,.63)
            culm(trunks, leaves, rng, x, z, rng.uniform(4.2,6.55))
    trunks.export("CourtyardBambooDepthCulms")
    leaves.export("CourtyardBambooDepthFoliage")

    remove_central_trees()


def remove_central_trees():
    # The existing meshes share the same tree order. The first tube of each
    # 256-vertex trunk block contains the root ring and gives its lateral position.
    trunks = read_surface(ART/"CourtyardWoodlandTrunks.glb")
    block_size = 256
    groups = trunks[0].reshape((-1,block_size,3))
    roots = groups[:,0:32:4,2].mean(axis=1)
    keep = abs(roots) >= 4.05
    canopy = read_surface(ART/"CourtyardWoodlandCanopy.glb")

    for source, name in ((trunks,"CourtyardFlankTrees"),(canopy,"CourtyardFlankCanopy")):
        points, faces, uv, color = source
        assert len(points)%len(keep) == 0
        stride = len(points)//len(keep)
        face_groups = faces//stride
        assert np.all(face_groups == face_groups[:,0,None])
        mask = np.repeat(keep,stride)
        remap = np.cumsum(mask)-1
        mesh(name,points[mask],remap[faces[keep[face_groups[:,0]]]],uv[mask],color[mask])


if __name__ == "__main__":
    build()
