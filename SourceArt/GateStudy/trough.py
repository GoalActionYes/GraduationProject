"""Hollow, battered limestone planting trough; dimensions in metres."""
import math
from build import mesh,rng
p,tr,uv,c=[],[],[],[]
# Clockwise from the front in plan. Clip all corners and run joints around the vessel.
ring=[(-1.61,-.88),(1.55,-.88),(1.72,-.73),(1.72,.73),(1.55,.88),(-1.6,.88),(-1.72,.69),(-1.72,-.73)]
loop=[]
for j,(x,z) in enumerate(ring):
    xx,zz=ring[(j+1)%len(ring)]
    n=max(1,round(math.hypot(xx-x,zz-z)/.16))
    for i in range(n):
        t=i/n;loop.append((x+(xx-x)*t,z+(zz-z)*t))
noise=[rng.uniform(.0,.022) for _ in loop]
# Rings: footing, recessed foot, sloping body, overhanging lip, hollow inner wall.
rings=[(.87,.0),(.90,.035),(.91,.09),(.874,.12),(.88,.17),(.978,.47),(1.0,.477),(1.006,.524),(.997,.552),(.87,.55),(.855,.509),(.837,.24)]
for rid,(scale,h) in enumerate(rings):
    distance=0
    for k,(x,z) in enumerate(loop):
        if k:distance+=math.dist(loop[k],loop[k-1])
        wear=noise[k]*(1.1 if rid in (7,8,9) else .3)
        p.append((x*(scale-wear*.3),h-wear,z*(scale-wear*.3)))
        g=.65+.20*math.sin(.75*x+1.4*z)+.12*math.sin(x*6+z*3.8)
        c.append((g,.58+.33*min(h*2,1),1,1))
        uv.append((distance*.5,h*.65+scale))
        if rid:
            a=(rid-1)*len(loop)+k;b=(rid-1)*len(loop)+(k+1)%len(loop)
            tr.extend([(a,a+len(loop),b),(b,a+len(loop),b+len(loop))])
mesh("CarvedTrough",p,tr,uv,c)
