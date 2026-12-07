"""Extract the medium-scale chipped relief from the courtyard's stone height scan."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def build(directory):
    size = (512, 512)
    with Image.open(directory / 'StoneHeight.png') as source:
        height = np.asarray(source.convert('L').resize(size, Image.Resampling.LANCZOS))
    border = 32
    padded = Image.fromarray(np.pad(height, border, mode='wrap'))

    def blurred(radius):
        filtered = padded.filter(ImageFilter.GaussianBlur(radius))
        return np.asarray(filtered, dtype=np.float32)[border:-border, border:-border]

    relief = blurred(.8) - blurred(8.)
    dx = np.roll(relief, -1, axis=1) - np.roll(relief, 1, axis=1)
    dy = np.roll(relief, -1, axis=0) - np.roll(relief, 1, axis=0)
    packed = np.stack((128. + 6.9 * dx, 128. + 6.9 * dy, 128. + 2.6 * relief), axis=-1)
    Image.fromarray(np.clip(np.rint(packed), 0., 255.).astype(np.uint8)).save(
        directory / 'CourtyardSlateCleavage.png'
    )


if __name__ == '__main__':
    build(Path(__file__).resolve().parent)
