"""Build the low, uneven soil surface below the right-hand bamboo in Blender."""
from math import exp, pi, sin
from pathlib import Path

import bpy


ROOT = Path(__file__).resolve().parent
LENGTH_M = 11.35
STRIPS = 113
CROSS_SECTIONS = 23


def verge_position(x, t):
    # The soil begins at the outer flush edge of the paved route.
    inside = .19 + .095 * sin(3.4 * x) + .045 * sin(8.7 * x)
    y = -(inside + (2.32 - inside) * t)
    end = sin(pi * x / LENGTH_M) ** .55
    edge_in = sin(pi * .5 * t) ** .78
    # Two root mounds read as terrain at the scale of the ceramic ball.
    roots = .10 * exp(-((x - 6.2) / 1.4) ** 2 - ((t - .54) / .34) ** 2)
    roots += .085 * exp(-((x - 8.9) / .83) ** 2 - ((t - .62) / .38) ** 2)
    micro = .018 * sin(x * 11 + t * 7) * sin(t * 47 - x * 3)
    z = -.024 + end * edge_in * (.062 + roots + micro)
    return x, y, z


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    positions = []
    quads = []
    for i in range(STRIPS + 1):
        x = LENGTH_M * i / STRIPS
        for j in range(CROSS_SECTIONS + 1):
            positions.append(verge_position(x, j / CROSS_SECTIONS))
    width = CROSS_SECTIONS + 1
    for i in range(STRIPS):
        for j in range(CROSS_SECTIONS):
            a = i * width + j
            quads.append((a, a + 1, a + width + 1, a + width))

    geom = bpy.data.meshes.new("Low bamboo verge")
    geom.from_pydata(positions, [], quads)
    geom.update()
    uv = geom.uv_layers.new(name="Metre scale")
    for face in geom.polygons:
        face.use_smooth = True
        for li in face.loop_indices:
            x, y, _ = positions[geom.loops[li].vertex_index]
            uv.data[li].uv = (x * .92, y * .92)
    verge = bpy.data.objects.new("CourtyardBambooVerge", geom)
    bpy.context.collection.objects.link(verge)
    verge.select_set(True)
    bpy.context.view_layer.objects.active = verge
    bpy.ops.export_scene.gltf(filepath=str(ROOT / "CourtyardBambooVerge.glb"), use_selection=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "DCC" / "CourtyardBambooVerge.blend"))


if __name__ == "__main__":
    main()
