"""Model the short loam apron that blends the moon-gate sill into the woodland."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from courtyard_target import Surface
from courtyard_woodland_walk import center, grade
from settled_litter import surface_lookup


ROOT = Path(__file__).resolve().parent
BANK_START = 2.10


def ease(start, end, value):
    t = max(0., min(1., (value - start) / (end - start)))
    return t * t * (3. - 2. * t)


def inner_edge(distance):
    return .945 + .044*sin(distance*2.) + .020*cos(distance*5.1)


def shoulder_height(distance, sideways, bank):
    edge = abs(sideways-center(distance)) - inner_edge(distance)
    near = grade(distance) - .030 + .061*ease(0., .60, edge)
    near += (.009*sin(distance*7.1+sideways*5.9) + .011*cos(distance*3.1-sideways*4.8))*ease(0., .47, edge)
    fade = ease(3.95, 7.35, distance)
    native = bank(distance-BANK_START, sideways) if distance>=BANK_START else None
    if native is None:
        native = -.048
    top = max(near, native+.022) if edge>.32 else near
    blended = top*(1.-fade) + (native+.014)*fade
    coverage = ease(.09, .34, edge)*(1.-ease(5.24, 5.61, distance))
    return blended + max(0., .007-blended)*coverage


def build_ground(bank):
    p, f, uv = [], [], []
    across = np.r_[0., .028, .062, .11, .18, .26, np.linspace(.34, 1., 14)]
    for side in (-1, 1):
        offset = len(p)
        along = np.linspace(.16, 7.35, 97)
        for distance in along:
            edge = inner_edge(distance)
            for t in across:
                lateral = center(distance) + side*(edge + (5.44-edge)*t)
                p.append((lateral, shoulder_height(distance,lateral,bank), -distance))
                uv.append(((distance-BANK_START)*.69, lateral*.69))
        stride = len(across)
        for j in range(len(along)-1):
            for i in range(stride-1):
                a = offset+j*stride+i
                b,c,d = a+1,a+stride,a+stride+1
                f.extend(((a,b,c),(b,d,c)) if side>0 else ((a,c,b),(b,c,d)))
    mesh('CourtyardWoodlandLoamApron',p,f,uv)


def build_fragments(bank):
    rng = Random(19057)
    fragments = Surface()
    for sign in (-1, 1):
        for station in (.56, 1.38, 2.65, 3.95, 5.12, 6.50):
            for _ in range(rng.randint(3, 7)):
                d = station+rng.uniform(-.28,.34)
                lateral = center(d)+sign*rng.uniform(1.18,1.68)
                height = shoulder_height(d,lateral,bank)
                radius = rng.uniform(.022,.086)
                angle = rng.uniform(0.,tau)
                ring = [(lateral+radius*rng.uniform(.77,1.14)*cos(angle+tau*i/5.),
                         height-.009, -d+.67*radius*sin(angle+tau*i/5.)) for i in range(5)]
                top = (lateral+rng.uniform(-.23,.23)*radius,
                       height+radius*rng.uniform(.22,.49),-d)
                tone = rng.uniform(.64,1.13)
                tint = (.17*tone,.165*tone,.117*tone,1.)
                for i in range(5):
                    fragments.face([ring[i],top,ring[(i+1)%5]],tint=tint)
    fragments.export('CourtyardWoodlandEdgeFragments')


def main():
    bank = surface_lookup(ROOT/'CourtyardWoodlandBank.glb')
    build_ground(bank)
    build_fragments(bank)


if __name__ == '__main__':
    main()
