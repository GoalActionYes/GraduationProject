"""Grow folded bamboo sprays from actual culm joints in the existing garden mesh."""
import json
import math
from pathlib import Path
import struct
import numpy as np
from build import mesh

ROOT = Path(__file__).resolve().parent

def culm_joints():
    glb = (ROOT / 'BambooClump.glb').read_bytes()
    size = struct.unpack_from('<I', glb, 12)[0]
    desc = json.loads(glb[20:20+size])
    primitive = desc['meshes'][0]['primitives'][0]
    def stream(accessor, dtype, width):
        a = desc['accessors'][accessor]
        v = desc['bufferViews'][a['bufferView']]
        return np.frombuffer(glb, dtype, a['count']*width, 28+size+v.get('byteOffset',0)).reshape(-1,width)
    positions = stream(primitive['attributes']['POSITION'], '<f4', 3)
    faces = stream(primitive['indices'], '<u4', 1).reshape(-1,3)
    out = []
    for n in range(len(faces)-13):
        first = int(faces[n,0])
        if list(faces[n]) != [first,first+1,first+7]:continue
        if list(faces[n+12]) != [first+6,first,first+13]:continue
        a,b=positions[first:first+7],positions[first+7:first+14]
        root=a.mean(0);tip=b.mean(0)
        radius=np.linalg.norm(a-root,axis=1).mean()
        if radius>.013 and np.linalg.norm(tip-root)>.15 and 1.25<tip[1]<3.8:out.append(tip.astype(float))
    return np.asarray(out)

def build_sprays(seed=3925):
    rng=np.random.default_rng(seed)
    points=[];indices=[];colors=[]
    def vertex(p,tone):
        points.append(p);colors.append((*tone,1));return len(points)-1
    def stick(path,width):
        prev=None
        for i,pt in enumerate(path):
            direction=path[min(i+1,len(path)-1)]-path[max(0,i-1)]
            direction/=np.linalg.norm(direction)
            side=np.cross(direction,[0.,1.,0.]);side/=max(1e-8,np.linalg.norm(side))
            up=np.cross(direction,side)
            r=width*(1-.84*i/(len(path)-1))
            ring=[vertex(pt+r*(side*math.cos(j*math.tau/5)+up*math.sin(j*math.tau/5)),(.12,.15,.055)) for j in range(5)]
            if prev is not None:
                for j in range(5):
                    k=(j+1)%5;indices.extend([(prev[j],ring[j],prev[k]),(prev[k],ring[j],ring[k])])
            prev=ring
    def blade(start,az,length,dip):
        forward=np.array([math.cos(az),0.,math.sin(az)]);side=np.array([-forward[2],0.,forward[0]])
        width=rng.uniform(.048,.085)*length
        tone=np.array([.075,.171,.073])*rng.uniform(.73,1.18)
        roll=rng.uniform(-.85,.85)
        across=side*math.cos(roll)+np.array([0.,math.sin(roll),0.])
        prev=None
        for t in [0,.17,.44,.72,1.]:
            center=start+forward*length*t+np.array([0.,length*(.19*math.sin(t*math.pi)-dip*t*t),0.])
            rad=width*(math.sin(t*math.pi)**.74)
            ridge=np.array([0.,rad*.22,0.])
            ring=[vertex(center-across*rad,tone*.84),vertex(center+ridge,tone*1.12),vertex(center+across*rad,tone*.92)]
            if prev:
                for j in (0,1):indices.extend([(prev[j],ring[j],prev[j+1]),(prev[j+1],ring[j],ring[j+1])])
            prev=ring
    roots=culm_joints();chosen=rng.choice(len(roots),size=min(34,len(roots)),replace=False)
    for root in roots[chosen]:
        az=rng.uniform(0,math.tau);direction=np.array([math.cos(az),0.,math.sin(az)])
        length=rng.uniform(.40,.91);rise=rng.uniform(.08,.26)
        path=[root+direction*length*t+np.array([0.,rise*math.sin(t*1.8),0.]) for t in (0,.33,.66,1.)]
        stick(path,.006)
        for i,t in enumerate((.31,.54,.73,.92)):
            anchor=root+direction*length*t+np.array([0.,rise*math.sin(t*1.8),0.])
            heading=az+(-1)**i*rng.uniform(.47,1.18)
            twig=np.array([math.cos(heading),.14,math.sin(heading)])*rng.uniform(.15,.28)
            stick([anchor,anchor+twig*.55,anchor+twig],.003)
            for j,q in enumerate((.10,.29,.52,.75,.97)):
                blade(anchor+twig*q,heading+(-1)**j*rng.uniform(.28,.91),rng.uniform(.14,.29),rng.uniform(.18,.73))
    mesh('BambooRainSprays',points,indices,colors=colors)
    print(len(chosen),'sprays,',len(indices),'triangles')
if __name__=='__main__':
    build_sprays()
