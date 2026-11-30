"""Build a 4.8 x 5.2 metre stone bed. glTF is Y up; all lengths are metres."""
import json, math, struct, random
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
rng=random.Random(576)
pos=[]; tris=[]
# Variable-width, staggered courses with warped shared seams.
def shift(x,z):
    return (x+.019*math.sin(7*z+1.8*x)+.011*math.sin(13*z),z+.025*math.sin(3*x+z)+.013*math.sin(10*x+.4*z))
for j in range(7):
    v0=-2.4+j*4.8/7
    cuts=[-2.6]
    while cuts[-1]<1.92:
        cuts.append(min(2.6,cuts[-1]+rng.uniform(.69,1.34)))
    if cuts[-1]<2.6:cuts.append(2.6)
    for left,right in zip(cuts,cuts[1:]):
        phase=rng.uniform(0,6.28)
        high=rng.uniform(.025,.085)
        nu=max(7,round((right-left)*20)); nv=16
        first=len(pos)
        for row in range(nv+1):
            for col in range(nu+1):
                a=col/nu; b=row/nv
                x=left+.010+(right-left-.020)*a
                z=v0+.009+(4.8/7-.018)*b
                x,z=shift(x,z)
                edge=min(a*(right-left),(1-a)*(right-left),b*.686,(1-b)*.686)
                # The stone shoulders rise above the shallow water. Depressions fill first.
                h=high+.024*math.sin(x*6.8+z*3+phase)+.012*math.cos(z*10-x*2)+.006*math.sin(x*18+z*7)
                h-=.049*max(0,1-edge/.067)**1.3
                pos.append((x,h,z))
        for row in range(nv):
            for col in range(nu):
                i=first+row*(nu+1)+col
                tris.extend([(i,i+nu+1,i+1),(i+1,i+nu+1,i+nu+2)])
p=np.array(pos,dtype='<f4'); idx=np.array(tris,dtype='<u4'); n=np.zeros_like(p)
face=np.cross(p[idx[:,1]]-p[idx[:,0]],p[idx[:,2]]-p[idx[:,0]])
for i in range(3):np.add.at(n,idx[:,i],face)
n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-8)
uv=p[:,[0,2]].copy()
arr=[p,n,uv,idx.flatten()]; data=b''; views=[]
for a in arr:
    raw=a.tobytes(); views.append(dict(buffer=0,byteOffset=len(data),byteLength=len(raw)));data+=raw
(root/'StoneBed.bin').write_bytes(data)
acc=[dict(bufferView=i,componentType=5126,count=len(p),type=t) for i,t in enumerate(['VEC3','VEC3','VEC2'])]
acc[0].update(min=p.min(0).tolist(),max=p.max(0).tolist())
acc.append(dict(bufferView=3,componentType=5125,count=idx.size,type='SCALAR'))
g=dict(asset=dict(version='2.0'),buffers=[dict(uri='StoneBed.bin',byteLength=len(data))],bufferViews=views,accessors=acc,meshes=[dict(name='StoneBed',primitives=[dict(attributes=dict(POSITION=0,NORMAL=1,TEXCOORD_0=2),indices=3)])],nodes=[dict(mesh=0)],scenes=[dict(nodes=[0])],scene=0)
(root/'StoneBed.gltf').write_text(json.dumps(g))
# Clip a separate water skin to each stone basin; gaps retain the dark joint.
water=[]
for tri in tris:
    polygon=[pos[i] for i in tri]
    clipped=[]
    for a,b in zip(polygon,polygon[1:]+polygon[:1]):
        plane=.046
        if a[1]<plane:clipped.append((a[0],plane+.0008,a[2]))
        if (a[1]<plane)!=(b[1]<plane):
            t=(plane-a[1])/(b[1]-a[1])
            clipped.append((a[0]+t*(b[0]-a[0]),plane+.0008,a[2]+t*(b[2]-a[2])))
    for k in range(1,len(clipped)-1):water.extend([clipped[0],clipped[k],clipped[k+1]])
p=np.array(water,dtype='<f4'); raw=p.tobytes(); (root/'ThinWater.bin').write_bytes(raw)
g.update(buffers=[dict(uri='ThinWater.bin',byteLength=len(raw))],bufferViews=[dict(buffer=0,byteLength=len(raw))],accessors=[dict(bufferView=0,componentType=5126,count=len(p),type='VEC3',min=p.min(0).tolist(),max=p.max(0).tolist())],meshes=[dict(name='ThinWater',primitives=[dict(attributes=dict(POSITION=0))])])
(root/'ThinWater.gltf').write_text(json.dumps(g))
