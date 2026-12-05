"""Scatter small moss collars at the heel of the right stone trough."""
from math import cos, sin, radians
from pathlib import Path
from random import Random

from courtyard_apron_basins import MESH_ORIGIN_X
from courtyard_target import Surface
from courtyard_trough_aging import pad
from settled_litter import surface_lookup

ART = Path(__file__).resolve().parent
PAVING = ART / 'CourtyardWornPaving.glb'

def build():
    stone = surface_lookup(PAVING)
    rng = Random(226035)
    moss = Surface()
    pivot_x, pivot_y = 22.60, 3.50
    turn = radians(-5.)
    started = 0

    def ground(x, y):
        return stone(y, MESH_ORIGIN_X-x)

    # Keep pads against the front of the stone foot, outside the playing line.
    for start, end, count in ((-.48,-.29,9),(-.20,.07,12),(.23,.41,8),(.51,.56,5)):
        for _ in range(count):
            u = rng.uniform(start,end)
            v = rng.uniform(-1.158,-1.125)
            x = pivot_x+cos(turn)*u-sin(turn)*v
            y = pivot_y+sin(turn)*u+cos(turn)*v
            if ground(x,y) is None:
                continue
            pad(moss,rng,ground,x,y,rng.uniform(.016,.044))
            started += 1
    if started < 10:
        raise RuntimeError('The new moss bed no longer meets the flagstones.')
    moss.export('CourtyardEastTroughFootMoss')


if __name__ == '__main__':
    build()
