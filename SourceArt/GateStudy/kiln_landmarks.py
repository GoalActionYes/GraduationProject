"""Paint a short split underglaze stroke onto the far side of the existing ball."""
from pathlib import Path
import math
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent

def taper(lo, hi, x):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)

def stroke(x, y, angle, length, width, bow):
    # Tangent-plane brush coordinates keep the stroke continuous across the UV seam.
    ca, sa = math.cos(angle), math.sin(angle)
    along, across = (x * ca + y * sa) / length, -x * sa + y * ca
    bend = bow * (1 - along * along)
    radius = width * np.maximum(0, 1 - along**2)**.72 * (.83 + .17 * along)
    return (1 - taper(.50, 1., abs(across - bend) / np.maximum(1e-5, radius))) * (abs(along) < 1)

def build():
    base = np.asarray(Image.open(ROOT / 'GlazeMasks.png').convert('RGB')).copy()
    h, w = base.shape[:2]
    lon = 2*np.pi*((np.arange(w)+.5)/w-.5)
    l0, b0 = 2.49, -.30
    n = np.array([np.cos(b0)*np.cos(l0),np.cos(b0)*np.sin(l0),np.sin(b0)])
    east = np.array([-np.sin(l0),np.cos(l0),0.])
    up = np.cross(n,east)
    for row in range(0,h,32):
        lat = np.pi*((np.arange(row,min(row+32,h))+.5)/h-.5)
        unit = np.stack(np.broadcast_arrays(np.cos(lat)[:,None]*np.cos(lon),np.cos(lat)[:,None]*np.sin(lon),np.sin(lat)[:,None]),axis=-1)
        facing = unit@n
        x, y = unit@east, unit@up
        long = stroke(x,y,.38,.32,.027,-.043)
        short = stroke(x+.105,y-.042,.69,.165,.012,-.017)
        mask = np.maximum(long,short*.70) * np.clip(facing*4,0,1)
        gl = base[row:row+len(lat),:,1].astype(float)/255
        mask *= (.50+.42*gl) * (.89+.11*np.sin(x*115+y*179))
        base[row:row+len(lat),:,0] = np.maximum(base[row:row+len(lat),:,0],np.rint(mask*255).astype('uint8'))
    Image.fromarray(base).save(ROOT / 'KilnBrushMasks.png',optimize=True)

if __name__ == '__main__':
    build()
