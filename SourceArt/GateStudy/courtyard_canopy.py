"""Refine the woodland canopy while retaining the original twig positions."""
from pathlib import Path
from random import Random

import numpy as np

from build import mesh
from court_paving import read_surface


ROOT = Path(__file__).resolve().parent
rng = Random(45611)


def main():
    old_positions, _, _, old_colors = read_surface(ROOT / "CourtyardWoodlandLeaves.glb")
    assert len(old_positions) % 4 == 0
    positions, triangles, uvs, colors = [], [], [], []

    def leaf(base, tip, side, shade):
        length = tip - base
        normal = np.cross(length, side)
        normal /= max(1e-8, np.linalg.norm(normal))
        start = len(positions)
        positions.extend([
            base, base + .34 * length - .77 * side, base + .68 * length - .53 * side,
            tip, base + .67 * length + .58 * side, base + .34 * length + .84 * side,
            base + .47 * length + normal * .016,
        ])
        uvs.extend([(.5, 0.), (.1, .34), (.22, .68), (.50, 1.), (.82, .67), (.94, .34), (.5, .47)])
        edge = np.asarray(shade) * [.91, .90, .84, 1.]
        vein = np.asarray(shade) * [1.07, 1.06, .93, 1.]
        colors.extend([edge] * 6 + [vein])
        triangles.extend((start + 6, start + i, start + (i + 1) % 6) for i in range(6))

    for i in range(0, len(old_positions), 4):
        base, a, tip, c = old_positions[i:i + 4]
        side = (c - a) * .52
        tint = old_colors[i].copy()
        tint[:3] *= [1.03, .91, .82]
        scale = rng.uniform(.66, 1.03)
        leaf(base, base + (tip - base) * scale, side * scale, tint)
        if i % 12 == 0:
            shift = np.array([rng.uniform(-.075, .075), rng.uniform(-.065, .095), rng.uniform(-.075, .075)])
            leaf(base + shift, base + shift - (tip - base) * .64, side * .62, tint * [1.06, 1.05, 1., 1.])
    mesh("CourtyardWoodlandCanopy", positions, triangles, uvs, colors)


if __name__ == "__main__":
    main()
