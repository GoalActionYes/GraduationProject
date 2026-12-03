"""Fit a smooth collision surface to the clearance of a 50 cm rolling sphere.

Input and output coordinates are metres. Dilation finds the lowest admissible
sphere centre. Erosion reconstructs the surface reached by that sphere.
"""
import argparse
import json
import math
from pathlib import Path
import struct
import numpy as np
from build import mesh

ROOT = Path(__file__).resolve().parent

def read_triangles(path):
    raw = path.read_bytes()
    size = struct.unpack_from('<I', raw, 12)[0]
    desc = json.loads(raw[20:20+size])
    primitive = desc['meshes'][0]['primitives'][0]
    def stream(index, width):
        a = desc['accessors'][index]
        v = desc['bufferViews'][a['bufferView']]
        dtype = {5126:'<f4', 5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']]
        stride = np.dtype(dtype).itemsize
        start = 28+size+v.get('byteOffset',0)+a.get('byteOffset',0)
        return np.ndarray((a['count'],width),dtype,buffer=raw,offset=start,strides=(v.get('byteStride',width*stride),stride))
    pos=stream(primitive['attributes']['POSITION'],3).astype(float)
    idx=stream(primitive['indices'],1).reshape(-1,3)
    return pos[idx]

def rasterize(triangles, x, z):
    height=np.full((len(z),len(x)),-.016)
    for a,b,c in triangles:
        u=b-a;v=c-a;det=u[0]*v[2]-u[2]*v[0]
        if det>=-1e-10:continue
        start_x=np.searchsorted(x,min(a[0],b[0],c[0]))
        end_x=np.searchsorted(x,max(a[0],b[0],c[0]),side='right')
        start_z=np.searchsorted(z,min(a[2],b[2],c[2]))
        end_z=np.searchsorted(z,max(a[2],b[2],c[2]),side='right')
        if start_x>=end_x or start_z>=end_z:continue
        dx=x[None,start_x:end_x]-a[0];dz=z[start_z:end_z,None]-a[2]
        s=(dx*v[2]-dz*v[0])/det;t=(dz*u[0]-dx*u[2])/det
        inside=(s>=0)&(t>=0)&(s+t<=1)
        patch=height[start_z:end_z,start_x:end_x]
        patch[inside]=np.maximum(patch[inside],(a[1]+s*u[1]+t*v[1])[inside])
    return height

def sphere_envelope(surface, dx, dz, radius):
    relief=surface.max()-surface.min()
    reach=math.sqrt(max(0,2*radius*relief-relief**2))
    nx,nz=math.ceil(reach/dx),math.ceil(reach/dz)
    def sweep(field,upper):
        pad=np.pad(field,((nz,nz),(nx,nx)),mode='edge')
        out=np.full_like(field,-np.inf if upper else np.inf)
        for j in range(-nz,nz+1):
            for i in range(-nx,nx+1):
                r2=(j*dz)**2+(i*dx)**2
                if r2>reach**2:continue
                drop=radius-math.sqrt(max(0,radius*radius-r2))
                sample=pad[nz+j:nz+j+field.shape[0],nx+i:nx+i+field.shape[1]]
                if upper:np.maximum(out,sample-drop,out=out)
                else:np.minimum(out,sample+drop,out=out)
        return out
    return sweep(sweep(surface,True),False)

def build(source, destination=None, radius_cm=50.0):
    if not math.isfinite(radius_cm) or radius_cm <= 0:
        raise ValueError("Ball radius must be a positive finite distance in centimetres")
    x=np.linspace(-3.55,3.55,357);z=np.linspace(-2.42,2.42,245)
    raw=rasterize(read_triangles(source),x,z)
    h=sphere_envelope(raw,x[1]-x[0],z[1]-z[0],radius_cm/100)
    # Straight movement depends on the graded central ridge. Keep it level sideways.
    shoulder=np.clip((abs(x)-.28)/.20,0,1)
    shoulder=shoulder**2*(3-2*shoulder)
    center=np.median(h[:,abs(x)<.15],axis=1)
    h=center[:,None]*(1-shoulder)+h*shoulder
    h=h[::2,::2];xx,zz=np.meshgrid(x[::2],z[::2]);pos=np.stack((xx,h,zz),axis=-1).reshape(-1,3)
    ids=np.arange(len(pos)).reshape(h.shape)
    a,b,c,e=ids[:-1,:-1],ids[:-1,1:],ids[1:,:-1],ids[1:,1:]
    faces=np.concatenate([np.stack((a,c,b),-1).reshape(-1,3),np.stack((b,c,e),-1).reshape(-1,3)])
    output = destination if destination is not None else source.with_name('ShelteredRollSupport.glb')
    mesh('ShelteredRollSupport',pos,faces,destination=output)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path,nargs='?',default=ROOT/'BalancedFlagstones.glb')
    parser.add_argument('--output',type=Path,help='Output GLB. Defaults to the input mesh directory.')
    parser.add_argument('--radius-cm',type=float,default=50.0,help='Physical ball radius in centimetres.')
    args=parser.parse_args()
    build(args.source, args.output, args.radius_cm)
