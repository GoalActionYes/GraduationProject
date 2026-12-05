"""Place bamboo litter against the actual rainwater and stone top surfaces (metres)."""
from collections import defaultdict
import argparse
import math
import random
from pathlib import Path
import numpy as np
from build import mesh
from sphere_support import read_triangles

ART=Path(__file__).resolve().parent

def surface_lookup(file):
    tris=read_triangles(file).astype(np.float32)
    cross=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
    bins=defaultdict(list)
    for tri in tris[cross[:,1]>1e-9]:
        uv=tri[:,[0,2]]
        lo=np.floor(uv.min(0)*8).astype(int);hi=np.floor(uv.max(0)*8).astype(int)
        for x in range(lo[0],hi[0]+1):
            for z in range(lo[1],hi[1]+1):bins[x,z].append(tri)
    def sample(x,z):
        highest = None
        for a,b,c in bins[math.floor(x*8),math.floor(z*8)]:
            ux,uz=b[0]-a[0],b[2]-a[2];vx,vz=c[0]-a[0],c[2]-a[2]
            det=ux*vz-uz*vx;dx,dz=x-a[0],z-a[2]
            u=(dx*vz-dz*vx)/det;v=(ux*dz-uz*dx)/det
            if u>=-.0001 and v>=-.0001 and u+v<=1.0001:
                height = float(a[1]+u*(b[1]-a[1])+v*(c[1]-a[1]))
                if highest is None or height > highest:
                    highest = height
        return highest
    return sample

def build(stone_path=ART / 'BalancedFlagstones.glb', water_path=None, output=None, groups=None):
    stone_path = Path(stone_path)
    water_path = Path(water_path) if water_path is not None else stone_path.with_name('BalancedWater.glb')
    output = Path(output) if output is not None else stone_path.with_name('SettledBambooLeaves.glb')
    output.parent.mkdir(parents=True, exist_ok=True)
    stone=surface_lookup(stone_path)
    pool=surface_lookup(water_path)
    rng=random.Random(4071);p=[];uv=[];faces=[];colors=[]
    if groups is None:
        groups=[(.82,-1.62,7),(.93,-.31,9),(1.21,.74,6),(1.19,1.43,5),(-2.91,.35,14),(-3.17,-1.58,12),(3.04,1.05,11),(2.77,-.91,8)]
    for x0,z0,count in groups:
        prevailing=rng.uniform(-1,1)
        for j in range(count):
            x=x0+rng.gauss(0,.13);z=z0+rng.gauss(0,.18)
            bed=stone(x,z);water=pool(x,z)
            if bed is None:continue
            length=rng.uniform(.079,.189);width=length*rng.uniform(.058,.089)
            angle=prevailing+rng.gauss(0,.65)
            ux,uz=math.cos(angle),math.sin(angle);vx,vz=-uz,ux
            base=water if water is not None else bed
            curl=rng.uniform(.0008,.005) if water is not None else rng.uniform(.004,.014)
            tint=rng.choice([(.155,.098,.041),(.203,.147,.064),(.106,.104,.051),(.138,.078,.042)])
            first=len(p)
            for i in range(9):
                t=i/8;span=max(.016,math.sin(t*math.pi)**.85)
                bend=.013*t*t-.003*t
                for k in (-1,0,1):
                    dx=length*(t-.5);offset=bend+k*width*span
                    xx=x+dx*ux+offset*vx;zz=z+dx*uz+offset*vz
                    rock=stone(xx,zz);wet=pool(xx,zz)
                    floor=max([v for v in (rock,wet) if v is not None],default=base)
                    y=max(base-.004,floor)+.0009+curl*t**3+.0016*span*(1-abs(k))
                    p.append((xx,y,zz));uv.append((t,.5*(k+1)))
                    value=(.87+.20*(1-abs(k)))*(.82+.18*span)
                    colors.append(tuple(channel*value for channel in tint)+(1.,))
            for i in range(8):
                for k in range(2):
                    a=first+i*3+k;faces.extend([(a,a+1,a+3),(a+1,a+4,a+3)])
    mesh('SettledBambooLeaves',p,faces,uv,colors,destination=output)
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stone', type=Path, nargs='?', default=ART / 'BalancedFlagstones.glb')
    parser.add_argument('--water', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    build(args.stone, args.water, args.output)
