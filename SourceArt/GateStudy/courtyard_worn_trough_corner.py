"""Weather the west trough and its slate fragments over the existing footings."""
import argparse
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_runoff import smooth
from courtyard_left_forecourt import solid
from courtyard_target import Surface


ART = Path(__file__).resolve().parent


def trough(name, gain):
    points, faces, uv, color = read_surface(ART / 'CourtyardLaidWestTrough.glb')
    x, height, y = points.T
    edge = smooth((y + .026) / .038) * smooth((height - .10) / .12)
    scars = np.zeros_like(x)
    for center, width, depth in ((.23, .049, .022), (.71, .053, .013), (1.38, .041, .017),
                                 (2.44, .064, .018), (2.95, .061, .014), (3.19, .045, .024)):
        scars += depth * np.exp(-((x - center) / width) ** 2)
    lime = .0033 * np.sin(57. * x + 23. * height) + .0022 * np.sin(93. * x - 37. * height)
    cap = smooth((height - .478) / .079)
    # Keep the footing seated, and erode the top where runoff crosses the cap.
    y -= gain * edge * (cap * scars + lime)
    height -= gain * edge * cap * scars * .50
    color[:, :3] *= 1. - (gain * edge * cap * scars * 5.)[:, None]
    mesh(name, points, faces, uv, color)


def fracture(name, gain):
    points, faces, uv, color = read_surface(ART / 'CourtyardFracturedSlate.glb')
    x, height, y = points.T
    toe = smooth((y - .20) / .36)
    exposed = smooth((height + .012) / .10)
    break_line = x - .53 - .40 * y + .036 * np.sin(12. * y)
    chipped = np.exp(-(break_line / .057) ** 2)
    band = np.sin(x * 22. + y * 13. + np.sin(12. * y))
    height -= gain * toe * exposed * (.025 + .016 * chipped)
    height += gain * exposed * .0035 * band
    height -= gain * exposed * .034 * (1. - smooth((y + .11) / .78))
    color[:, :3] *= 1. - (gain * .09 * chipped * exposed)[:, None]
    mesh(name, points, faces, uv, color)


def bedding(name, gain):
    points, faces, uv, colors = read_surface(ART / 'CourtyardFracturedSlateSupports.glb')
    surface = Surface()
    surface.pos.extend(points.tolist())
    surface.tris.extend(faces.tolist())
    surface.uv.extend(uv.tolist())
    surface.color.extend(colors.tolist())
    rng = Random(78706)
    for x, y, width, reach, high in (
        (.32, .76, .22, .156, .093),
        (.53, .91, .17, .121, .056),
        (.80, .86, .107, .083, .039),
    ):
        face = ((x - .46 * width, y - .28 * reach), (x - .34 * width, y + .44 * reach),
                (x + .14 * width, y + .54 * reach), (x + .58 * width, y + .19 * reach),
                (x + .38 * width, y - .49 * reach))
        solid(surface, face, -.019, gain * high, .011, rng.uniform(.65, .78), rng, (-.13, .12))
    surface.export(name)


def build(suffix, gain):
    trough('CourtyardWornTroughCorner' + suffix, gain)
    fracture('CourtyardWornTroughSlate' + suffix, gain)
    bedding('CourtyardWornTroughBedding' + suffix, gain)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', action='store_true', help='Export stronger erosion for comparison.')
    build('', 1.)
    if parser.parse_args().trial:
        build('Heavy', 1.50)
