"""Place moisture-loving moss and settled bamboo leaves at the planter foot."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

from courtyard_apron_basins import MESH_ORIGIN_X
from courtyard_target import Surface
from settled_litter import build as settled_leaves, surface_lookup


ART = Path(__file__).resolve().parent
PAVING = ART / 'CourtyardWornPaving.glb'
WATER = ART / 'CourtyardWornPavingWater.glb'
MOSS_ANCHOR_X = 15.50
TROUGH_ROAD_FACE = -2.273


def point(x, y, height):
    return x - MOSS_ANCHOR_X, height, y


def moss_tint(rng):
    shade = rng.uniform(.58, 1.17)
    palette = rng.choice(((.043,.050,.017),(.068,.077,.022),(.079,.083,.028),(.042,.058,.021)))
    return (*[v*shade for v in palette], 1.)


def patch(surface, rim, center, tint):
    """Use shared vertices for a continuous surface with a darker margin."""
    first = len(surface.pos)
    surface.pos.extend((center,*rim))
    surface.uv.extend((x,y+z) for x,y,z in (center,*rim))
    surface.color.extend([tint] + [(*[v*.73 for v in tint[:3]],1.)]*len(rim))
    for i in range(len(rim)):
        surface.tris.append((first,first+1+i,first+1+(i+1)%len(rim)))


def pad(surface, rng, floor, x, y, radius):
    base = floor(x,y)
    if base is None:
        return
    angle = rng.uniform(0.,tau)
    reach = [radius*rng.uniform(.82,1.19) for _ in range(10)]
    around = []
    for i,r in enumerate(reach):
        direction = angle-tau*i/len(reach)
        xx,yy = x+cos(direction)*r,y+sin(direction)*r*.61
        hit=floor(xx,yy)
        around.append(point(xx,yy,(base if hit is None else hit)+.0020))
    top=point(x+radius*.10,y-radius*.07,base+rng.uniform(.005,.012))
    patch(surface,around,top,moss_tint(rng))


def wall_fleece(surface, rng, floor, x, height):
    y=TROUGH_ROAD_FACE+.003
    floor_height=floor(x,y)
    if floor_height is None:
        return
    z=floor_height+height
    extent=rng.uniform(.014,.026)
    outline=[]
    for i in range(9):
        a=tau*i/9.
        outline.append(point(x+extent*rng.uniform(.68,1.15)*cos(a),y,z+extent*.64*sin(a)))
    top=point(x,y+rng.uniform(.001,.004),z)
    patch(surface,outline,top,moss_tint(rng))


def build_moss():
    rng=Random(39105)
    stone=surface_lookup(PAVING)

    def floor(x,y):
        return stone(y,MESH_ORIGIN_X-x)

    surface=Surface()
    # Short runs close to the shaded base, with thicker growth around the end.
    for x,span,n in ((13.48,.18,11),(14.12,.24,14),(14.76,.16,8),(15.26,.23,13),
                     (15.89,.24,16),(16.38,.19,18),(16.56,.15,21)):
        for _ in range(n):
            xx=x+rng.uniform(-span,span)
            yy=TROUGH_ROAD_FACE+rng.uniform(.012,.073)
            pad(surface,rng,floor,xx,yy,rng.uniform(.022,.049))
            if xx<16.60:
                wall_fleece(surface,rng,floor,xx,.009+.051*rng.random()**1.9)
    for x,y in ((16.77,-2.12),(17.03,-1.87),(17.48,-1.62),(17.56,-1.81)):
        for _ in range(6):
            pad(surface,rng,floor,x+rng.uniform(-.06,.08),y+rng.uniform(-.05,.06),rng.uniform(.013,.039))
    surface.export('CourtyardTroughFootMoss')


def build_litter():
    groups=((14.15,-2.09,7),(15.27,-2.10,8),(16.27,-2.05,11),(16.75,-1.57,14),
            (17.37,-1.44,8),(17.81,-1.82,6))
    settled_leaves(PAVING,WATER,ART/'CourtyardTroughLeafLitter.glb',
                   [(y,MESH_ORIGIN_X-x,count) for x,y,count in groups])


if __name__ == '__main__':
    build_moss()
    build_litter()
