"""Blend the runnel's apron seam into the long slate course.

Dimensions are in metres. Meshes export in the original runnel actor space.
"""
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_water import stone_grid
from sphere_support import rasterize, read_triangles, sphere_envelope


ROOT = Path(__file__).resolve().parent
RUNNEL_WORLD_X = 11.9
RUNNEL_WORLD_Z = .004
APRON_WORLD_X = 20.055
JOIN_LIMIT = 14.301
FEATHER_START = 13.25


def smoothstep(start, end, values):
    x = np.clip((values-start)/(end-start), 0., 1.)
    return x*x*(3.-2.*x)


def apron_profile():
    points, triangles, _, _ = read_surface(ROOT/"CourtyardBasinCourse.glb")
    lateral = np.linspace(-3.55, 3.55, 179)
    x_world = np.linspace(JOIN_LIMIT+.023, JOIN_LIMIT+.15, 10)
    z_axis = APRON_WORLD_X - x_world[::-1]
    height = stone_grid(points, triangles, lateral, z_axis)
    height = np.where(np.isfinite(height), height, -1.)
    # The near-edge top of each flagstone is the reference, rather than a mortar trough.
    deck = np.max(height, axis=0)
    deck = np.where(deck > -.02, deck, .007)
    return lateral, np.clip(deck, .003, .025)


def trim(positions, triangles, uv, color):
    boundary = RUNNEL_WORLD_X - JOIN_LIMIT
    out, coords, tint, faces = [], [], [], []
    vertices = np.column_stack((positions, uv, color))
    kept, edges = {}, {}

    def emit(row):
        index = len(out)
        out.append(row[:3])
        coords.append(row[3:5])
        tint.append(row[5:])
        return index

    for tri in triangles:
        clip = []
        for i, a_id in enumerate(tri):
            b_id = tri[(i+1)%3]
            a, b = vertices[[a_id,b_id]]
            inside_a = a[2] >= boundary
            inside_b = b[2] >= boundary
            if inside_a:
                if a_id not in kept:
                    kept[a_id] = emit(a)
                clip.append(kept[a_id])
            if inside_a != inside_b:
                key = tuple(sorted((a_id,b_id)))
                if key not in edges:
                    f = (boundary-a[2])/(b[2]-a[2])
                    edges[key] = emit(a+(b-a)*f)
                clip.append(edges[key])
        if len(clip) < 3:
            continue
        faces.extend((clip[0],clip[i],clip[i+1]) for i in range(1,len(clip)-1))
    return out, faces, coords, tint


def support(source):
    lateral = np.linspace(-3.55, 3.55, 357)
    runway = np.linspace(RUNNEL_WORLD_X-JOIN_LIMIT, 2.42, 245)
    surface = rasterize(read_triangles(source), lateral, runway)
    h = sphere_envelope(surface, lateral[1]-lateral[0], runway[1]-runway[0], .25)
    cross = smoothstep(.27,.49,np.abs(lateral))
    middle = np.median(h[:,np.abs(lateral)<.15], axis=1)
    h = h*cross + middle[:,None]*(1.-cross)
    # Keep the physical seam consistent with the neighbouring surface. Smooth
    # only the hidden support, while the visible apron retains its own edges.
    h = h[::2,::2]
    p, q = np.meshgrid(lateral[::2],runway[::2])
    vertices = np.stack((p,h,q), axis=-1).reshape(-1,3)
    ids = np.arange(len(vertices)).reshape(h.shape)
    a,b,c,d = ids[:-1,:-1],ids[:-1,1:],ids[1:,:-1],ids[1:,1:]
    triangles = np.concatenate((np.stack((a,c,b),-1).reshape(-1,3),
                                np.stack((b,c,d),-1).reshape(-1,3)))
    mesh("CourtyardRunnelJoinSupport",vertices,triangles)


def main():
    p, triangles, uv, rgba = read_surface(ROOT/"CourtRunnelSlate.glb")
    lateral, height, runnel_z = p.T
    x = RUNNEL_WORLD_X - runnel_z
    profile_lateral, profile_height = apron_profile()
    target = np.interp(lateral, profile_lateral, profile_height) - RUNNEL_WORLD_Z
    factor = smoothstep(FEATHER_START, JOIN_LIMIT, x)
    relief = np.clip((height-.026)*.16, -.008, .006)
    height[:] = height*(1.-factor)+(target+relief)*factor
    name = "CourtyardRunnelJoin"
    mesh(name, *trim(p, triangles, uv, rgba))
    support(ROOT/(name+".glb"))

    fill, faces, uv, rgba = read_surface(ROOT/"RainJointSilt.glb")
    fill_lateral, fill_height, fill_longitudinal = fill.T
    fill_cap = np.interp(fill_lateral, profile_lateral, profile_height) - RUNNEL_WORLD_Z - .018
    feather = smoothstep(FEATHER_START, JOIN_LIMIT-.06, RUNNEL_WORLD_X-fill_longitudinal)
    fill_height -= feather*np.maximum(0., fill_height-fill_cap)
    mesh("CourtyardRunnelJoinSilt", *trim(fill, faces, uv, rgba))


if __name__=="__main__":
    main()
