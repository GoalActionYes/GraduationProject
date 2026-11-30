"""Build courtyard assets in metres. Axes passed to mesh() are lateral, up, longitudinal."""
import json
import math
import random
import struct
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent
rng = random.Random(18723)


def mesh(name, positions, triangles, uvs=None, colors=None, *, destination=None):
    p = np.asarray(positions, dtype="<f4")
    idx = np.asarray(triangles, dtype="<u4")
    normals = np.zeros_like(p)
    weighted = np.cross(p[idx[:, 1]] - p[idx[:, 0]], p[idx[:, 2]] - p[idx[:, 0]])
    for corner in range(3):
        np.add.at(normals, idx[:, corner], weighted)
    normals /= np.maximum(1e-12, np.linalg.norm(normals, axis=1)[:, None])
    streams = [p, normals, np.asarray(uvs if uvs is not None else p[:, [0, 2]], dtype="<f4")]
    types = ["VEC3", "VEC3", "VEC2"]
    attributes = {"POSITION": 0, "NORMAL": 1, "TEXCOORD_0": 2}
    if colors is not None:
        attributes["COLOR_0"] = len(streams)
        streams.append(np.asarray(colors, dtype="<f4"))
        types.append("VEC4")
    indices = len(streams)
    streams.append(idx.flatten())
    types.append("SCALAR")
    blob = bytearray()
    views, accessors = [], []
    for stream, kind in zip(streams, types):
        views.append(dict(buffer=0, byteOffset=len(blob), byteLength=stream.nbytes))
        accessors.append(dict(bufferView=len(views)-1, componentType=5125 if kind=="SCALAR" else 5126, count=len(stream), type=kind))
        blob.extend(stream.tobytes())
    accessors[0].update(min=p.min(axis=0).tolist(), max=p.max(axis=0).tolist())
    desc = dict(asset=dict(version="2.0"), buffers=[dict(byteLength=len(blob))], bufferViews=views,
                accessors=accessors, meshes=[dict(name=name,primitives=[dict(attributes=attributes,indices=indices)])],
                nodes=[dict(mesh=0)], scenes=[dict(nodes=[0])], scene=0)
    txt=json.dumps(desc,separators=(",",":")).encode("utf8")
    txt+=b" "*(-len(txt)%4)
    out=struct.pack("<4sII",b"glTF",2,28+len(txt)+len(blob))
    target = Path(destination) if destination is not None else OUT / (name + ".glb")
    target.write_bytes(out+struct.pack("<I4s",len(txt),b"JSON")+txt+struct.pack("<I4s",len(blob),b"BIN\x00")+blob)


