"""Bake the west trough's moss geometry into a shared ground and stone mask."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from court_paving import read_surface
from courtyard_apron_water import stone_grid


ART = Path(__file__).resolve().parent
SIZE = (512, 192)
X_BOUNDS = (13.80, 24.80)
Y_BOUNDS = (-4.56, -1.26)


def centers(bounds, count):
    low, high = bounds
    return low + (np.arange(count) + .5) * (high - low) / count


def build():
    width, height = SIZE
    x, y = centers(X_BOUNDS, width), centers(Y_BOUNDS, height)
    points, faces, _, _ = read_surface(ART / 'CourtyardWestMossColonies.glb')
    # stone_grid returns one row per lateral sample, so U follows courtyard
    # X and V follows courtyard Y.
    height_samples = stone_grid(points, faces, x - 15.50, y)
    occupied = Image.fromarray(np.isfinite(height_samples).astype(np.uint8) * 255)
    close = occupied.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.25))
    spread = occupied.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(4.5))
    x_grid, y_grid = np.meshgrid(x, y)
    breakup = .73 + .15 * np.sin(x_grid * 51. + y_grid * 72.) + .12 * np.cos(x_grid * 93. - y_grid * 31.)
    with Image.open(ART / 'Botany/rock_moss_set_01/textures/rock_moss_set_01_diff_1k.jpg') as scan:
        grain = np.asarray(scan.convert('L').resize(SIZE, Image.Resampling.LANCZOS), dtype=float) / 255.
    moss = np.asarray(close, dtype=float) * breakup
    damp = np.asarray(spread, dtype=float) * (.63 + .37 * breakup)
    channels = np.dstack((moss, damp, grain * 255.))
    Image.fromarray(np.rint(channels).astype(np.uint8)).save(ART / 'CourtyardWestContactMask.png')


if __name__ == '__main__':
    build()
