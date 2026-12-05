"""Seat the west trough coping on dressed stone, in the original mesh axes."""
from math import cos, sin
from random import Random

from courtyard_left_forecourt import face, rectangular_block
from courtyard_target import Surface


def front_course(stone):
    # Create a continuous front footing, with the narrow bedding joint only
    # just below the coping. X runs along the planter and Z faces the path.
    profile = ((-.048,.006),(-.017,.019),(.072,.023),(.283,.022),
               (.436,.022),(.469,.022),(.478,.019),(.485,.022))
    count = 134
    for j, ((low, edge), (high, lip)) in enumerate(zip(profile,profile[1:])):
        for i in range(count):
            def point(k,h,z):
                x=3.38*k/count
                weather=(.0027*sin(17*x+6*h)+.0013*cos(51*x-18*h))*sin(1.6*x+.9)
                return x,h+.0025*sin(9*x+3*h),z+weather
            shade=.82+.034*sin(i*.19)+.021*cos(i*.58)
            if j==5:
                shade*=.88
            face(stone,[point(i,low,edge),point(i+1,low,edge),
                        point(i+1,high,lip),point(i,high,lip)],shade)


def build():
    rng=Random(33382)
    stone=Surface()
    for x0,x1,z0,z1 in (
        (0.,3.38,-.26,.010),(0.,3.38,-1.42,-1.18),
        (.01,.21,-1.21,-.24),(3.13,3.38,-1.21,-.24),
    ):
        rectangular_block(stone,x0,x1,z0,z1,-.042,.482,.79,rng)
    front_course(stone)
    for x0,x1,z0,z1 in (
        (-.025,1.64,-.32,.026),(1.646,3.41,-.32,.026),
        (-.03,3.42,-1.476,-1.105),(-.03,.32,-1.107,-.31),
        (3.073,3.43,-1.107,-.31),
    ):
        rectangular_block(stone,x0,x1,z0,z1,.483,.602,.91,rng)
    stone.export("CourtyardLaidWestTrough")


if __name__ == "__main__":
    build()
