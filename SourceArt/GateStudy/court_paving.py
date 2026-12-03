"""Derive a softer inlet and a continuous slate approach from the rain-road source."""
from pathlib import Path

import numpy as np

from build import mesh
from sphere_support import build as build_support
import json
import struct

ROOT = Path(__file__).resolve().parent


def read_surface(path):
    raw = path.read_bytes()
    length = struct.unpack_from("<I", raw, 12)[0]
    gltf = json.loads(raw[20:20 + length])
    part = gltf["meshes"][0]["primitives"][0]

    def stream(accessor, width, kind):
        spec = gltf["accessors"][accessor]
        view = gltf["bufferViews"][spec["bufferView"]]
        start = 28 + length + view.get("byteOffset", 0) + spec.get("byteOffset", 0)
        return np.ndarray((spec["count"], width), dtype=kind, buffer=raw, offset=start,
                          strides=(view.get("byteStride", width * 4), 4)).copy()

    attrs = part["attributes"]
    return (
        stream(attrs["POSITION"], 3, "<f4"), stream(part["indices"], 1, "<u4").reshape(-1, 3),
        stream(attrs["TEXCOORD_0"], 2, "<f4"), stream(attrs["COLOR_0"], 4, "<f4")
    )


def make_court():
    stone, triangles, uv, colors = read_surface(ROOT / "BalancedFlagstones.glb")
    lateral, height, length = stone.T
    # Flatten the artificial humps at each end of the worn lane. The right-hand
    # water channel starts beyond this feather, so its sill and water stay in place.
    width = np.clip((.59 - abs(lateral)) / .29, 0, 1)
    width = width * width * (3 - 2 * width)
    lip = .032 * np.exp(-((2.42 - abs(length) - .39) / .16) ** 2)
    top = height > -.014
    height[top] -= (.90 * width * lip)[top]
    road = ROOT / "CourtRunnelSlate.glb"
    mesh("CourtRunnelSlate", stone, triangles, uv, colors, destination=road)
    build_support(road, ROOT / "CourtRunnelSupport.glb", radius_cm=32.)

    # The final course continues from X 1713 to 2577 cm when placed at X 2145
    # and rotated +90 degrees. Retain metre-scale texture coordinates.
    landing, faces, uv, rgba = read_surface(ROOT / "DryCourse.glb")
    lx, ly, lz = landing.T
    lz *= 1.785
    ly *= .25
    ly += .005 + .003 * (1.0 - np.clip(abs(lx) / 3.55, 0, 1))
    uv[:, 1] += lz * .30
    mesh("CourtGateApproach", landing, faces, uv, rgba, destination=ROOT / "CourtGateApproach.glb")


if __name__ == "__main__":
    make_court()
