"""Lay worn slate over the existing courtyard collision grades.

All distances are in metres. Export in the apron actor's (lateral, up,
reversed longitudinal) axes so both existing water planes stay registered.
"""
from math import cos, sin
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_basins import build_foundation
from courtyard_apron_runoff import MESH_ORIGIN_X, runoff_depth, smooth
from courtyard_apron_water import build_water, stone_grid
from settled_litter import build as settle_leaves


ART = Path(__file__).resolve().parent
START, JOIN, END = 9.48, 14.301, 25.812
HALF_WIDTH = 3.55
FRONT_X = (14.38,14.66,15.10,15.59,16.02,16.51,16.95,17.22)
FRONT_Y = (1.42,1.51,1.66,1.97,2.05,1.82,1.69,1.65)
FRONT_WIDTH = (.12,.28,.43,.52,.39,.33,.24,.11)
FRONT_DEPTH = (0.,.026,.036,.031,.022,.020,.010,0.)


def east_drainage(x, y):
    """Extend only the near part of the existing shallow gutter."""
    center = np.interp(x, FRONT_X, FRONT_Y) + .035*np.sin(10*x)
    span = np.interp(x, FRONT_X, FRONT_WIDTH) * (1. + .12*np.sin(14*x))
    amount = np.interp(x, FRONT_X, FRONT_DEPTH)
    extension = amount*smooth((1. - abs(y-center)/span)/.72)
    extension *= smooth((y-.77)/.21)
    return np.maximum(runoff_depth(x,y),extension)


def grade_sampler():
    positions, triangles, _, _ = read_surface(ART/"CourtyardRunnelJoin.glb")
    near_x = np.linspace(START, JOIN, 165)
    lateral = np.linspace(-HALF_WIDTH, HALF_WIDTH, 157)
    local_z = (11.9-near_x)[::-1]
    heights = stone_grid(positions, triangles, lateral, local_z)[::-1] + .004
    # Stone crowns follow the old joint grade without inheriting the old slab edges.
    roof = np.pad(np.nan_to_num(heights, nan=-.022), 2, mode="edge")
    roof = np.lib.stride_tricks.sliding_window_view(roof,(5,5)).max(axis=(2,3))
    pad = np.pad(roof,3,mode="edge")
    roof = np.lib.stride_tricks.sliding_window_view(pad,(7,7)).mean(axis=(2,3))

    def grade(x, y):
        dry = .0078 + .0014*abs(y)/HALF_WIDTH
        first = np.interp(x, near_x, roof[:,np.argmin(abs(lateral-y))])
        t = min(1., max(0., (x-(JOIN-.29))/.29))
        seamless = first+(dry-first)*t*t*(3.-2.*t)
        return seamless - float(east_drainage(x,y))

    return grade


def outline(x, y):
    # Shared meanders keep the gaps narrow even between independently worn slabs.
    return (x+.014*sin(7.6*y+1.3*x)+.004*sin(24.*y+1.1*x),
            y+.012*sin(11.6*x-2.4*y)+.004*sin(27.6*x+.6*y))


def sample_edge(length):
    divisions = max(3, round(length/.11))
    return np.r_[0., np.linspace(.018,length-.018,divisions), length]/length


def close_joint_weight(x, y):
    """Blend the tighter dry-lane joints out before the right-hand water mesh."""
    return float(smooth((20.1-x)/2.1)*smooth((.76-y)/.66))


def course_scale(distance):
    """Use larger foreground slabs and taper to shorter courses at the gate."""
    return float(smooth((23.25-distance)/7.30))


def staggered_edge(x, edge, left, previous, strength):
    """Move a dry-lane joint away from the joints in the preceding course."""
    weight = strength * smooth((x-12.8)/.86) * (1.-smooth((x-18.5)/3.0))
    weight *= smooth((edge+2.8)/.75) * (1.-smooth((edge-.83)/.65))
    if weight <= 0. or not previous:
        return edge

    def separation(point):
        return min(abs(point-other) for other in previous)

    if separation(edge) >= .27:
        return edge
    candidates = (edge + weight*offset for offset in (0., -.19, .19, -.36, .36, -.43, .43))
    feasible = (point for point in candidates if point-left >= .32)
    return max(feasible, key=lambda point: (min(.29, separation(point)), -abs(point-edge)), default=edge)


