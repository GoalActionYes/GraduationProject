"""Model the low bamboo sprays that lean over the right-hand apron."""
from math import cos, pi, sin
from pathlib import Path
from random import Random

import numpy as np

from build import mesh


ROOT = Path(__file__).resolve().parent
rng = Random(402)
points, faces, colors = [], [], []


def push(p, tint):
    points.append(p)
    colors.append((*tint, 1.))
    return len(points) - 1


def stem(path, radius, tone):
    lines = []
    for i, p in enumerate(path):
        vector = path[min(len(path) - 1, i + 1)] - path[max(0, i - 1)]
        vector /= max(1e-6, np.linalg.norm(vector))
        side = np.cross(vector, [0, 0, 1])
        side /= max(1e-6, np.linalg.norm(side))
        cross = np.cross(vector, side)
        size = radius * (1. - .66 * i / (len(path) - 1))
        lines.append([push(p + size * (side * cos(j * pi / 3) + cross * sin(j * pi / 3)), tone)
                      for j in range(6)])
    for a, b in zip(lines, lines[1:]):
        for j in range(6):
            k = (j + 1) % 6
            faces.extend(((a[j], a[k], b[k]), (a[j], b[k], b[j])))


def blade(root, direction, length, pitch):
    unit = np.asarray(direction)
    unit /= max(1e-6, np.linalg.norm(unit))
    side = np.cross(unit, [0, 1., 0])
    side /= max(1e-6, np.linalg.norm(side))
    tint = np.array((.08, .19, .061)) * rng.uniform(.66, 1.13)
    tip = root + unit * length + np.array((0., -length * pitch, 0.))
    centre = (root + tip) * .5 + np.array((0., .025, 0.))
    width = length * rng.uniform(.097, .15)
    indices = [push(root, tint*.84), push(centre - side*width, tint*.88),
               push(tip, tint*.88), push(centre + side*width, tint),
               push(centre + np.array((0., .012, 0.)), tint*1.10)]
    for i in range(4):
        faces.append((indices[i], indices[(i + 1) % 4], indices[4]))


def plant(x, lateral, height, lean):
    def main_at(t):
        return np.array((x + .21*t*t, height*t, lateral - lean*t*t))
    for j in range(7):
        start, stop = j/7, (j+1)/7
        stem([main_at(start), main_at(stop)], .017 * (1-.62*start), (.073,.123,.047))
        joint = main_at(stop)
        stem([joint - np.array((0., .013, 0.)), joint], .020 * (1-.62*start), (.11,.15,.068))
    # Street-facing sprays descend toward the low side of each stem.
    for i, fraction in enumerate((.39,.49,.68,.79,.91)):
        root = main_at(fraction)
        lateral_tip = rng.uniform(.44,.82)*(1.1-.30*fraction)
        end = root + np.array((rng.uniform(-.47,.30), .11, -lateral_tip))
        stem([root, root*.46+end*.54+np.array((0,.06,0)), end], .0065, (.07,.115,.046))
        for j, q in enumerate((.38,.57,.73,.9)):
            start = root*(1-q)+end*q
            d = np.array(((-1.)**j*.51, .06, -.63))
            twig = d * rng.uniform(.22,.34)
            stem([start, start+twig], .003, (.073,.12,.046))
            for n in range(5):
                axis = d + np.array(((-1)**n*.49, rng.uniform(-.09,.2), rng.uniform(-.26,.03)))
                blade(start+twig*(.25+.17*n), axis, rng.uniform(.14,.25), rng.uniform(.18,.54))


def main():
    for x,y,h,lean in [(0.,.03,2.32,.37),(.34,.13,2.44,.52),(.55,.20,2.81,.52),
                       (1.42,.03,2.69,.53),(1.64,.14,2.49,.34),(2.17,.24,3.09,.51)]:
        plant(x,y,h,lean)
    mesh("CourtyardApronBamboo",points,faces,colors=colors)
    print(f"{len(faces)} faces")


if __name__=='__main__':
    main()
