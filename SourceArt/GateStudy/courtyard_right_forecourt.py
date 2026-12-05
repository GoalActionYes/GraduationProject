"""Build the east-edge trough and its continuous limewashed enclosure."""
from math import sin
from random import Random

from courtyard_left_forecourt import face, rectangular_block
from courtyard_target import Surface


def rim(xradius, yradius, height):
    cut = .075
    return [(xradius-cut,height,yradius),(xradius,height,yradius-cut),
            (xradius,height,-yradius+cut),(xradius-cut,height,-yradius),
            (-xradius+cut,height,-yradius),(-xradius,height,-yradius+cut),
            (-xradius,height,yradius-cut),(-xradius+cut,height,yradius)]


def trough():
    stone, soil = Surface(), Surface()
    # Each ring is half-depth, half-width and elevation. The inner rings make
    # the actual container cavity and the outer rings form its tapered foot.
    sections = [
        (.556,1.087,-.022),(.576,1.104,.019),(.578,1.107,.053),
        (.641,1.179,.102),(.685,1.226,.377),(.717,1.244,.406),
        (.737,1.258,.446),(.720,1.244,.473),(.610,1.117,.473),
        (.588,1.095,.427),(.538,1.036,.293),(.515,1.002,.250),
    ]
    rng = Random(31278)
    offsets = [(rng.uniform(-.009,.009),rng.uniform(-.004,.004),rng.uniform(-.010,.010))
               for _ in range(8)]
    rings = [[tuple(value + variation for value, variation in zip(point, offset))
              for point, offset in zip(rim(*section), offsets)] for section in sections]
    for index, (lower,upper) in enumerate(zip(rings,rings[1:])):
        tone = .78 if index<3 else .87 if index<5 else .91 if index<8 else .80
        for i in range(8):
            j = (i+1)%8
            face(stone,[lower[i],lower[j],upper[j],upper[i]],tone)
    face(stone,rings[0][::-1],.69)
    face(stone,rings[-1],.73)
    for i in range(8):
        x0,x1 = -.56+i*.14,-.56+(i+1)*.14
        for j in range(16):
            y0,y1 = -.13125*8+.13125*j,-.13125*8+.13125*(j+1)
            points = [(x,.332+.012*sin(x*12+y*7)+.007*sin(y*23),y)
                      for x,y in ((x0,y1),(x1,y1),(x1,y0),(x0,y0))]
            face(soil,points,.81)
    stone.export("CourtyardEastTaperedTrough")
    soil.export("CourtyardEastTroughSoil")


def wall(rng):
    plaster, cope = Surface(), Surface()
    height = 2.17
    length = 15.6
    for i in range(104):
        x0,x1 = i*.15,(i+1)*.15
        z0,z1 = -.006+.008*sin(x0*2.1),-.006+.008*sin(x1*2.1)
        face(plaster,[(x1,-.065,z1),(x0,-.065,z0),(x0,height,z0),(x1,height,z1)],.91)
        face(plaster,[(x0,-.065,.225),(x1,-.065,.225),(x1,height,.225),(x0,height,.225)],.88)
    face(plaster,[(0,-.065,0),(0,-.065,.225),(0,height,.225),(0,height,0)],.8)
    face(plaster,[(length,-.065,.225),(length,-.065,0),(length,height,0),(length,height,.225)],.8)
    for i in range(30):
        a,b = i*.52+.003,(i+1)*.52-.003
        rectangular_block(cope,a,b,-.072,.267,2.153,2.263,rng.uniform(.83,.98),rng)
    plaster.export("CourtyardEastLimeWall")
    cope.export("CourtyardEastWallCoping")


if __name__ == "__main__":
    trough()
    wall(Random(78228))