def stones(grade, *, name="CourtyardWornPaving", start=START, end=END,
           inside=-HALF_WIDTH, outside=lambda x: HALF_WIDTH, seed=512614, course_depth=None,
           joint_stagger=0.):
    rng = Random(seed)
    vertices, triangles, uv, colors = [], [], [], []
    row = start
    previous_joints = ()
    while row < end-.002:
        scale = course_scale(row)
        depth = rng.uniform(.41+.26*scale,.68+.34*scale)
        if course_depth is not None:
            depth *= course_depth(row)
        depth = min(depth, end-row)
        if end-row-depth < .23:
            depth = end-row
        row_right = outside(row+depth*.5)
        left = inside
        adjusted_left = inside
        row_joints = []
        while left < row_right-.002:
            width = min(rng.uniform(.46+.33*scale,1.14+.44*scale), row_right-left)
            if row_right-left-width < .24:
                width = row_right-left
            right = left+width
            adjusted_right = right
            if joint_stagger and right < row_right-.002:
                adjusted_right = staggered_edge(row+depth*.5, right, adjusted_left, previous_joints, joint_stagger)
                row_joints.append(adjusted_right)
            longitudinal_gap = rng.uniform(.0025,.005)
            lateral_gap = rng.uniform(.003,.006)
            worn = rng.uniform(.006,.020)
            shade = rng.uniform(.77,1.)
            phase = rng.uniform(0,6.28)
            u0,v0 = rng.random(),rng.random()
            rotation = .52*scale*sin(phase)
            c,sr = cos(rotation),sin(rotation)
            row_samples, column_samples = sample_edge(depth), sample_edge(width)
            rows, cols = len(row_samples),len(column_samples)
            origin = len(vertices)
            for s in row_samples:
                for t in column_samples:
                    x = row+longitudinal_gap+(depth-2*longitudinal_gap)*s
                    y = left+lateral_gap+(width-2*lateral_gap)*t
                    close = close_joint_weight(x, y)
                    corner = max(0.,1-min(s,1-s)*depth/.13)*max(0.,1-min(t,1-t)*width/.12)
                    x += (1-2*s)*(corner*worn*.62*(1.-.60*close)-longitudinal_gap*.48*close)
                    y += (1-2*t)*(corner*worn*(1.-.60*close)-lateral_gap*.48*close)
                    if joint_stagger:
                        y += (1-t)*(adjusted_left-left) + t*(adjusted_right-right)
                    x,y = outline(x,y)
                    x = min(end-.001,max(start+.001,x))
                    y = min(row_right,max(inside,y))
                    edge = min(s*depth,(1-s)*depth,t*width,(1-t)*width)
                    rim = max(0.,1-edge/.019)
                    relief = .0017*sin(9*x+3*y+phase) + .0010*sin(16*x-8*y)
                    z = grade(x,y) + relief - rim*rng.uniform(.0025,.005)*(1.-.63*close)
                    vertices.append((y,z,MESH_ORIGIN_X-x))
                    across, along = (y-left)*.93,(x-row)*.93
                    uv.append((u0+across*c-along*sr,v0+across*sr+along*c))
                    wet = min(.98,max(.22,.60+6*float(east_drainage(x,y))+.18*sin(2.2*x-.7*y+phase)))
                    colors.append((shade,wet,min(1.,edge/.025),1.))
            for j in range(rows-1):
                for i in range(cols-1):
                    a = origin+j*cols+i
                    b,c,d = a+1,a+cols,a+cols+1
                    triangles.extend(((a,b,c),(b,d,c)))
            # Continue the chipped edge into the darker stone beneath the crown.
            perimeter = ([origin+i for i in range(cols)]
                         + [origin+j*cols+cols-1 for j in range(1,rows)]
                         + [origin+(rows-1)*cols+i for i in range(cols-2,-1,-1)]
                         + [origin+j*cols for j in range(rows-2,0,-1)])
            bottom = len(vertices)
            for e in perimeter:
                y,z,x = vertices[e]
                vertices.append((y,z-.028,x))
                u,v = uv[e]
                uv.append((u,v+.019))
                shade,wet,_,alpha = colors[e]
                colors.append((shade*.73,wet,0.,alpha))
            for i,a in enumerate(perimeter):
                following = (i+1)%len(perimeter)
                b = perimeter[following]
                triangles.extend(((a,bottom+i,bottom+following),(a,bottom+following,b)))
            left = right
            adjusted_left = adjusted_right
        previous_joints = row_joints
        row += depth
    mesh(name,vertices,triangles,uv,colors)


def joints(grade):
    x,y = np.meshgrid(np.linspace(START,END,170),np.linspace(-HALF_WIDTH,HALF_WIDTH,80))
    vertices = [(b,grade(a,b)-.019+.010*close_joint_weight(a,b),MESH_ORIGIN_X-a)
                for a,b in zip(x.flat,y.flat)]
    ids = np.arange(x.size).reshape(x.shape)
    a,b,c,d = ids[:-1,:-1],ids[:-1,1:],ids[1:,:-1],ids[1:,1:]
    faces = np.concatenate((np.stack((a,c,b),-1).reshape(-1,3),
                            np.stack((b,c,d),-1).reshape(-1,3)))
    uv = np.stack((y*1.18,x*1.18),axis=-1).reshape(-1,2)
    mesh("CourtyardWornPavingJoints",vertices,faces,uv,[(.49,.39,.16,1.)]*len(vertices))


def main():
    grade = grade_sampler()
    stones(grade)
    joints(grade)
    build_water(ART/"CourtyardWornPaving.glb","CourtyardWornPavingWater",
                wet_region=lambda y,z: east_drainage(MESH_ORIGIN_X-z,y) > .004,
                near_length=5.69)
    # Leaves are sparse across the lane and gather near the garden beds.
    clusters = (
        (12.2, -2.42, 5), (13.5, -1.90, 4), (14.1, .33, 2), (14.4, -2.38, 5),
        (15.2, -.48, 2), (15.7, 2.16, 5), (16.5, -2.18, 6), (17.1, 2.80, 4),
        (17.9, .29, 1), (18.4, 2.87, 5), (19.2, -2.33, 6), (20.3, 2.76, 4),
        (21.0, -2.42, 5), (22.3, 2.85, 6), (23.2, -2.38, 5), (24.3, 1.64, 4),
    )
    local_groups = [(y,MESH_ORIGIN_X-x,count) for x,y,count in clusters]
    settle_leaves(ART/"CourtyardWornPaving.glb", ART/"CourtyardWornPavingWater.glb",
                  ART/"CourtyardWornPavingLitter.glb", local_groups)
    # Update the existing hidden support only where the new water starts.
    vertices,triangles,uv,color = read_surface(ART/"CourtyardRunoffCourse.glb")
    y,height,z = vertices.T
    x = MESH_ORIGIN_X-z
    delta = east_drainage(x,y)-runoff_depth(x,y)
    assert np.all(delta[y<=.77] == 0)
    height -= delta
    mesh("CourtyardWornPavingEastSupport",vertices,triangles,uv,color)
    build_foundation(east_drainage,"CourtyardWornPavingEastFoundation",fine_start=14.28)


if __name__ == "__main__":
    main()
