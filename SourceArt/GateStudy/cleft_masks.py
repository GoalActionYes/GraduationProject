"""Extract medium-scale fracture relief from the flagstone height scan.

The existing UVs cover approximately 1.49 metres per texture repeat.
R/G encode two signed slope components, B marks recesses and A the plate lips.
"""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent

def gaussian(field, radius):
    h, w = field.shape
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.rfftfreq(w)[None, :]
    transfer = np.exp(-2 * np.pi**2 * radius**2 * (fx**2 + fy**2))
    return np.fft.irfft2(np.fft.rfft2(field) * transfer, s=(h, w))

def build():
    source = Image.open(ROOT / 'StoneHeight.png').convert('F')
    height = np.asarray(source.resize((1024, 1024), Image.Resampling.BOX), dtype=float)
    low, high = np.percentile(height, [2, 98])
    height = (height - low) / max(high - low, 1e-8)
    # Subtract broad relief already represented by the mesh.
    plate = gaussian(height, 2.0) - gaussian(height, 17.0)
    dx = (np.roll(plate, -1, axis=1) - np.roll(plate, 1, axis=1)) * 0.5
    dy = (np.roll(plate, -1, axis=0) - np.roll(plate, 1, axis=0)) * 0.5
    grade = np.percentile(np.hypot(dx, dy), 98)
    span = np.percentile(np.abs(plate), 95)
    hollow = np.clip((-plate / span - .10) / 1.3, 0, 1)
    lip = np.clip((plate / span - .24) / 1.2, 0, 1)
    channels = np.stack([.5 - .42 * dx / grade, .5 + .42 * dy / grade, hollow, lip], axis=-1)
    packed = np.rint(255 * np.clip(channels, 0, 1)).astype('uint8')
    Image.fromarray(packed).save(ROOT / 'SlateCleftMasks.png')

if __name__ == '__main__':
    build()
