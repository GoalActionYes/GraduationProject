"""Grow irregular, low moss colonies where the west stonework meets the paving."""
import argparse
from pathlib import Path
from math import cos, sin, tau
from random import Random

from courtyard_trough_aging import ART, PAVING
from courtyard_trough_aging import patch, point
from courtyard_apron_basins import MESH_ORIGIN_X
from courtyard_target import Surface
from settled_litter import surface_lookup


def colour(rng):
    tone=rng.uniform(.66,1.28)
    palette=rng.choice(((.050,.082,.027),(.064,.093,.029),
                        (.085,.107,.035),(.043,.075,.032),(.062,.079,.033)))
    return tuple(value*tone for value in palette)+(1.,)


def tuft(surface,rng,ground,x,y,radius,loft):
    base=ground(x,y)
    if base is None:
        return
    rim=[]
    # Unequal edges and low crowns keep the silhouette porous near the stones.
    for i in range(8):
        a=-tau*i/8
        reach=rng.uniform(.64,1.15)*radius
        xx,yy=x+cos(a)*reach,y+sin(a)*reach*.76
        z=ground(xx,yy)
        rim.append(point(xx,yy,(base if z is None else z)+.0012))
    tint=colour(rng)
    patch(surface,rim,point(x,y,base+loft),tint)
    for _ in range(3):
        a=rng.uniform(0,tau)
        dx,dy=cos(a),sin(a)
        rr=rng.uniform(.08,.74)*radius
        sx,sy=x+dx*rr,y+dy*rr
        h=base+max(.001,loft*(1.-rr/radius))
        tip=rng.uniform(.002,.008)
        width=rng.uniform(.0011,.0027)
        surface.face([point(sx+dy*width,sy-dx*width,h),point(sx-dy*width,sy+dx*width,h),
                      point(sx+dx*tip*.4,sy+dy*tip*.4,h+tip)],tint=colour(rng))


def cluster(surface,rng,ground,x,y,length,width,count):
    for _ in range(count):
        xx=x+rng.uniform(-length,length)
        yy=y+rng.uniform(-width,width)*(.68+.32*cos(57*xx))
        tuft(surface,rng,ground,xx,yy,rng.uniform(.008,.025),rng.uniform(.0024,.010))
    for _ in range(count//5):
        xx=x+rng.uniform(-length,length)
        yy=y+rng.uniform(-.85,1.25)*width
        tuft(surface,rng,ground,xx,yy,rng.uniform(.020,.039),rng.uniform(.003,.008))


def build(trough_length=1., trough_shift=(0., 0.), paving_path=PAVING):
    trough_offset_x, trough_offset_y = .95, -.26
    rng=Random(127209)
    paving=surface_lookup(paving_path)
    bed=surface_lookup(ART/"CourtyardLeftWallPlantingBed.glb")

    def ground(x,y):
        floor=paving(y,MESH_ORIGIN_X-x)
        bank=bed(x-13.20,y+2.29)
        if bank is not None:
            bank+=.02
            return bank if floor is None else max(bank,floor)
        return floor

    moss=Surface()
    for x,y,reach,width,amount in (
        (13.48,-2.250,.19,.043,35),(14.06,-2.242,.14,.043,44),
        (14.45,-2.248,.19,.025,31),(14.88,-2.249,.13,.032,29),
        (15.28,-2.241,.30,.045,67),(15.91,-2.235,.23,.045,51),
        (16.30,-2.231,.22,.042,65),(16.60,-2.225,.145,.062,59),
        (16.77,-2.115,.081,.055,28),(17.00,-1.94,.076,.048,22),
        (17.47,-1.82,.052,.041,13),(17.71,-1.91,.045,.032,12),
    ):
        world_x=x+trough_offset_x
        if world_x <= 17.6:
            # Match the scale about the trough's far end, before sampling the ground.
            world_x=17.6+(world_x-17.6)*trough_length
            reach*=trough_length
        cluster(moss,rng,ground,world_x+trough_shift[0],y+trough_offset_y+trough_shift[1],reach,width,amount)
    for x,y,reach,width,amount in (
        (16.91,-3.53,.20,.061,37),(17.37,-3.55,.12,.052,30),(17.68,-3.58,.18,.072,38),
        (18.09,-3.57,.16,.047,25),(18.54,-3.63,.24,.082,45),
        (19.14,-3.61,.17,.073,37),(19.92,-3.66,.23,.065,48),
        (20.48,-3.75,.20,.094,35),(21.02,-3.73,.25,.073,44),
        (21.75,-3.86,.19,.078,37),(22.29,-3.94,.24,.092,43),
        (23.03,-3.89,.23,.080,35),(24.11,-3.93,.26,.071,44),
    ):
        cluster(moss,rng,ground,x,y,reach,width,amount)
    moss.export("CourtyardWestMossColonies")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trough-length',type=float,default=1.)
    parser.add_argument("--trough-shift", nargs=2, type=float, default=(0., 0.))
    parser.add_argument("--paving", type=Path, default=PAVING)
    args=parser.parse_args()
    if not 0.<args.trough_length<=1.:
        parser.error('--trough-length must be between 0 and 1.')
    build(args.trough_length, args.trough_shift, args.paving)
