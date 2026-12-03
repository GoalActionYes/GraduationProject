"""Make a chipped slate fragment and a sliver for the courtyard verge (metres)."""
from pathlib import Path
from build import mesh


def build(destination):
    # Shared slab dimensions, with warped thickness and irregular chipped edges.
    outline = [(-.22,-.31),(-.03,-.34),(.19,-.29),(.23,-.16),(.19,.26),
               (.10,.32),(-.17,.27),(-.24,.07)]
    heights = [.044,.064,.062,.049,.042,.031,.038,.051]
    positions = [
        (x * factor, y, z * factor)
        for factor, level in ((.92, 'bottom'),(1., 'edge'),(.91, 'top'))
        for (x,z), h in zip(outline,heights)
        for y in ({'bottom':-.028,'edge':h-.016,'top':h}[level],)
    ]
    positions.append((-.03,.054,.01))
    triangles,uvs,vertices=[],[],[]
    count=len(outline)
    for i in range(count):
        j=(i+1)%count
        for ring in range(2):
            a,b=positions[ring*count+i],positions[ring*count+j]
            c,d=positions[(ring+1)*count+i],positions[(ring+1)*count+j]
            n=len(vertices)
            vertices.extend((a,b,c,d))
            uvs.extend(((a[0]+a[2],a[1]),(b[0]+b[2],b[1]),(c[0]+c[2],c[1]),(d[0]+d[2],d[1])))
            triangles.extend(((n,n+1,n+2),(n+1,n+3,n+2)))
        n=len(vertices)
        cap=[positions[-1],positions[2*count+j],positions[2*count+i]]
        vertices.extend(cap)
        uvs.extend((x,z) for x,_,z in cap)
        triangles.append((n,n+1,n+2))
    colors=[(.65,.39,.38,1.)]*len(vertices)
    mesh('PorcelainEdgeSlate',vertices,triangles,uvs,colors,destination=destination)


if __name__=='__main__':
    build(Path(__file__).with_name('PorcelainEdgeSlate.glb'))
