"""Generate a seamless glaze study for the moon-gate ball.

R is underglaze brush pigment, G is glaze thickness, B is fine craze/iron detail.
A three-dimensional pattern sampled on a sphere keeps the U seam and poles closed.
"""
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent
W, H = 2048, 1024

def noise(p, frequency, seed):
    # Seeded trilinearly interpolated lattice. Index wrapping is periodic in 3D.
    lattice = np.random.default_rng(seed).random((48, 48, 48), dtype=np.float32)
    q = p * frequency + 12.24
    integer = np.floor(q).astype(np.int32)
    t = q-integer
    t *= t*(3-2*t)
    out = np.zeros(q.shape[:-1], np.float32)
    for x in range(2):
        for y in range(2):
            for z in range(2):
                w=(t[...,0] if x else 1-t[...,0])*(t[...,1] if y else 1-t[...,1])*(t[...,2] if z else 1-t[...,2])
                out += w*lattice[(integer[...,0]+x)%48,(integer[...,1]+y)%48,(integer[...,2]+z)%48]
    return out

def ramp(a,b,x):
    u=np.clip((x-a)/(b-a),0,1)
    return u*u*(3-2*u)

def build():
    rng=np.random.default_rng(3582)
    # Evenly distributed seed points with small shifts produce irregular crazing.
    n=320
    zz=1-2*(np.arange(n)+.5)/n
    az=np.arange(n)*2.39996323
    centers=np.stack([np.cos(az)*np.sqrt(1-zz*zz),np.sin(az)*np.sqrt(1-zz*zz),zz],axis=-1)
    centers+=rng.normal(0,.033,centers.shape)
    centers=(centers/np.linalg.norm(centers,axis=1,keepdims=True)).astype(np.float32)
    result=np.zeros((H,W,3),np.uint8)
    lon=2*np.pi*((np.arange(W)+.5)/W-.5)
    for row in range(0,H,16):
        lat=np.pi*((np.arange(row,row+16)+.5)/H-.5)
        p=np.stack(np.broadcast_arrays(np.cos(lat)[:,None]*np.cos(lon),np.cos(lat)[:,None]*np.sin(lon),np.sin(lat)[:,None]),axis=-1).astype(np.float32)
        fine=noise(p,37,14)
        glaze=.65*noise(p,3.6,11)+.25*noise(p,11,12)+.1*fine
        warped=p+.026*np.stack([noise(p,12,i)-.5 for i in (22,23,24)],axis=-1)
        scores=warped.reshape(-1,3)@centers.T
        pair=np.partition(scores,-2,axis=1)[:,-2:]
        diff=(pair[:,1]-pair[:,0]).reshape(16,W)
        crack=(1-ramp(.00005,.00054,diff))*(.2+.8*ramp(.35,.72,glaze))
        iron=ramp(.80,.94,noise(p,115,31))*ramp(.47,.7,glaze)
        angle=np.broadcast_to(lon,(16,W))
        height=np.broadcast_to(lat[:,None],(16,W))
        sweep=.095+.20*np.sin(angle-.47)+.028*np.sin(3*angle+.4)
        body=ramp(-2.65,-2.26,angle)*(1-ramp(.85,1.39,angle))
        thickness=.018*(.24+.76*body)*(.7+.30*np.sin(2.8*angle+.5))+.004
        dist=(height-sweep)/thickness
        mark=(1-ramp(.56,1.12,abs(dist+.20*(fine-.5))))*body
        mark*=.5+.48*noise(p,17,37)
        # A shorter second pass of the wet brush records the hand lifting away.
        echo=(1-ramp(.002,.008,abs(height-sweep-.048-.007*np.sin(angle*4))))*ramp(-1.34,-1.12,angle)*(1-ramp(.10,.50,angle))
        result[row:row+16]=np.uint8(np.clip(np.stack([mark+.41*echo,glaze,crack+.6*iron],axis=-1),0,1)*255+.5)
    Image.fromarray(result).save(OUT/'GlazeMasks.png',optimize=True)

if __name__=='__main__':
    build()
