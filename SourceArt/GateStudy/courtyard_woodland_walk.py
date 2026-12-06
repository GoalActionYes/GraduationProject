"""Model the wet stone walk and its transition into the woodland floor."""
from math import cos, radians, sin
from random import Random

from courtyard_target import ROOT, Surface
from settled_litter import surface_lookup


PATH_ORIGIN_X = 25.80
LENGTH = 26.2
TAIL_END = 29.6
BANK_ORIGIN_X = 43.70
BANK_YAW = radians(2.)
BANK_LATERAL_SCALE = 1.15
SECTIONS = tuple(LENGTH * i / 115 for i in range(116))
TAIL_START = SECTIONS[104]
STONE_ENDS = (24.76, 26.20, 25.48)
far_bank = surface_lookup(ROOT / "CourtyardWoodlandBank.glb")


def smooth(t):
    t = max(0., min(1., t))
    return t * t * (3. - 2. * t)


def center(distance):
    turn = min(distance, LENGTH)
    bend = .06 * sin(turn * .45) + .69 * max(0., (turn - 16.) / (LENGTH - 16.)) ** 2
    return bend + .24 * smooth((distance - LENGTH) / (TAIL_END - LENGTH))


def bank_coords(distance, lateral):
    along = PATH_ORIGIN_X + distance - BANK_ORIGIN_X
    return (along * cos(BANK_YAW) + lateral * sin(BANK_YAW),
            (lateral * cos(BANK_YAW) - along * sin(BANK_YAW)) / BANK_LATERAL_SCALE)


def bank_height(distance, lateral):
    height = far_bank(*bank_coords(distance, lateral))
    if height is None:
        raise ValueError(f"Path tail falls outside the far terrain at {(distance, lateral)}")
    return height

def grade(distance):
    # Match the flat gate sill, then rise slightly above the existing forest floor.
    t = min(1., distance / 3.6)
    original = .006 + (.077 + .014 * sin(distance * .77)) * t * t * (3. - 2. * t)
    blend = smooth((distance - TAIL_START) / (TAIL_END - TAIL_START))
    if blend == 0.:
        return original
    bank_top = bank_height(distance, center(distance))
    return original * (1. - blend) + (bank_top + .016) * blend


def point(distance, sideways, offset=0.):
    return center(distance) + sideways, grade(distance) + offset, -distance


def build_stone():
    rng = Random(65813)
    stone = Surface()
    r = 0.
    while r < LENGTH:
        end = min(LENGTH, r + rng.uniform(.45, .81))
        half_width = 1.09 - .15 * r / LENGTH + .06 * sin(r * 1.6)
        half_width -= .24 * smooth((r - TAIL_START) / (LENGTH - TAIL_START))
        seams = (-half_width, -.39 + rng.uniform(-.21, .17),
                 .42 + rng.uniform(-.22, .19), half_width)
        for left, right, last in zip(seams, seams[1:], STONE_ENDS):
            chamfer = rng.uniform(.025, .070)
            near, far = r + .006, min(end, last) - .006
            l, h = left + .008, right - .008
            uv_x, uv_y = rng.random(), rng.random()
            tint = (rng.uniform(.77, .97), rng.uniform(.40, .75), .85, 1.)
            relief = [rng.uniform(-.002, .003) for _ in range(8)]
            if far - near < .18:
                continue

            settle = .009 * smooth((r - TAIL_START) / (LENGTH - TAIL_START))
            outline = [(near, l + chamfer), (near, h - chamfer), (near + chamfer, h),
                       (far - chamfer, h), (far, h - chamfer), (far, l + chamfer),
                       (far - chamfer, l), (near + chamfer, l)]
            crown = [point(d, s, lift - settle) for (d, s), lift in zip(outline, relief)]
            rim = [point(d, s, -.026 - settle) for d, s in outline]
            uv = [(uv_x + s * .68, uv_y + d * .68) for d, s in outline]
            stone.face(crown, uv, tint)
            for i, following in enumerate((*range(1, len(crown)), 0)):
                stone.face([rim[i], rim[following], crown[following], crown[i]],
                           [uv[i], uv[following],
                            (uv[following][0], uv[following][1] + .023), (uv[i][0], uv[i][1] + .023)], tint)
        r = end
    stone.export("CourtyardWoodlandWalk")


def width(distance):
    return 1.04 - .13 * distance / LENGTH


def build_bed():
    bed = Surface()
    for start, end in zip(SECTIONS[:104], SECTIONS[1:105]):
        half_width = width(start)
        bed.face([point(start, -half_width, -.012), point(start, half_width, -.012),
                  point(end, half_width, -.012), point(end, -half_width, -.012)],
                 [(0., start), (1.3, start), (1.3, end), (0., end)], (.39, .3, .68, 1.))
    bed.export("CourtyardWoodlandWalkBed")


def tail_edge(distance):
    return width(SECTIONS[103]) + .69 * smooth((distance - TAIL_START) / 1.15) - .57 * smooth((distance - 27.2) / 2.4)


def tail_point(distance, lateral):
    half_width = tail_edge(distance)
    sideways = half_width * lateral
    surface = grade(distance) - .012
    side_slope = smooth((abs(lateral) - .56) / .44) * smooth((distance - TAIL_START) / .93)
    native = bank_height(distance, center(distance) + sideways)
    merge_end = smooth((distance - 27.5) / (TAIL_END - 27.5))
    surface += (native + .004 - surface) * merge_end
    height = surface + (native - .004 - surface) * side_slope
    return center(distance) + sideways, height, -distance


def build_tail():
    loam = Surface()
    length_segments = 64
    across = (-1., -.92, -.84, -.75, -.63, -.49, -.29, 0., .29, .49, .63, .75, .84, .92, 1.)
    for i in range(length_segments):
        start = TAIL_START + (TAIL_END - TAIL_START) * i / length_segments
        end = TAIL_START + (TAIL_END - TAIL_START) * (i + 1) / length_segments
        for left, right in zip(across, across[1:]):
            points = [tail_point(start, left), tail_point(start, right),
                      tail_point(end, right), tail_point(end, left)]
            coords = [bank_coords(-z, x) for x, _, z in points]
            uv = [(x * .69, y * .69) for x, y in coords]
            loam.face(points, uv, (.78, .65, .61, 1.))
    loam.export("CourtyardWoodlandPathLoam")


if __name__ == "__main__":
    build_stone()
    build_bed()
    build_tail()
