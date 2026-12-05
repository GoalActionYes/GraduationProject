"""Carry the slate towards the east wall and leave a narrow bed at the bamboo roots."""
from math import sin

import numpy as np

from build import mesh
from courtyard_apron_runoff import MESH_ORIGIN_X, smooth
from courtyard_worn_paving import HALF_WIDTH, stones


START, END = 14.9, 25.812
WALL_EDGE = 5.24


def paving_edge(x):
    lead = smooth((x-START)/1.10)
    return HALF_WIDTH+.32+lead*(1.03+.09*sin(1.29*x)+.04*sin(4.42*x))


def crown(x, y):
    # Meet the existing stone crown and drain gently towards the wall.
    return .0092-.007*smooth((y-HALF_WIDTH)/1.41)+.001*sin(x*6.2)


def soil_bed():
    points, uv, faces = [], [], []
    slices, columns = 142, 18
    for i, x in enumerate(np.linspace(START,END+.43,slices+1)):
        # Stay just below the slate and rise around the living bamboo roots.
        edge = paving_edge(x)
        for j in range(columns+1):
            t = j/columns
            y = HALF_WIDTH-.018+(WALL_EDGE-HALF_WIDTH+.018)*t
            rise = float(smooth((y-edge+.08)/.15))
            texture = .004*sin(x*14.2+t*57)*sin(x*4.7-t*9)
            bank = .013*float(smooth((y-edge)/max(.07,WALL_EDGE-edge)))
            z = crown(x,y)-.019+rise*(.030+bank+texture)
            points.append((y,z,MESH_ORIGIN_X-x))
            uv.append((y*.92,x*.92))
            if i < slices and j < columns:
                a = i*(columns+1)+j
                b = a+columns+1
                faces.extend(((a,a+1,b),(a+1,b+1,b)))
    mesh("CourtyardEastNarrowBed",points,faces,uv)


if __name__ == "__main__":
    stones(crown,name="CourtyardEastShoulderSlate",start=START,end=END,
           inside=HALF_WIDTH,outside=paving_edge,seed=45732)
    soil_bed()
