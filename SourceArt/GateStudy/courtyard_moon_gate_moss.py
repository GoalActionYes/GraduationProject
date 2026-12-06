"""Seat small moss colonies at the plaster and paving joint (metres)."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

from courtyard_apron_basins import MESH_ORIGIN_X
from courtyard_target import Surface
from courtyard_trough_aging import moss_tint, pad, patch, point
from settled_litter import surface_lookup


ROOT = Path(__file__).resolve().parent
WALL_FACE = 25.573


def build():
    rng = Random(152729)
    stone = surface_lookup(ROOT / 'CourtyardWornPaving.glb')
    moss = Surface()

    def floor(x, y):
        return stone(y, MESH_ORIGIN_X - x)

    for start, end, count in ((-3.91, -3.52, 24), (-3.15, -2.58, 39),
                              (-2.33, -1.72, 43), (1.73, 2.06, 25),
                              (2.25, 2.74, 36), (3.03, 3.25, 13)):
        for _ in range(count):
            y = rng.uniform(start, end)
            x = WALL_FACE - rng.uniform(.02, .15)
            ground = floor(x, y)
            if ground is None:
                continue
            pad(moss, rng, floor, x, y, rng.uniform(.023, .096))
            z = ground + rng.uniform(.013, .079)
            width = rng.uniform(.016, .083)
            rise = rng.uniform(.013, .045)
            shape = []
            for i in range(9):
                angle = i * tau / 9
                radius = rng.uniform(.72, 1.14)
                shape.append(point(WALL_FACE - .0025, y + width * radius * cos(angle),
                                   max(ground - .004, z + rise * radius * sin(angle))))
            patch(moss, shape, point(WALL_FACE - rng.uniform(.006, .018), y, z), moss_tint(rng))
    assert len(moss.tris) > 400, 'Moon gate moss does not overlap the paving'
    moss.export('CourtyardMoonGateFootMoss')


if __name__ == '__main__':
    build()
