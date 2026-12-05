"""Sculpt irregular bearing faces for the slate broken at the west trough."""
from math import ceil, cos, hypot, sin
from random import Random

from build import mesh
from courtyard_leaning_slate import OUTLINE, face, height
from courtyard_left_forecourt import solid
from courtyard_target import Surface

CENTER = (.36,.17)


def fracture_offset(x,z):
    return x-.49-.41*z-.012*sin(13*z)


def relief(x,z):
    cut = fracture_offset(x,z)
    raised_face = .043*max(0.,1.-abs(cut+.12)/.42)
    broken_lip = -.027*max(0.,1.-abs(cut-.024)/.040)
    lower_face = -.064*min(1.,max(0.,cut/.34))
    grain = .005*sin(31*x+21*z+sin(14*z))+.003*cos(86*x-51*z)
    return height(x,z)+.047*(.54-z)/.88+raised_face+broken_lip+lower_face+grain


def slate():
    outline=[]
    for i,(x,z) in enumerate(OUTLINE):
        a,b=OUTLINE[(i+1)%len(OUTLINE)]
        length=hypot(a-x,b-z)
        steps=max(2,ceil(length/.052))
        for n in range(steps):
            t=n/steps
            chip=(.017*sin(i*5.1+n*1.9)+.020*cos(i*2.7+n*.73))*sin(t*3.14159)
            if i in (4,6,9):
                chip-=.023*max(0.,1.-abs(t-.46)/.26)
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
            cleft = fracture_offset(x,z)
            exposed = max(0.,1.-abs(cleft+.04)/.23)
            tone=.79+.13*exposed+.040*sin(x*21+z*8)+.034*cos(x*44-z*19)
            colors.append((tone*(1.-.14*cut),.82-.48*cut,1.,1.))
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
        (.936,0.,0.),(1.00,.038,.72),(.977,.073,1.),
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
    # A wedge touches the underside of the slab on its high edge and
    # breaks down toward the paving. Keep the footprint near the old chip.
    rim=(
        (-.15,.092,.50),(.04,.173,.407),(.268,.167,.468),
        (.287,.120,.57),(.211,.100,.682),(.097,.059,.82),(-.098,.076,.78),
    )
    base=[(x,-.017,z) for x,_,z in rim]
    bevel=[(.068+(x-.068)*.82,y,.61+(z-.61)*.88) for x,y,z in rim]
    shoulder=[(x,max(.019,y-.047),z) for x,y,z in rim]
    crown=(.048,.131,.586)
    for i in range(len(rim)):
        j=(i+1)%len(rim)
        face(shards,[base[i],shoulder[i],shoulder[j],base[j]],rng.uniform(.66,.81),True)
        face(shards,[shoulder[i],bevel[i],bevel[j],shoulder[j]],rng.uniform(.77,.94),True)
        face(shards,[bevel[i],crown,bevel[j]],rng.uniform(.83,.98))
    face(shards,base,.60,True)
    for shape,bottom,top,tone,tilt in (
        (((.19,.716),(.342,.64),(.503,.674),(.497,.75),(.557,.795),(.396,.889),(.25,.844)),
         -.019,.082,.77,(-.17,.085)),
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
