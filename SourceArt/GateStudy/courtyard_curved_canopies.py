"""Refine broadleaf silhouettes without moving their petioles."""
import argparse
from math import pi, sin
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from court_paving import read_surface

ART = Path(__file__).resolve().parent
LEVELS = (.15, .32, .51, .70, .86)
CANOPIES = (
    ("CourtyardGroveSaplingLeavesSkyGap", "CourtyardGroveSaplingLeavesCurved", 7.1),
    ("CourtyardWoodlandBroadleafCrownsSkyGap", "CourtyardWoodlandCrownsCurved", 16.2),
)


GLADE = (
    ("CourtyardLayeredGladeCrowns", "CourtyardLayeredGladeCrownsCurved", 8.1),
    ("CourtyardLayeredGladeUnderstory", "CourtyardLayeredGladeUnderstoryCurved", 11.8),
)

def refine_leaf(positions, colors, rng):
    base, tip = positions[[0, 2]]
    length = tip-base
    normal = np.cross(positions[1]-base, tip-base)
    if np.linalg.norm(normal) < 1.e-8:
        return None
    normal /= np.linalg.norm(normal)
    left, right = positions[1], positions[-2]
    across = right-left
    width_scale = rng.uniform(.57, .79)
    across -= length * np.dot(across,length)/np.dot(length,length)
    across *= width_scale*.5
    length *= rng.uniform(.79,.97)
    fall = rng.uniform(-.27,.20)*np.linalg.norm(across)
    crease = rng.uniform(.22,.44)*np.linalg.norm(across)

    points = [base]
    uv = [(0.5, 0.)]
    palette = [tuple(colors[0])]
    for t in LEVELS:
        s = sin(pi*t)
        spread = across * s**.78 * (1.13-.40*t)
        center = base + t*length + normal*(fall*t*t + crease*s)
        tilt = normal*(.25-t)*np.linalg.norm(spread)*rng.uniform(-.55,.55)
        for side in (-1,0,1):
            point = center+side*(spread+tilt)-abs(side)*normal*crease*.49*s
            points.append(point)
            uv.append((.5+.5*side,t))
            tone = (.78+.20*s)*(1.01 if side==0 else rng.uniform(.83,.95))
            palette.append((*[v*tone for v in colors[0,:3]],colors[0,3]))
    points.append(base+length+normal*fall)
    uv.append((.5,1.))
    palette.append(tuple(colors[2]*np.array((.72,.74,.70,1.))))

    tris = [(0,1,2),(0,2,3)]
    for row in range(len(LEVELS)-1):
        start = 1+3*row
        for side in range(2):
            a = start+side
            tris.extend(((a,a+3,a+1),(a+1,a+3,a+4)))
    tip = len(points)-1
    tris.extend(((tip-3,tip,tip-2),(tip-2,tip,tip-1)))
    return points,uv,palette,tris


def build(original, revised, cutoff):
    p, f, uv, c = read_surface(ART / f"{original}.glb")
    stride = 5
    rng = Random(19739)
    assert len(p)%stride==0 and np.all(f//stride==(f[:,0]//stride)[:,None])
    groups = f[:, 0] // stride
    assert np.all(np.diff(groups) >= 0)
    first_triangle = np.searchsorted(groups, np.arange(len(p) // stride + 1))
    points, triangles, texture, colors = [], [], [], []
    refined = 0
    for i, group in enumerate(p.reshape(-1,stride,3)):
        first=i*stride
        part = None
        if group[0,0]<cutoff:
            part=refine_leaf(group, c[first:first+stride], rng)
        if part is None:
            part=(group,uv[first:first+stride],c[first:first+stride],f[first_triangle[i]:first_triangle[i+1]]-first)
        else:
            refined+=1
        verts, tex, tint, faces=part
        offset=len(points)
        points.extend(verts)
        texture.extend(tex)
        colors.extend(tint)
        triangles.extend(tuple(v+offset for v in face) for face in faces)
    mesh(revised,points,triangles,texture,colors)
    print(f"{revised}: reshaped {refined} near leaves of {len(p)//stride}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--glade", action="store_true", help="Refine the glade canopy and understory.")
    args = parser.parse_args()
    for settings in GLADE if args.glade else CANOPIES:
        build(*settings)
