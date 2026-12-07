"""Build the left courtyard trough, damaged masonry, and collapsed slate."""
import argparse
from math import cos, sin
from random import Random

import numpy as np

from courtyard_target import Surface


def face(surface, points, tone):
    # Project the scan by the main face direction, in metres.
    a, b, c = points[:3]
    u = [b[i]-a[i] for i in range(3)]
    v = [c[i]-a[i] for i in range(3)]
    normal = (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    axis = max(range(3),key=lambda i:abs(normal[i]))
    horizontal,vertical = ((2,1),(0,2),(0,1))[axis]
    uv = [(p[horizontal]*.94,p[vertical]*.94) for p in points]
    surface.face(points,uv,(tone,tone,tone,1.))


def solid(surface, outline, bottom, top, bevel, shade, rng, tilt=(0.,0.)):
    # The outline is clockwise from above in glTF's X-Z plane. A small offset
    # across the ring exposes a rough chipped edge without a separate loose strip.
    cx = sum(x for x,_ in outline)/len(outline)
    cz = sum(z for _,z in outline)/len(outline)

    def point(x,z,h):
        return x,h+tilt[0]*(x-cx)+tilt[1]*(z-cz),z

    foot = [(x,bottom,z) for x,z in outline]
    shoulder = [point(x,z,top-bevel-rng.uniform(.000,.012)) for x,z in outline]
    crown = [point(x+.013*(cx-x),z+.021*(cz-z),top+rng.uniform(-.011,.011)) for x,z in outline]
    middle = point(cx,cz,top+.006)
    for i in range(len(outline)):
        j = (i+1)%len(outline)
        face(surface,[foot[i],foot[j],shoulder[j],shoulder[i]],shade*.88)
        face(surface,[shoulder[i],shoulder[j],crown[j],crown[i]],shade*.94)
        face(surface,[crown[i],crown[j],middle],shade)
    face(surface,foot[::-1],shade*.75)


def rectangular_block(surface, x0, x1, z0, z1, base, top, tone, rng):
    # Dressed stone has a few short flats where the outer corners wore away.
    cut = rng.uniform(.025,.060)
    outline = [(x0+cut,z1),(x1-cut,z1),(x1,z1-cut),(x1,z0+cut),
               (x1-cut,z0),(x0+cut,z0),(x0,z0+cut),(x0,z1-cut)]
    solid(surface,outline,base,top,.021,tone,rng)


def trough(rng):
    rim, soil = Surface(), Surface()
    # The full box is visible in the close-up, with soil below the coping.
    for x0,x1,z0,z1 in (
        (0.,3.38,-.26,.020),(0.,3.38,-1.42,-1.18),
        (.01,.21,-1.21,-.24),(3.13,3.38,-1.21,-.24),
    ):
        rectangular_block(rim,x0,x1,z0,z1,-.042,.482,.78,rng)
    for x0,x1,z0,z1 in (
        (-.025,1.64,-.32,.038),(1.649,3.41,-.32,.038),
        (-.03,3.42,-1.476,-1.105),(-.03,.32,-1.107,-.31),(3.073,3.43,-1.107,-.31),
    ):
        rectangular_block(rim,x0,x1,z0,z1,.482,.602,.91,rng)
    for i in range(12):
        a,b = .20+i*.251,.20+(i+1)*.251
        for j in range(5):
            c,d = -.27-(j+1)*.18,-.27-j*.18
            points = [(x,.415+.024*sin(8*x+5*z)+.012*sin(z*17),z)
                      for x,z in ((a,d),(b,d),(b,c),(a,c))]
            face(soil,points,.78)
    rim.export("CourtyardShortPlantingTrough")
    soil.export("CourtyardShortPlanterSoil")


def fragments(rng):
    stone = Surface()
    # Three load-bearing pieces and a chip, beginning at the trough's end.
    for outline,base,top,tilt,tone in (
        ([(3.19,.34),(3.54,.41),(4.01,.32),(4.34,.15),(4.38,-.03),
          (4.04,-.34),(3.68,-.35),(3.24,-.22),(3.06,-.03)],-.024,.24,(-.15,-.23),.80),
        ([(3.09,.52),(3.34,.55),(3.59,.40),(3.51,.19),(3.25,.11),(3.02,.25)],
         -.028,.145,(.14,-.07),.71),
        ([(3.53,.64),(3.83,.60),(4.01,.46),(3.95,.30),(3.76,.31),(3.53,.44)],
         -.025,.070,(-.06,.072),.88),
        ([(4.15,.29),(4.31,.26),(4.37,.13),(4.23,.09),(4.12,.15)],
         -.023,.060,(-.04,.11),.83),
    ):
        # The rock rests on its foot while the broken face leans toward the coping.
        solid(stone,outline,base,top,.029,tone,rng,tilt)
    stone.export("CourtyardCollapsedSlate")


def wall_bed():
    earth = Surface()
    for i in range(53):
        x0,x1 = 3.4+i*.167,3.4+(i+1)*.167
        for j in range(8):
            u,v = j/8,(j+1)/8
            points = []
            for x,s in ((x0,v),(x1,v),(x1,u),(x0,u)):
                border = -1.12+.078*sin(x*1.7)+.027*sin(x*6.2)
                y = -2.04+(border+2.04)*s
                height = .073*(1-s)**1.5+.015*(1-s)*sin(7*x-10*y)-.023
                points.append((x,height,y))
            face(earth,points,.82)
    earth.export("CourtyardLeftWallPlantingBed")


SCAR_X = (0., 2.7, 4.2, 4.78, 5.16, 5.65, 6.05, 6.43, 6.86, 7.22,
          7.72, 8.18, 8.57, 8.78, 9.34, 10.2, 11.9, 13.5)
SCAR_HEIGHT = (.085, .12, .14, .31, .70, .91, .81, 1.23, 1.09, 1.17,
               1.02, .63, .73, .48, .26, .13, .16, .08)
EXPOSED_SCAR_X = (0., 4.2, 5.9, 6.6, 7.3, 7.65, 8.02, 8.27, 8.64, 8.98,
                  9.25, 9.62, 9.95, 10.28, 10.69, 11.18, 12.15, 13.5)
EXPOSED_SCAR_HEIGHT = (.085, .12, .14, .30, .65, 1.21, 1.68, 1.57, 1.42, 1.23,
                       1.28, .83, .63, .58, .43, .33, .15, .08)


def opening(x, *, exposed=False):
    # The plaster survives in stepped shelves rather than peeling as a dome.
    positions, heights = (EXPOSED_SCAR_X, EXPOSED_SCAR_HEIGHT) if exposed else (SCAR_X, SCAR_HEIGHT)
    reach = np.interp(x, positions, heights)
    ridge = .043*sin(11.7*x+.5*sin(3.5*x))+.024*cos(26.1*x)+.016*sin(43.2*x)
    return max(.06,float(reach)+ridge)


def stone_wall(rng, *, exposed=False):
    plaster, masonry, backing = Surface(),Surface(),Surface()
    def edge(x):
        return opening(x, exposed=exposed)

    for i in range(270):
        a,b = i*.05,(i+1)*.05
        h0,h1 = edge(a),edge(b)
        z0,z1 = .080+.012*sin(17*a),.080+.012*sin(17*b)
        face(plaster,[(a,h0,z0),(b,h1,z1),(b,h1+.12,.048),(a,h0+.12,.048)],1.)
        face(plaster,[(a,h0+.12,.048),(b,h1+.12,.048),(b,3.14,.039),(a,3.14,.039)],1.)
        bevel0,bevel1 = .017+.008*cos(28*a),.017+.008*cos(28*b)
        face(plaster,[(b,h1,z1),(a,h0,z0),(a,h0-bevel0,.031),(b,h1-bevel1,.031)],.79)
        face(backing,[(a,-.05,.026),(b,-.05,.026),(b,h1+.006,.026),(a,h0+.006,.026)],.79)
    for row in range(12 if exposed else 10):
        lower = row*.158-.025
        x = .015 if row%2 else -.26
        while x < 13.48:
            width = rng.uniform(.26,.56)
            left,right = max(0.,x+.008),min(13.50,x+width-.008)
            height = rng.uniform(.133,.164)
            cut = min(rng.uniform(.016,.041),(right-left)*.25)
            lo,hi = lower+rng.uniform(-.013,.008),lower+height
            cx = (left+right)*.5
            if right-left>.06 and lo<edge(cx):
                def clipped(xx,yy,zz):
                    return xx,min(yy,edge(xx)+.013),zz
                upper_left = hi+rng.uniform(-.015,.027)
                upper_right = hi+rng.uniform(-.020,.020)
                outline = [(left+cut,lo),(right-cut,lo),(right,lo+cut),(right,upper_right-cut),
                           (right-cut,upper_right),(left+cut,upper_left),(left,upper_left-cut),(left,lo+cut)]
                rim = [clipped(a,b,.038) for a,b in outline]
                cap = [clipped(cx+(a-cx)*rng.uniform(.81,.93),
                               (lo+hi)*.5+(b-(lo+hi)*.5)*rng.uniform(.79,.92),
                               rng.uniform(.051,.084)) for a,b in outline]
                tone = rng.uniform(.79,1.)
                center = clipped(cx,(hi+lo)*.5,.073)
                for i in range(8):
                    j = (i+1)%8
                    face(masonry,[rim[i],rim[j],cap[j],cap[i]],tone*.87)
                    face(masonry,[cap[i],cap[j],center],tone)
            x += width
    plaster.export("CourtyardExposedWestPlaster" if exposed else "CourtyardWeatheredWestPlaster")
    masonry.export("CourtyardExposedWestFieldstones" if exposed else "CourtyardWestWallFieldstones")
    backing.export("CourtyardExposedWestMortar" if exposed else "CourtyardWestWallMortar")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exposed-wall", action="store_true", help="Build the wider exposed masonry profile only.")
    random = Random(236158)
    if parser.parse_args().exposed_wall:
        stone_wall(random, exposed=True)
    else:
        trough(random)
        fragments(random)
        wall_bed()
        stone_wall(random)
