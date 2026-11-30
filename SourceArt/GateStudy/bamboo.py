"""Build a clump of garden bamboo with tapering culms, branchlets and folded leaves."""
import math
import numpy as np
from build import mesh, rng

p,tr,col=[],[],[]
def add(pt,c):
    p.append(tuple(pt));col.append((*c,1))
    return len(p)-1
def stem(a,b,r0,r1,c):
    v=b-a
    t=np.cross(v,[1.,0.,0.]);t/=max(np.linalg.norm(t),1e-9)
    s=np.cross(v,t);s/=max(np.linalg.norm(s),1e-9)
    start=len(p)
    for pos,r in [(a,r0),(b,r1)]:
        for i in range(7):
            angle=i*math.tau/7
            add(pos+r*(t*math.cos(angle)+s*math.sin(angle)),c)
    for i in range(7):
        j=(i+1)%7
        tr.extend([(start+i,start+j,start+i+7),(start+j,start+j+7,start+i+7)])
def leaf(a,angle,length,tone):
    v=np.array([math.cos(angle),rng.uniform(-.25,.65),math.sin(angle)])
    side=np.array([-v[2],rng.uniform(-.32,.32),v[0]])*length*rng.uniform(.045,.079)
    mid=a+v*length*.46
    tip=a+v*length+np.array([0,-length*.43,0])
    k=len(p)
    for pt,fac in [(a,.65),(mid+side,.9),(mid+np.array([0,.012,0]),1.1),(mid-side,.84),(tip,.72)]:
        add(pt,[v*fac for v in tone])
    tr.extend([(k,k+1,k+2),(k,k+2,k+3),(k+1,k+4,k+2),(k+2,k+4,k+3)])
for i in range(15):
    h=rng.uniform(2.0,4.3)
    a=np.array([rng.uniform(-.65,.65),0.,rng.uniform(-.50,.50)])
    bend=np.array([rng.uniform(-.8,.8),0.,rng.uniform(-.75,.75)])
    rings=round(h/.28);last=a
    for j in range(1,rings+1):
        t=j/rings;b=a+bend*t*t+np.array([0,h*t,0]);r=.012+.012*(1-t)
        stem(last,b,r,r*.99,(.10,.16,.062))
        stem(b-np.array([0,.009,0]),b,r*1.11,r*1.12,(.16,.19,.09))
        last=b
        if t<.30 or rng.random()<.30:continue
        ang=rng.uniform(0,math.tau);length=rng.uniform(.27,.72)*(1.25-.5*t)
        branch=b+np.array([math.cos(ang)*length,.22,math.sin(ang)*length])
        stem(b,branch,.006,.002,(.10,.13,.054))
        for n in range(3):
            start=b+(branch-b)*(n+1)/4
            theta=ang+rng.choice([-1,1])*rng.uniform(.3,.86)
            end=start+np.array([math.cos(theta)*.18,.075,math.sin(theta)*.18])
            stem(start,end,.003,.001,(.08,.13,.051))
            for q in range(4):
                a0=theta+(-1)**q*rng.uniform(.4,1.3)
                g=rng.uniform(.55,1.15)
                leaf(start+(end-start)*q/3,a0,rng.uniform(.12,.25),(.061*g,.145*g,.055*g))
mesh("BambooClump",p,tr,colors=col)
