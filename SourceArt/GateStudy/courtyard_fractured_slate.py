"""Sculpt irregular bearing faces for the slate broken at the west trough."""
from math import ceil, cos, hypot, sin
from random import Random

from build import mesh
from courtyard_leaning_slate import OUTLINE, height
from courtyard_left_forecourt import solid
from courtyard_target import Surface

CENTER = (.36,.17)


def relief(x,z):
    ridge = .008*sin(29*x+17*z+.81*sin(13*z))
    ridge += .006*cos(57*x-38*z)+.003*sin(122*x+81*z)
    split = - .018*max(0.,1.-abs(x-.55+.24*z)/.078)
    return height(x,z)+.057*(.54-z)/.88+ridge+split


def slate():
    outline=[]
    for i,(x,z) in enumerate(OUTLINE):
        a,b=OUTLINE[(i+1)%len(OUTLINE)]
        length=hypot(a-x,b-z)
        steps=max(2,ceil(length/.052))
        for n in range(steps):
            t=n/steps
            chip=.018*sin(i*5.1+n*1.9)*sin(t*3.14159)
            outline.append((x+(a-x)*t+(b-z)*chip/length,
                            z+(b-z)*t-(a-x)*chip/length))
    count=len(outline)
    points,indices,uv,colors=[],[],[],[]
    cx,cz=CENTER

    def ring(scale,drop,cut):
        start=len(points)
        for k,(a,b) in enumerate(outline):
            x,z=cx+(a-cx)*scale,cz+(b-cz)*scale
            jitter=sin(k*2.17)*.009+cos(k*.59)*.010
            y=relief(x,z)-drop+jitter*cut
            points.append((x,max(-.026,y),z))
            uv.append((x*1.41+.19,z*1.41+.43))
            tone=.81+.095*sin(x*17+z*7)+.052*cos(x*44-z*19)
            colors.append((tone*(1.-.16*cut),.82-.48*cut,1.,1.))
        return start

    def bridge(inner,outer):
        for k in range(count):
            j=(k+1)%count
            indices.extend(((inner+k,outer+j,outer+k),(inner+k,inner+j,outer+j)))

    crown=[ring(i*.078,0.,0.) for i in range(1,13)]
    pivot=len(points)
    points.append((cx,relief(cx,cz),cz))
    uv.append((cx*1.41+.19,cz*1.41+.43))
    colors.append((.88,.82,1.,1.))
    indices.extend((pivot,crown[0]+(k+1)%count,crown[0]+k) for k in range(count))
    for a,b in zip(crown,crown[1:]):
        bridge(a,b)
    # Separate the fractured sides from the top normals at the chipped lip.
    sides=[ring(scale,drop,cut) for scale,drop,cut in (
        (.936,0.,.22),(1.00,.038,.72),(.977,.073,1.),
        (1.008,.104,.92),(.95,.177,1.),
    )]
    for a,b in zip(sides,sides[1:]):
        bridge(a,b)
    floor=len(points)
    points.append((cx,relief(cx,cz)-.177,cz))
    uv.append((cx*1.41+.19,cz*1.41+.43))
    colors.append((.58,.34,1.,1.))
    indices.extend((floor,sides[-1]+k,sides[-1]+(k+1)%count) for k in range(count))
    mesh("CourtyardFracturedSlate",points,indices,uv,colors)


def support():
    rng=Random(80321)
    shards=Surface()
    for shape,bottom,top,tone,tilt in (
        (((-.14,.48),(.06,.41),(.29,.50),(.27,.70),(.11,.82),(-.088,.74)),
         -.017,.178,.77,(.08,-.14)),
        (((.19,.70),(.33,.64),(.49,.69),(.55,.80),(.39,.865),(.22,.825)),
         -.019,.076,.72,(-.12,.05)),
        (((.79,.523),(.91,.49),(1.00,.536),(1.025,.623),(.90,.677)),
         -.022,.044,.79,(-.13,-.045)),
        (((.54,.894),(.59,.87),(.657,.900),(.622,.962),(.548,.956)),
         -.023,.033,.75,(.035,-.05)),
    ):
        solid(shards,tuple(reversed(shape)),bottom,top,.014,tone,rng,tilt)
    shards.export("CourtyardFracturedSlateSupports")


if __name__=="__main__":
    slate()
    support()
