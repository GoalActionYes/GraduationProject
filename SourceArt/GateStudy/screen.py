"""Limewashed screen around a true moon-gate opening, in metres."""
from build import mesh
import math
p,tri=[],[]
cz=1.52;outer_x=5.69;top=3.37;bottom=-.32;radius=1.78
angles=sorted({i*math.tau/112 for i in range(112)}|{math.atan2(y-cz,x)%math.tau for x in [-outer_x,outer_x] for y in [bottom,top]})
def span(a,d):
    c,s=math.cos(a),math.sin(a)
    t=min(outer_x/max(1e-9,abs(c)),(top-cz)/max(s,1e-9) if s>0 else (cz-bottom)/max(-s,1e-9))
    return (radius*c,cz+radius*s,d),(t*c,cz+t*s,d)
def face(a,b,c,d):
    k=len(p);p.extend([a,b,c,d]);tri.extend([(k,k+1,k+2),(k,k+2,k+3)])
for i,a in enumerate(angles):
    b=angles[(i+1)%len(angles)]
    i0,o0=span(a,-.22);i1,o1=span(b,-.22)
    j0,q0=span(a,.22);j1,q1=span(b,.22)
    face(i0,i1,o1,o0);face(j0,q0,q1,j1);face(o0,o1,q1,q0);face(i0,j0,j1,i1)
mesh("MoonScreen",p,tri)
