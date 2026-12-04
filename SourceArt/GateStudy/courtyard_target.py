"""Build the slaked wall, exposed masonry, woodland meshes, and low rain bed."""
from pathlib import Path
from random import Random
from math import atan2, cos, sin, pi, sqrt
import numpy as np
from build import mesh
from court_paving import read_surface

ROOT = Path(__file__).resolve().parent
rng = Random(482100)


class Surface:
    def __init__(self):
        self.pos, self.tris, self.uv, self.color = [], [], [], []

    def face(self, points, uv=None, tint=(1, 1, 1, 1)):
        start = len(self.pos)
        self.pos.extend(points)
        self.uv.extend(uv if uv is not None else [(p[0] * .88, p[1] * .88) for p in points])
        self.color.extend([tint] * len(points))
        self.tris.extend((start, start+i, start+i+1) for i in range(1,len(points)-1))

    def export(self, name):
        mesh(name, self.pos, self.tris, self.uv, self.color, destination=ROOT / (name + '.glb'))


def exposed_height(x):
    return max(.22, .34 + .88 * np.exp(-((x-4.35)/1.88)**2)
                + .093*sin(7.5*x) + .05*cos(15.3*x))


def wall():
    plaster, masonry = Surface(), Surface()
    for i in range(135):
        a,b=i*.10,(i+1)*.10
        ha,hb=exposed_height(a),exposed_height(b)
        plaster.face([(a,ha,.026),(b,hb,.026),(b,3.05,.02),(a,3.05,.02)])
        plaster.face([(a,ha,.026),(a,ha,-.025),(b,hb,-.025),(b,hb,.026)])
    # The individual stones have bevels, a chipped outline and separate UVs.
    for row in range(7):
        x=-.14 if row%2 else -.02
        base=row*.196-.041
        while x<13.5:
            width=rng.uniform(.22,.58);height=rng.uniform(.153,.204)
            if base < exposed_height(x+width*.47)+.14:
                h=.060+rng.uniform(-.022,.027)
                y=base+rng.uniform(-.018,.015)
                x1=x+width-.017
                c=.028+rng.uniform(0,.022)
                loop=[(x+c,y),(x1-c,y+.006),(x1,y+c),(x1-.007,y+height-c),
                      (x1-c,y+height),(x+c,y+height+.008),(x,y+height-c),(x+.003,y+c)]
                cx,cy=x+width/2,y+height/2
                rim=[(px,py,h-.024) for px,py in loop]
                crown=[(cx+(px-cx)*.87,cy+(py-cy)*.84,h+.012+rng.uniform(-.009,.009)) for px,py in loop]
                shade=rng.uniform(.63,.95)
                tint=(shade,shade,shade,1)
                masonry.face(crown,tint=tint)
                for j in range(8):
                    k=(j+1)%8
                    masonry.face([rim[j],rim[k],crown[k],crown[j]],tint=tint)
            x+=width
    bed=Surface()
    bed.face([(0,-.02,-.032),(13.5,-.02,-.032),(13.5,1.47,-.032),(0,1.47,-.032)])
    bed.export('CourtyardMortarBed')
    plaster.export('CourtyardBrokenPlaster')
    masonry.export('CourtyardFieldstone')


def ray_tube(surface, a, b, r0, r1):
    dx,dy,dz=[t-s for s,t in zip(a,b)]
    yaw=atan2(dz,dx)
    t=(cos(yaw+pi/2),0,sin(yaw+pi/2))
    v=(-cos(yaw)*dy, sqrt(dx*dx+dz*dz), -sin(yaw)*dy)
    k=sqrt(sum(q*q for q in v))
    v=tuple(q/k for q in v) if k>1e-8 else (1,0,0)
    def ring(pos,r):
        return [tuple(pos[j]+r*(cos(i*pi/4)*t[j]+sin(i*pi/4)*v[j]) for j in range(3)) for i in range(8)]
    x,y=ring(a,r0),ring(b,r1)
    for j in range(8):
        k=(j+1)%8
        surface.face([x[j],x[k],y[k],y[j]],[(j/8,0),((j+1)/8,0),((j+1)/8,1),(j/8,1)])


