"""Rebuild the shallow rain surface over the existing stone geometry.

Rasterise stone height in the imported mesh's local plane. Heal only narrow
joint gaps before depth-testing the water, so joints stay submerged rather than
cutting holes through the reflection mesh.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from build import mesh
from court_paving import read_surface


ROOT = Path(__file__).resolve().parent
STEP = .022
LEVEL = .0022


def stone_grid(positions, triangles, x_axis, z_axis):
    grid = np.full((len(z_axis), len(x_axis)), np.nan, dtype=np.float32)
    for triangle in positions[triangles]:
        x, height, z = triangle.T
        if max(x) < x_axis[0] or min(x) > x_axis[-1]:
            continue
        if max(z) < z_axis[0] or min(z) > z_axis[-1]:
            continue
        xa = max(0, np.searchsorted(x_axis, min(x)) - 1)
        xb = min(len(x_axis), np.searchsorted(x_axis, max(x)) + 1)
        za = max(0, np.searchsorted(z_axis, min(z)) - 1)
        zb = min(len(z_axis), np.searchsorted(z_axis, max(z)) + 1)
        a, b = x_axis[xa:xb][None, :] - x[0], z_axis[za:zb][:, None] - z[0]
        dx1, dx2, dz1, dz2 = x[1] - x[0], x[2] - x[0], z[1] - z[0], z[2] - z[0]
        det = dx1 * dz2 - dx2 * dz1
        if abs(det) < 1.e-10:
            continue
        u, v = (a * dz2 - b * dx2) / det, (b * dx1 - a * dz1) / det
        inside = (u >= -1.e-6) & (v >= -1.e-6) & (u + v <= 1 + 1.e-6)
        h = (1 - u - v) * height[0] + u * height[1] + v * height[2]
        patch = grid[za:zb, xa:xb]
        patch[inside] = np.fmax(patch[inside], h[inside])
    return grid


def grid_alpha(stone, x, z):
    wet = np.isfinite(stone) & (stone < LEVEL)
    # Bridge one to two 2.2 cm cells where there is no geometry between stones.
    closed = np.asarray(Image.fromarray(wet.astype(np.uint8) * 255).filter(
        ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))) > 127
    close_to_wet = np.asarray(Image.fromarray(wet.astype(np.uint8) * 255).filter(
        ImageFilter.MaxFilter(3))) > 127
    depth = np.clip((LEVEL - stone) / .017, 0, 1)
    depth = np.nan_to_num(depth)
    depth[(~np.isfinite(stone)) & closed & close_to_wet] = .74
    wet_or_gap = wet | ((~np.isfinite(stone)) & closed & close_to_wet)
    # Fade tiny isolated wet pixels and keep the larger, connected patches readable.
    alpha = np.asarray(Image.fromarray(np.uint8(depth * 255)).filter(
        ImageFilter.GaussianBlur(.65)), dtype=np.float32) / 255.
    breakup = .90 + .10 * np.sin(81 * x - 27 * z) * np.sin(33 * x + 53 * z)
    return wet_or_gap, np.clip(alpha * breakup * 1.18, 0., 1.)


def build_water(source, name, wet_region=None, near_length=5.05, shore_weight=None, lateral_limit=2.88):
    positions, triangles, _, _ = read_surface(source)
    # Local X is lateral to the right and local Z is the original road length.
    x_axis = np.arange(.56, lateral_limit, STEP)
    z_axis = np.arange(-4.66, near_length, STEP)
    stone = stone_grid(positions, triangles, x_axis, z_axis)
    x, z = np.meshgrid(x_axis, z_axis)
    if wet_region is not None:
        stone[~wet_region(x, z)] = LEVEL + 1.
    wet, alpha = grid_alpha(stone, x, z)
    if shore_weight is not None:
        shore = shore_weight(x, z)
        wet &= shore > .05
        alpha *= shore
    indexed, verts, texcoords, colors, faces = {}, [], [], [], []

    def vertex(i, j):
        key = (i, j)
        if key not in indexed:
            indexed[key] = len(verts)
            verts.append((x_axis[j], LEVEL + .0005, z_axis[i]))
            texcoords.append((x_axis[j], z_axis[i]))
            colors.append((1, 1, 1, float(alpha[i, j])))
        return indexed[key]

    for i in range(len(z_axis) - 1):
        for j in range(len(x_axis) - 1):
            count = np.count_nonzero(wet[i:i + 2, j:j + 2])
            if count >= 2 and alpha[i:i + 2, j:j + 2].max() > .17:
                a, b, c, d = vertex(i, j), vertex(i + 1, j), vertex(i + 1, j + 1), vertex(i, j + 1)
                faces.extend(((a, b, c), (a, c, d)))
    assert len(faces) > 500
    mesh(name, verts, faces, texcoords, colors)
    print(f"{name}: {len(verts)} vertices, {len(faces)} triangles")


if __name__ == "__main__":
    build_water(ROOT / "CourtyardReflectingCourse.glb", "CourtyardApronPuddles")
