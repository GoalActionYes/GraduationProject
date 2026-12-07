"""Pack the existing rock scan's fine normals and albedo detail into linear RGB."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def build(directory):
    resolution = (1024, 1024)
    normal = Image.open(directory / 'StoneGrain.jpg').convert('RGB').resize(resolution, Image.Resampling.LANCZOS)
    color = Image.open(directory / 'StoneAlbedo.jpg').convert('L').resize(resolution, Image.Resampling.LANCZOS)
    xy = np.asarray(normal, dtype=np.float32)[:, :, :2]
    xy = xy - np.median(xy, axis=(0, 1)) + 128.

    # Keep the existing scan grain but remove broad color changes across a slab.
    lum = np.asarray(color, dtype=np.float32)
    neighborhood = np.pad(lum, 24, mode='wrap').astype(np.uint8)
    blurred = np.asarray(Image.fromarray(neighborhood).filter(ImageFilter.GaussianBlur(6.)), dtype=np.float32)
    detail = lum - blurred[24:-24, 24:-24]
    packed = np.dstack((xy, 128. + 4.5 * detail))
    result = Image.fromarray(np.rint(np.clip(packed, 0., 255.)).astype(np.uint8))
    result.save(directory / 'CourtyardSlateMineralRelief.png')


if __name__ == '__main__':
    build(Path(__file__).resolve().parent)
