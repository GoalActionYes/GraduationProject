"""Build the clay-tiled roof above the rain-garden moon gate."""
from math import cos, pi, sin
from pathlib import Path
from random import Random

import bpy


ROOT = Path(__file__).resolve().parent
rng = Random(7826)
SPAN_M = 11.52
DEPTH_M = 1.43
TILE_ROWS = 54
COURSES = 5


class Assembly:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.shades = []

    def panel(self, rings, shade):
        start = len(self.vertices)
        count = len(rings[0])
        self.vertices.extend(p for ring in rings for p in ring)
        self.shades.extend([shade] * (count * len(rings)))
        for segment in range(len(rings) - 1):
            for k in range(count):
                a = start + segment * count + k
                b = start + segment * count + (k + 1) % count
                self.faces.append((a, b, b + count, a + count))
        self.faces.append(tuple(start + i for i in reversed(range(count))))
        self.faces.append(tuple(start + count * (len(rings) - 1) + i for i in range(count)))


def roof_height(x, y):
    fraction = abs(x) / DEPTH_M
    end = (abs(y) / (SPAN_M * .5)) ** 6
    return 4.16 - .51 * fraction - .055 * sin(pi * fraction) + .078 * end


def tile(assembly, y, side, start, end, width, cap, shade):
    ring = []
    for u in (start, (start + end) * .5, end):
        ring.append([])
        for layer in (0, 1):
            offsets = range(9) if layer == 0 else reversed(range(9))
            for i in offsets:
                theta = pi * i / 8
                across = y - .5 * width * cos(theta)
                x = side * u
                form = sin(theta)
                arch = (.062 * form if cap else .031 * (1 - form))
                z = roof_height(x, across) + arch + (.035 if cap else .011) - layer * .022
                # Lower edge at the eaves can be read even from the play camera.
                z += .014 * (end - u) / max(.05, end - start)
                ring[-1].append((x, across, z))
    assembly.panel(ring, shade)


def roof_plane(side):
    a = Assembly()
    step = SPAN_M / TILE_ROWS
    for row in range(TILE_ROWS):
        y = (row + .5) * step - SPAN_M * .5
        for course in range(COURSES):
            start = course * DEPTH_M / COURSES
            end = min(DEPTH_M + .045, start + .34 + rng.uniform(-.011, .011))
            tile(a, y, side, start, end, step * 1.05, False, rng.uniform(.75, 1.05))
            offset = rng.uniform(-.006, .006)
            tile(a, y - step * .48 + offset, side, start, end, step * .60,
                 True, rng.uniform(.78, 1.12))
    return a


def ridge():
    a = Assembly()
    n = 47
    for i in range(n):
        ys = -SPAN_M * .5 + i * SPAN_M / n
        ye = ys + SPAN_M / n + .013
        rings = []
        for y in (ys, (ys + ye) / 2, ye):
            row = []
            for layer in (0, 1):
                indices = range(9) if layer == 0 else reversed(range(9))
                for j in indices:
                    theta = pi * j / 8
                    width = .144 - layer * .024
                    z = roof_height(0, y) + (.119 - layer * .022) * sin(theta)
                    row.append((width * cos(theta), y, z + .031))
            rings.append(row)
        a.panel(rings, rng.uniform(.78, 1.07))
    return a


def object_from_assembly(name, a, material):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(a.vertices, [], a.faces)
    mesh.update()
    mesh.materials.append(material)
    # Recalculate normals for both opposing slopes and the thin clay shells.
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(mesh)
    bm.free()
    uv = mesh.uv_layers.new(name="Glaze texture metres")
    tint = mesh.color_attributes.new(name="FiringVariation", type="FLOAT_COLOR", domain="POINT")
    for c, shade in zip(tint.data, a.shades):
        c.color = (shade, shade * .99, shade * .97, 1.)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
        for li in face.loop_indices:
            x, y, _ = mesh.vertices[mesh.loops[li].vertex_index].co
            uv.data[li].uv = (2.4 * x, 2.4 * y)
    o = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(o)
    return o


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    material = bpy.data.materials.new("Grey fired clay")
    material.diffuse_color = (.19, .20, .18, 1)
    material.roughness = .68
    parts = [object_from_assembly(name, geometry, material) for name, geometry in (
        ("Courtyard slope", roof_plane(-1)), ("Garden slope", roof_plane(1)), ("Ridge caps", ridge()),
    )]
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.duplicate()
    bpy.ops.object.join()
    exported = bpy.context.object
    exported.name = "CourtyardGateTileRoof"
    bpy.ops.export_scene.gltf(filepath=str(ROOT / "CourtyardGateTileRoof.glb"),
                              use_selection=True, export_vertex_color="ACTIVE")
    bpy.data.objects.remove(exported, do_unlink=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "DCC" / "CourtyardGateTileRoof.blend"))


if __name__ == "__main__":
    main()