def make_path(dry=False):
    p,tri,uv,colors=[],[],[],[]
    # The scan and rendered PBR maps share UVs. Average fine detail into a mesh-scale relief.
    src=Image.open(OUT/"StoneHeight.png").convert("F").resize((160,160),Image.Resampling.BOX)
    height_map=np.asarray(src,dtype=float)
    low,high=np.percentile(height_map,[2,98]);height_map=np.clip((height_map-low)/(high-low),0,1)-.5
    water,water_tri,water_colors=[],[],[]
    # The grade drains to a sinuous low strip on one side. Height in metres.
    def grade(x,z):
        gutter=.99+.24*math.sin(1.37*z)+.18*math.sin(2.3*z+.6)
        flank=min(1.,abs(x-gutter)/.70)
        smooth=flank*flank*(3.-2.*flank)
        return .012+.028*smooth+.0018*math.sin(.9*x-.75*z)
    z=-2.42
    while z<2.41:
        depth=min(2.42-z,rng.uniform(.46,.79))
        x=-3.55
        while x<3.54:
            width=min(3.55-x,rng.uniform(.62,1.56))
            if 0<3.55-(x+width)<.32:width=3.55-x
            bias=rng.uniform(-.004,.008)
            phase=rng.uniform(0,6.28)
            shade=rng.uniform(.76,1)
            uoff,voff=rng.random()*4,rng.random()*4
            nx=max(3,round(width*22)); nz=max(3,round(depth*22)); first=len(p)
            cracked = not dry and width>.71 and 1.1<phase<2.65
            split=nx//2
            for j in range(nz+1):
                for i in range(nx+1):
                    s,t=i/nx,j/nz
                    crackdist=2.
                    if cracked:
                        seam=.41+.25*(t-.5)+.064*math.sin(8*t+phase)+.023*math.sin(21*t-phase)
                        aperture=(.004+.0025*math.sin(13*t+phase))/width
                        if i<=split:s=(seam-aperture)*i/split
                        else:s=seam+aperture+(1-seam-aperture)*(i-split-1)/(nx-split-1)
                        crackdist=abs(s-seam)*width
                    xx=x+.006+(width-.012)*s
                    zz=z+.006+(depth-.012)*t
                    # One shared meander per seam. Clip corners to expose the stone joint.
                    inset=.035*(max(0,1-min(t,1-t)*depth/.048)**2)
                    xx+=inset*(1-2*s)*max(0,1-min(s,1-s)*width/.056)
                    xx+=.010*math.sin(5.3*zz+xx*.8)+.003*math.sin(19*zz+3*xx)
                    zz+=.012*math.sin(3.4*xx+zz*.7)+.003*math.sin(13*xx+zz)
                    edge=min(s*width,(1-s)*width,t*depth,(1-t)*depth,crackdist)
                    h=grade(xx,zz)+bias+.004*math.sin(5*xx+phase+zz)+.0025*math.sin(7.2*zz+2.1*xx+phase)
                    tx=(xx*.67+uoff)%1;tz=(zz*.67+voff)%1
                    rr=int(tz*160)%160;cc=int(tx*160)%160
                    h+=float(height_map[rr,cc])*.012*min(1.,edge/.035)
                    h-=.015*max(0,1-edge/.027)**1.5
                    # Feather elevation and moisture across the join to the dry approach.
                    lead=min(1.,max(0.,(2.42-abs(zz))/.46))
                    lead=lead*lead*(3.-2.*lead)
                    if not dry:
                        lip=.032*math.exp(-((2.42-abs(zz)-.39)/.16)**2)
                        h=.004+(h-.004)*lead+lip
                        # A broad, nearly level centerline supports predictable straight rolls.
                        shoulder=min(1.,max(0.,(abs(xx)-.32)/.25))
                        shoulder=shoulder*shoulder*(3.-2.*shoulder)
                        center=.004+.036*lead+lip
                        center-=.003*lead*max(0,1-edge/.026)
                        h=center+(h-center)*shoulder
                    if dry:
                        # Ground the approach within a flat resting strip at the spawn.
                        ramp=min(1.,max(0.,(abs(xx)-.74)/.62))
                        h=ramp*h*.47
                    p.append((xx,h,zz));uv.append((xx*.67+uoff,zz*.67+voff))
                    colors.append((shade,1.0 if dry else (1-lead)+lead*np.clip((h-.012)/.027,0,1),min(1,edge/.065),1))
            for j in range(nz):
                for i in range(nx):
                    if cracked and i==split:continue
                    k=first+j*(nx+1)+i
                    tri.extend([(k,k+nx+1,k+1),(k+1,k+nx+1,k+nx+2)])
            x+=width
        z+=depth
    if dry:
        mesh("DryCourse",p,tri,uv,colors)
        return
    plane=.029
    for inds in tri:
        pts=[p[i] for i in inds]
        poly=[]
        if abs(sum(pt[2] for pt in pts)/3)>2.03:continue
        for a,b in zip(pts,pts[1:]+pts[:1]):
            if a[1]<plane:poly.append(a)
            if (a[1]<plane)!=(b[1]<plane):
                ratio=(plane-a[1])/(b[1]-a[1])
                poly.append(tuple(a[i]+ratio*(b[i]-a[i]) for i in range(3)))
        for i in range(1,len(poly)-1):
            start=len(water)
            for xx,h,zz in (poly[0],poly[i],poly[i+1]):
                water.append((xx,plane+.0004,zz))
                water_colors.append((1,1,1,min(1,max(0,(plane-h)/.011))))
            water_tri.append((start,start+1,start+2))
    # Close each stone edge down to its silt bed so grazing views see a side wall.
    top_count=len(tri)
    edge_count={}
    for face in tri[:top_count]:
        for a,b in zip(face,face[1:]+face[:1]):
            key=(min(a,b),max(a,b))
            if key in edge_count:edge_count[key]=None
            else:edge_count[key]=(a,b)
    for edge in edge_count.values():
        if edge is None:continue
        a,b=edge;first=len(p)
        for i,base in [(a,False),(b,False),(a,True),(b,True)]:
            x,h,z=p[i];p.append((x,-.016 if base else h,z));uv.append(uv[i]);colors.append(colors[i])
        tri.extend([(first+1,first,first+2),(first+1,first+2,first+3)])
    mesh("BalancedFlagstones",p,tri,uv,colors)
    mesh("BalancedWater",water,water_tri,colors=water_colors)


if __name__=="__main__":
    make_path()
    make_path(dry=True)