def woodland():
    wood,leaf,ground=Surface(),Surface(),Surface()
    for i in range(26):
        x=rng.uniform(.8,18.5);z=rng.uniform(-8,8)
        if x<4 and abs(z)<1.8:z+=2.8 if z>0 else -2.8
        h=rng.uniform(3.3,8.0);r=rng.uniform(.06,.18)
        bend=rng.uniform(-.6,.6)
        a=(x,-.12,z);b=(x+bend*.4,h*.54,z-.15);c=(x+bend,h,z+.20)
        ray_tube(wood,a,b,r*1.25,r*.73)
        ray_tube(wood,b,c,r*.74,r*.12)
        for j in range(6):
            ang=rng.uniform(0,2*pi); length=rng.uniform(.65,1.8)
            ox,oz=cos(ang),sin(ang)
            root=(x+bend*.58,h*(.48+.052*j),z)
            end=(root[0]+ox*length,root[1]+rng.uniform(.4,1.6),root[2]+oz*length)
            ray_tube(wood,root,end,r*.40,.011)
            for k in range(66):
                u,v,w=[rng.uniform(-1,1) for _ in range(3)]
                px,py,pz=end[0]+u*.82,end[1]+v*.52,end[2]+w*.78
                ang=rng.uniform(0,2*pi); ux,uz=cos(ang),sin(ang)
                s=rng.uniform(.035,.125); ly=rng.uniform(-.055,.092)
                shade=rng.uniform(.35,.87)
                p=(px,py,pz)
                a=(px-uz*s,py-ly,pz+ux*s); b=(px+ux*s*2,py+s*.38,pz+uz*s*2)
                c=(px+uz*s,py+ly,pz-ux*s)
                leaf.face([p,a,b,c],tint=(shade*.50,shade*.76,shade*.31,1))
    def terrain(x,z):
        bank=min(1,abs(z)/4)
        return -.08+.15*bank*cos(x*.71+z*.53)+.19*bank*sin(z*.88)+.054*sin(x+z*2.2)
    for ix in range(39):
        x=ix*.5
        for iz in range(36):
            z=iz*.5-9
            coords=[(x,z),(x,z+.5),(x+.5,z+.5),(x+.5,z)]
            ground.face([(a,terrain(a,b),b) for a,b in coords],[(a*.69,b*.69) for a,b in coords])
    wood.export('CourtyardWoodlandTrunks')
    leaf.export('CourtyardWoodlandLeaves')
    ground.export('CourtyardWoodlandBank')


def rain_path():
    p,t,uv,col=read_surface(ROOT/'CourtGateApproach.glb')
    lateral,height,longitudinal=p.T
    longitudinal *= 1.328
    x=20.055-longitudinal
    center=1.26+.28*np.sin(x*1.55)+.15*np.cos(x*3.2)
    width=.47+.14*np.sin(x*1.7)
    end=np.clip((x-15.2)/.39,0,1)*np.clip((24.1-x)/.63,0,1)
    # Displace only a supported band to the right of the rolling centerline.
    recess=.045*np.exp(-((lateral-center)/width)**2)*end
    for ridge in (18.55, 20.31, 22.58):
        recess *= 1. - .98*np.exp(-((x-ridge)/.137)**2)
    recess*=np.clip((lateral-.58)/.36,0,1)
    height-=recess
    col[:,1]=np.minimum(col[:,1],np.clip(1-recess/.065,0,1))
    mesh('CourtyardReflectingCourse',p,t,uv,col,destination=ROOT/'CourtyardReflectingCourse.glb')
    puddles=Surface()
    level=.0022
    for tri in p[t]:
        if max(tri[:,1])<-.043 or min(tri[:,1])>=level or max(tri[:,0])<.62: continue
        cut=[]
        for i,a in enumerate(tri):
            b=tri[(i+1)%3]
            if a[1]<level:cut.append(a)
            if (a[1]<level)!=(b[1]<level):cut.append(a+(b-a)*((level-a[1])/(b[1]-a[1])))
        if len(cut)>=3:
            puddles.face([(a[0],level+.0005,a[2]) for a in cut],[(a[0],a[2]) for a in cut])
            for index, a in enumerate(cut, start=len(puddles.color)-len(cut)):
                puddles.color[index] = (1, 1, 1, min(1., max(0., (level-a[1])/.015)))
    puddles.export('CourtyardGateRainPockets')


if __name__=='__main__':
    wall()
    woodland()
    rain_path()
