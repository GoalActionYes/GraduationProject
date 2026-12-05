"""Model the continuous wet stone walk visible through the moon gate."""
from math import sin
from random import Random

from courtyard_target import Surface


LENGTH = 26.2


def center(distance):
    return .06 * sin(distance * .45) + .69 * max(0., (distance - 16.) / (LENGTH - 16.)) ** 2


def grade(distance):
    # Match the flat gate sill, then rise slightly above the existing forest floor.
    t = min(1., distance / 3.6)
    return .006 + (.077 + .014 * sin(distance * .77)) * t * t * (3. - 2. * t)


def point(distance, sideways, offset=0.):
    return center(distance) + sideways, grade(distance) + offset, -distance


def build():
    rng = Random(65813)
    stone, bed = Surface(), Surface()
    r = 0.
    while r < LENGTH:
        end = min(LENGTH, r + rng.uniform(.45, .81))
        half_width = 1.09 - .15 * r / LENGTH + .06 * sin(r * 1.6)
        seams = (-half_width, -.39 + rng.uniform(-.21, .17),
                 .42 + rng.uniform(-.22, .19), half_width)
        for left, right in zip(seams, seams[1:]):
            chamfer = rng.uniform(.025, .070)
            near, far = r + .006, end - .006
            l, h = left + .008, right - .008
            outline = [(near, l + chamfer), (near, h - chamfer), (near + chamfer, h),
                       (far - chamfer, h), (far, h - chamfer), (far, l + chamfer),
                       (far - chamfer, l), (near + chamfer, l)]
            uv_x, uv_y = rng.random(), rng.random()
            tint = (rng.uniform(.77, .97), rng.uniform(.40, .75), .85, 1.)
            crown = [point(d, s, rng.uniform(-.002, .003)) for d, s in outline]
            rim = [point(d, s, -.026) for d, s in outline]
            uv = [(uv_x + s * .68, uv_y + d * .68) for d, s in outline]
            stone.face(crown, uv, tint)
            for i, following in enumerate((*range(1, len(crown)), 0)):
                stone.face([rim[i], rim[following], crown[following], crown[i]],
                           [uv[i], uv[following],
                            (uv[following][0], uv[following][1] + .023),
                            (uv[i][0], uv[i][1] + .023)], tint)
        r = end

    # A continuous narrow bed catches the sphere across joints and under the pavers.
    sections = [LENGTH * i / 115 for i in range(116)]
    for start, end in zip(sections, sections[1:]):
        width = 1.04 - .13 * start / LENGTH
        bed.face([point(start, -width, -.012), point(start, width, -.012),
                  point(end, width, -.012), point(end, -width, -.012)],
                 [(0., start), (1.3, start), (1.3, end), (0., end)], (.39, .3, .68, 1.))
    stone.export("CourtyardWoodlandWalk")
    bed.export("CourtyardWoodlandWalkBed")


if __name__ == "__main__":
    build()
