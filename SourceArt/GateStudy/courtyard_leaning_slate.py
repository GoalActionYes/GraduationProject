"""Model a broken slate with its upper edge against the short courtyard trough.

The Unreal anchor is (1660, -240, 0) cm. Local X runs along the trough and
local Z points into the courtyard. The slate's low lip reaches the paving.
"""
from math import cos, sin
from random import Random

from courtyard_target import Surface


OUTLINE = (
    (-.035, -.28), (.235, -.346), (.52, -.28), (.729, -.126),
    (.917, .083), (.968, .31), (.81, .57), (.617, .675),
    (.33, .741), (.143, .657), (.08, .492), (.023, .355), (.05, .138),
)


def face(surface, points, shade, cross_section=False):
    a,b,c=points[:3]
    u=[b[i]-a[i] for i in range(3)]
    v=[c[i]-a[i] for i in range(3)]
    normal=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    axis=max(range(3),key=lambda i:abs(normal[i]))
    s,t=((2,1),(0,2),(0,1))[axis]
    uv=[(p[s]*1.38+.19,p[t]*1.38+.43) for p in points]
    surface.face(points,uv,(shade,.32 if cross_section else .82,1.,1.))


def height(x,z):
    return .365-.317*z-.074*x+.010*sin(12*x+6*z)+.008*cos(19*z-4*x)


def slab(rng):
    mesh=Surface()
    top=[]
    strata=[[],[],[]]
    for x,z in OUTLINE:
        h=height(x,z)
        tx=.35+(x-.35)*.962
        tz=.18+(z-.18)*.959
        top.append((tx,h,tz))
        for layer,(offset,profile) in enumerate(((.028,1.02),(.068,1.012),(.149,.967))):
            xx=.35+(x-.35)*profile+rng.uniform(-.017,.016)
            zz=.18+(z-.18)*profile+rng.uniform(-.014,.015)
            strata[layer].append((xx,max(-.018,h-offset+rng.uniform(-.014,.014)),zz))

    # Two uneven fracture planes break up the crown highlights.
    core=[(.34+(x-.34)*.55,height(x,z)+.008*sin(13*z+8*x),.17+(z-.17)*.54) for x,_,z in top]
    apex=(.356,height(.356,.192)+.015,.192)
    for i in range(len(top)):
        j=(i+1)%len(top)
        # Outline is clockwise from the lit face in glTF's X-Z plane.
        for points in ((top[i],core[i],top[j]),(top[j],core[i],core[j]),(core[i],apex,core[j])):
            face(mesh,points,rng.uniform(.76,.96))
        rings=[top,*strata]
        for k,(upper,lower) in enumerate(zip(rings,rings[1:])):
            tone=rng.uniform(.69,.84)-.058*k
            face(mesh,[upper[i],upper[j],lower[j]],tone,True)
            face(mesh,[upper[i],lower[j],lower[i]],tone*.96,True)
    face(mesh,strata[-1],.56,True)
    mesh.export('CourtyardLeaningSlate')


def fragments(rng):
    mesh=Surface()
    for outline,center,hi in (
        (((-.11,.31),(.064,.24),(.263,.36),(.254,.60),(.134,.69),(-.056,.62)),(.086,.48),.181),
        (((.19,.721),(.32,.639),(.503,.689),(.563,.816),(.387,.874),(.224,.843)),(.357,.756),.079),
        (((.83,.554),(.917,.511),(1.015,.542),(1.038,.658),(.918,.689)),(.936,.601),.045),
        (((.53,.907),(.59,.866),(.666,.891),(.642,.96),(.548,.972)),(.60,.92),.034),
    ):
        cx,cz=center
        base=[(x,-.012,z) for x,z in outline]
        shoulder=[(x,hi*rng.uniform(.39,.67),z) for x,z in outline]
        rim=[(cx+(x-cx)*.79,hi*rng.uniform(.69,.96),cz+(z-cz)*.78) for x,z in outline]
        crown=(cx,hi,cz)
        for i in range(len(base)):
            j=(i+1)%len(base)
            face(mesh,[base[i],shoulder[i],shoulder[j],base[j]],rng.uniform(.54,.71),True)
            face(mesh,[shoulder[i],rim[i],rim[j],shoulder[j]],rng.uniform(.63,.82),True)
            face(mesh,[rim[i],crown,rim[j]],rng.uniform(.73,.99))
        face(mesh,base,.51,True)
    mesh.export('CourtyardLeaningSlateFragments')


if __name__ == '__main__':
    random=Random(69287)
    slab(random)
    fragments(random)
