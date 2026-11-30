"""Cut a short run of granite coping to cover the two borders beside the rain path."""
import math
import random
from build import mesh

def curb(name,seed):
    rng=random.Random(seed)
    positions=[];uv=[];colors=[];faces=[]
    # Place joints around a clipped rectangle, with small edge chips at each end.
    z=-2.43
    while z<2.429:
        end=min(z+rng.uniform(.58,1.05),2.43)
        if 2.43-end<.28:end=2.43
        lo=z+.004;hi=end-.004
        a=.247+rng.uniform(-.003,.005)
        chip=[rng.uniform(.014,.036) for _ in range(4)]
        contour=[(-a+chip[0],lo),(a-chip[1],lo),(a,lo+chip[1]),(a,hi-chip[2]),(a-chip[2],hi),(-a+chip[3],hi),(-a,hi-chip[3]),(-a,lo+chip[0])]
        # Additional samples along long faces give each worked edge its own silhouette.
        edge=[]
        for k,(x,zz) in enumerate(contour):
            nx,nz=contour[(k+1)%len(contour)]
            n=max(1,math.ceil(math.hypot(nx-x,nz-zz)/.15))
            for i in range(n):
                t=i/n;edge.append((x+(nx-x)*t,zz+(nz-zz)*t))
        shift=rng.uniform(-.004,.006);tint=rng.uniform(.55,.95)
        chips=[rng.uniform(.0,.011) for _ in edge]
        def ring(level,shrink):
            ids=[]
            for i,(x,zz) in enumerate(edge):
                j=len(positions);ids.append(j)
                zz=(lo+hi)*.5+(zz-(lo+hi)*.5)*(1-shrink)
                positions.append((x*(1-shrink),level+shift-chips[i]*(1 if level>.45 else .15),zz))
                uv.append(((zz+2.43)*.76,(level+x*.28)*.86))
                colors.append((tint,min(1.,max(0.,level/.52)),.72,1.))
            return ids
        low=ring(-.01,.008);body=ring(.491,0.);bevel=ring(.532,.036)
        for src,dst in [(low,body),(body,bevel)]:
            for k in range(len(edge)):
                n=(k+1)%len(edge)
                faces.extend([(src[k],dst[k],src[n]),(src[n],dst[k],dst[n])])
        center=len(positions)
        positions.append((0,.532+shift,(lo+hi)*.5));uv.append((((lo+hi)*.5+2.43)*.76,1.5));colors.append((tint,1.,.9,1.))
        cap=[]
        for idx in bevel:
            x,y,zz=positions[idx];cap.append(len(positions))
            positions.append((x,y,zz));uv.append(((zz+2.43)*.76,1.5+x*.9));colors.append((tint,1.,.82,1.))
        for k in range(len(cap)):faces.append((center,cap[(k+1)%len(cap)],cap[k]))
        z=end
    mesh(name,positions,faces,uv,colors)

if __name__=='__main__':
    curb('GraniteVergeEast',602);curb('GraniteVergeWest',731)
