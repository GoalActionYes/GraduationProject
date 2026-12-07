"""Bake penumbra on the courtyard stone from the modelled gate-side bamboo."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from court_paving import read_surface


ROOT = Path(__file__).resolve().parent
# World metres. Image row and column increase with world Y and X.
BOUNDS = (17.4, 27.4, -2.55, 2.55)
RESOLUTION = (1024, 512)
SURFACE_Z = .025
GATE_WIDTH_SCALE = 1.42
# Match the positions, aims and aperture sizes in L_RainGardenTarget.
SOURCES = (
    ((30.90, .77, 2.43), (19.60, 1.25, 0.), (1.20, .62)),
    ((30.00, -.97, 2.08), (19.30, -1.30, 0.), (1.42, .92)),
)
FOLIAGE = (
    ("CourtyardGateSideCulms", 1.38),
    ("CourtyardGateSideSprays", 1.38),
    ("CourtyardGateLightSprayTwigs", 1.),
    ("CourtyardGateLightSprayLeaves", 1.),
)


def points_on_ground(vertices, light):
    travel = (light[2] - SURFACE_Z) / (light[2] - vertices[:, 2])
    hit = light[:2] + travel[:, None] * (vertices[:, :2] - light[:2])
    offset = np.array((BOUNDS[0], BOUNDS[2]))
    span = np.array((BOUNDS[1] - BOUNDS[0], BOUNDS[3] - BOUNDS[2]))
    return (hit - offset) * np.array(RESOLUTION) / span


def foliage_meshes(gate_width_scale):
    for name, lateral_scale in FOLIAGE:
        pos, faces, _, _ = read_surface(ROOT / (name + ".glb"))
        pos = pos[:, [0, 2, 1]] * (1., lateral_scale * gate_width_scale, 1.) + (27., 0., 0.)
        yield pos, faces


def shadow_from_source(origin, aim, dimensions, meshes):
    samples = np.zeros(RESOLUTION[::-1], dtype=np.float32)
    emitter_center = np.asarray(origin)
    forward = np.asarray(aim) - emitter_center
    forward /= np.linalg.norm(forward)
    right = np.cross((0., 0., 1.), forward)
    right /= np.linalg.norm(right)
    up = np.cross(forward, right)
    offsets = (-.40, -.20, 0., .20, .40)
    for across in offsets:
        for vertical in offsets:
            light = emitter_center + across * dimensions[0] * right + vertical * dimensions[1] * up
            image = Image.new("L", RESOLUTION)
            draw = ImageDraw.Draw(image)
            for vertices, faces in meshes:
                valid = ((vertices[:, 2] > SURFACE_Z + .01)
                         & (vertices[:, 2] < light[2] - .055)
                         & (vertices[:, 0] < light[0] - .01))
                faces = faces[np.all(valid[faces], axis=1)]
                pixel = np.zeros((len(vertices), 2))
                pixel[valid] = points_on_ground(vertices[valid], light)
                for face in faces:
                    polygon = pixel[face]
                    lo, hi = polygon.min(axis=0), polygon.max(axis=0)
                    if np.all(hi >= 0.) and np.all(lo < RESOLUTION):
                        draw.polygon([tuple(p) for p in polygon], fill=255)
            samples += np.asarray(image, dtype=np.float32) / (255. * len(offsets)**2)
    return samples


def soften(mask):
    pixels = Image.fromarray(np.rint(np.clip(mask, 0., 1.) * 255.).astype(np.uint8))
    return np.asarray(pixels.filter(ImageFilter.GaussianBlur(1.45)))


def oblique_canopy(meshes):
    """Cast the west bamboo through a high, oblique opening in the canopy."""
    image = Image.new("L", RESOLUTION)
    draw = ImageDraw.Draw(image)
    origin = np.array((BOUNDS[0], BOUNDS[2]))
    scale = np.array(RESOLUTION) / (BOUNDS[1] - BOUNDS[0], BOUNDS[3] - BOUNDS[2])
    for vertices, faces in meshes:
        west = (vertices[:, 1] < -.16) & (vertices[:, 2] > SURFACE_Z)
        hit = vertices[:, :2] + (vertices[:, 2:3] - SURFACE_Z) * (-2.43, 1.41)
        pixels = (hit - origin) * scale
        for polygon in pixels[faces[np.all(west[faces], axis=1)]]:
            if np.all(polygon.max(axis=0) >= 0.) and np.all(polygon.min(axis=0) < RESOLUTION):
                draw.polygon([tuple(p) for p in polygon], fill=255)
    return np.asarray(image.filter(ImageFilter.GaussianBlur(2.45)))


def build(gate_width_scale=GATE_WIDTH_SCALE):
    meshes = tuple(foliage_meshes(gate_width_scale))
    primary, secondary = (
        shadow_from_source(origin, aim, dimensions, meshes)
        for origin, aim, dimensions in SOURCES
    )
    image = np.stack((soften(primary), soften(secondary), oblique_canopy(meshes)), axis=-1)
    Image.fromarray(image).save(ROOT / "CourtyardGateLeafShadow.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gate-width-scale", type=float, default=GATE_WIDTH_SCALE)
    args = parser.parse_args()
    if not np.isfinite(args.gate_width_scale) or args.gate_width_scale <= 0.:
        parser.error("--gate-width-scale must be positive and finite")
    build(args.gate_width_scale)
