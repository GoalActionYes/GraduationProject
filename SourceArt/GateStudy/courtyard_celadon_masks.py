"""Bake seamless celadon glaze variations for the target map's rolling sphere.

R is a small kiln stain, G is the mottled glaze body, and B is the strength of
the two crack scales. All fields are sampled in sphere coordinates.
"""
from pathlib import Path

import numpy as np
from PIL import Image

from glaze_masks import noise, ramp


ROOT = Path(__file__).resolve().parent
W, H = 2048, 1024


def seeds(count, seed, jitter):
    rng = np.random.default_rng(seed)
    index = np.arange(count)
    z = 1. - 2.*(index+.5)/count
    radius = np.sqrt(1.-z*z)
    theta = index*2.39996323
    points = np.stack((radius*np.cos(theta),radius*np.sin(theta),z),axis=-1)
    points += rng.normal(0.,jitter,points.shape)
    return (points/np.linalg.norm(points,axis=-1,keepdims=True)).astype(np.float32)


def nearest_gap(samples, sites):
    closeness = samples.reshape((-1,3)) @ sites.T
    nearest = np.partition(closeness,-2,axis=1)[:,-2:]
    return (nearest[:,1]-nearest[:,0]).reshape(samples.shape[:-1])


def build():
    broad_sites = seeds(117,85327,.042)
    fine_sites = seeds(360,38421,.028)
    result = np.empty((H,W,3),np.uint8)
    lon = 2.*np.pi*((np.arange(W)+.5)/W-.5)
    for start in range(0,H,16):
        lat = np.pi*((np.arange(start,start+16)+.5)/H-.5)
        c = np.cos(lat)[:,None]
        samples = np.stack(np.broadcast_arrays(c*np.cos(lon),c*np.sin(lon),np.sin(lat)[:,None]),axis=-1)
        samples = samples.astype(np.float32)
        broad = noise(samples,3.1,20)
        grain = noise(samples,29.,83)
        glaze = .61*broad+.27*noise(samples,9.7,37)+.12*grain
        twist = np.stack([noise(samples,7.9,i)-.5 for i in (21,36,48)],axis=-1)
        warped = samples+.061*twist
        primary = 1.-ramp(.00038,.0047,nearest_gap(warped,broad_sites))
        fine = 1.-ramp(.00018,.0018,nearest_gap(warped,fine_sites))
        crack = np.maximum(primary*(.55+.45*noise(samples,12.,53)), fine*.24)
        stain = np.zeros_like(glaze)
        for spot in ((.9,.15,.38),(-.40,.85,-.32),(-.53,-.68,.42)):
            axis = np.asarray(spot,dtype=np.float32)
            axis /= np.linalg.norm(axis)
            localized = ramp(.940,.999,warped@axis)
            stain = np.maximum(stain, localized*(.20+.65*grain))
        channels = np.stack((stain,glaze,crack),axis=-1)
        result[start:start+16] = np.uint8(np.clip(255.*channels+.5,0.,255.))
    Image.fromarray(result).save(ROOT/"CourtyardCeladonMasks.png",optimize=True)


if __name__ == "__main__":
    build()
