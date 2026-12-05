"""Model the weathered dressed base of the east enclosure and its post shoes.

The meshes share the existing curb pivot at (-270, 545, 0) cm in UE.
Dimensions are in metres. The original run of collision boxes is retained.
"""
from math import cos, sin, tau
from random import Random

from courtyard_left_forecourt import face, rectangular_block
from courtyard_target import Surface
from courtyard_trough_aging import moss_tint, patch

RUN = 34.0
POSTS = (1.00, 8.20, 15.40, 22.60, 29.80)


def footing(rng):
    stone = Surface()
    at = 0.
    for post in (*POSTS, RUN + .335):
        end = post - .335
        while at < end:
            next_edge = min(end, at+rng.uniform(.63,1.22))
            if 0. < end-next_edge < .32:
                next_edge = end
            height = rng.uniform(.479,.501)
            inner = rng.uniform(-.239,-.226)
            left,right = at+.006,next_edge-.006
            if right > left:
                rectangular_block(stone,left,right,inner,.270,-.138,height,
                                  rng.uniform(.69,.91),rng)
            at = next_edge
        at = post + .335
    stone.export('CourtyardEastStoneFooting')


def column_feet(rng):
    shoes = Surface()
    # A broad lower plinth meets the adjacent run. A single dressed cap
    # is just wider than the wood, leaving a small visible bearing surface.
    for post in POSTS:
        rectangular_block(shoes,post-.359,post+.359,-.370,.365,-.081,.265,.83,rng)
        rectangular_block(shoes,post-.249,post+.249,-.258,.256,.264,.419,.91,rng)
    shoes.export('CourtyardEastPostShoes')


def damp_moss(rng):
    moss = Surface()
    for area,spread,count in ((16.2,.42,12),(18.4,.44,16),(20.8,.48,15),
                              (22.0,.28,19),(23.25,.31,18),(25.8,.51,16),
                              (28.65,.57,14)):
        for _ in range(count):
            x=area+rng.uniform(-spread,spread)
            if any(abs(x-post)<.39 for post in POSTS):
                continue
            h=rng.uniform(.035,.20)
            radius=rng.uniform(.025,.066)
            outline=[]
            for i in range(10):
                a=-tau*i/10
                outline.append((x+cos(a)*radius*rng.uniform(.76,1.13),
                                h+sin(a)*radius*.57,-.240))
            patch(moss,outline,(x,h,-.244),moss_tint(rng))
    moss.export('CourtyardEastFootingMoss')


if __name__ == '__main__':
    footing(Random(54580))
    column_feet(Random(27105))
    damp_moss(Random(56124))
