"""Place mineral joint fill and small slate spalls under the visible paver edges."""
import argparse
from pathlib import Path
import math
import random
import numpy as np
from PIL import Image, ImageFilter
from build import mesh
from sphere_support import read_triangles, rasterize

ROOT = Path(__file__).resolve().parent

def boundary_points(tris):
    # Only the scan's upper faces define joint edges. Side walls close each slab below.
    normal=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
    top=tris[normal[:,1]>1e-10]
    points,indices=np.unique(np.round(top.reshape(-1,3),6),axis=0,return_inverse=True)
    faces=indices.reshape(-1,3)
    edges=np.sort(np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]]),axis=1)
    pairs,counts=np.unique(edges,axis=0,return_counts=True)
    boundary=points[pairs[counts==1]]
    joints=[]
    for a,b in boundary:
        # Do not lay a dark line round the outside of the study area.
        if abs(a[0])>3.50 or abs(a[2])>2.37:continue
        for t in np.linspace(0,1,max(2,round(np.linalg.norm(b-a)/.012)+1)):
            joints.append(a+(b-a)*t)
    return np.asarray(joints)

def build(stone_path=ROOT / 'BalancedFlagstones.glb', output_directory=None):
    stone_path = Path(stone_path)
    output_directory = Path(output_directory) if output_directory is not None else stone_path.parent
    output_directory.mkdir(parents=True, exist_ok=True)
    tris=read_triangles(stone_path)
    x=np.linspace(-3.55,3.55,357);z=np.linspace(-2.42,2.42,245)
    h=rasterize(tris,x,z);rows,cols=h.shape
    knots=boundary_points(tris)
    ix=np.clip(np.searchsorted(x,knots[:,0]),0,cols-1)
    iz=np.clip(np.searchsorted(z,knots[:,2]),0,rows-1)
    visible=np.zeros((rows,cols),np.uint8);visible[iz,ix]=255
    visible=np.asarray(Image.fromarray(visible).filter(ImageFilter.MaxFilter(5)))>0
    windows=np.lib.stride_tricks.sliding_window_view(np.pad(h,2,mode='edge'),(5,5))
    local=windows.reshape(rows,cols,25)
    silt=np.quantile(local,.4,axis=2)-.011
    silt=np.minimum(silt,np.where(h>-.0155,h-.003,np.inf))
    xx,zz=np.meshgrid(x,z)
    fine=.0012*np.sin(51*xx+17*zz)*np.sin(31*zz-19*xx)
    silt+=fine
    grid=np.arange(rows*cols).reshape(rows,cols)[::2,::2]
    marked=np.lib.stride_tricks.sliding_window_view(visible,(3,3))[::2,::2].any(axis=(2,3))
    a,b,c,e=[v[marked] for v in (grid[:-1,:-1],grid[:-1,1:],grid[1:,:-1],grid[1:,1:])]
    triangles=np.concatenate([np.stack((a,c,b),-1),np.stack((b,c,e),-1)])
    used,remap=np.unique(triangles,return_inverse=True)
    positions=np.stack([xx,silt,zz],axis=-1).reshape(-1,3)[used]
    uv=np.stack([xx*2.1,zz*2.1],axis=-1).reshape(-1,2)[used]
    stain=.45+.23*np.sin(xx*4.1+zz*3.5)+.12*np.sin(zz*13-xx*5)
    color=np.stack([stain,np.clip((silt+.012)/.062,0,1),np.ones_like(xx)*.42,np.ones_like(xx)],axis=-1).reshape(-1,4)[used]
    mesh('RainJointSilt',positions,remap.reshape(-1,3),uv,color, destination=output_directory / 'RainJointSilt.glb')
    rng=random.Random(6014);pos=[];uvs=[];faces=[];colors=[]
    anchors=[(-2.83,.47),(-2.64,-.82),(2.72,1.33),(3.04,-1.50),(1.27,-1.61),(1.02,-.42),(1.31,.89),(-.82,.31)]
    for ax,az in anchors:
        dist=np.linalg.norm(knots[:,[0,2]]-[ax,az],axis=1)
        closest=knots[np.argmin(dist)];near=knots[np.linalg.norm(knots[:,[0,2]]-closest[[0,2]],axis=1)<.24]
        for _ in range(rng.randint(7,17)):
            seed=near[rng.randrange(len(near))]
            px,pz=seed[0]+rng.uniform(-.012,.012),seed[2]+rng.uniform(-.012,.012)
            i=int(np.clip(np.searchsorted(x,px),0,cols-1));j=int(np.clip(np.searchsorted(z,pz),0,rows-1))
            floor=silt[j,i];size=rng.uniform(.006,.024);th=rng.uniform(.003,.012)
            angle=rng.uniform(0,math.tau);phase=rng.uniform(0,math.tau)
            extent=rng.uniform(.51,.86);tone=rng.uniform(.45,.86);start=len(pos)
            shape=[]
            for k in range(6):
                a=phase+k*math.tau/6;r=size*rng.uniform(.75,1.15)
                u,v=math.cos(a)*r,math.sin(a)*r*extent
                shape.append((u*math.cos(angle)-v*math.sin(angle),u*math.sin(angle)+v*math.cos(angle)))
            for k,(dx,dz) in enumerate(shape):
                pos.append((px+dx,floor-.001,pz+dz));uvs.append((px+dx,pz+dz));colors.append((tone*.72,.6,.1,1))
            for dx,dz in shape:
                pos.append((px+dx*.80,floor+th*(.6+rng.random()*.30),pz+dz*.80));uvs.append((px+dx,pz+dz));colors.append((tone,.76,.8,1))
            pos.append((px,floor+th,pz));uvs.append((px,pz));colors.append((tone,.80,.92,1))
            for k in range(6):
                n=(k+1)%6;faces.extend([(start+k,start+6+k,start+n),(start+n,start+6+k,start+6+n),(start+12,start+6+n,start+6+k)])
    mesh('RainJointSpalls',pos,faces,uvs,colors, destination=output_directory / 'RainJointSpalls.glb')
    print('joint fill',len(triangles),'faces; spalls',len(pos)//13)
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stone', type=Path, nargs='?', default=ROOT / 'BalancedFlagstones.glb')
    parser.add_argument('--output-directory', type=Path)
    args = parser.parse_args()
    build(args.stone, args.output_directory)
