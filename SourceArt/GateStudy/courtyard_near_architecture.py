"""Model a stone planter, shuttered lattice windows and understory for the rain garden.

Run in Blender's background mode. The source uses metres, with positive Y
pointing toward the outside of the left wall.
"""
from math import cos, pi, sin
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "DCC"
rng = Random(87392)


def material(name, color, roughness):
    item = bpy.data.materials.new(name)
    item.diffuse_color = (*color, 1)
    item.roughness = roughness
    return item


def piece(name, center, size, bevel, surface):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    uv = obj.data.uv_layers.active.data
    for face in obj.data.polygons:
        axis = max(range(3), key=lambda i: abs(face.normal[i]))
        first, second = ((1, 2), (0, 2), (0, 1))[axis]
        for index in face.loop_indices:
            p = obj.data.vertices[obj.data.loops[index].vertex_index].co + obj.location
            uv[index].uv = (p[first] * .96, p[second] * .96)
    obj.data.materials.append(surface)
    edge = obj.modifiers.new("Weathered edges", "BEVEL")
    edge.width = bevel
    edge.segments = 2
    obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return obj


def move_parts(collection, parts):
    for obj in parts:
        for old in list(obj.users_collection):
            old.objects.unlink(obj)
        collection.objects.link(obj)


def export(name, parts):
    bpy.ops.object.select_all(action="DESELECT")
    # Joining a duplicate keeps the individual stones and joinery editable.
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.duplicate()
    dup = list(bpy.context.selected_objects)
    for obj in dup:
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.convert(target="MESH")
    bpy.context.view_layer.objects.active = dup[0]
    bpy.ops.object.join()
    merged = bpy.context.object
    merged.name = name
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.ops.export_scene.gltf(
        filepath=str(ROOT / f"{name}.glb"), use_selection=True,
        export_format="GLB", export_materials="EXPORT", export_vertex_color="ACTIVE",
    )
    bpy.data.objects.remove(merged, do_unlink=True)


def planter(stone, coping, soil):
    parts = []
    for course in range(2):
        cuts = [-.05, .62, 1.36, 2.01, 2.78, 3.51, 4.21, 4.87, 5.62, 6.37, 7.17]
        if course:
            for i in range(1, len(cuts) - 1):
                cuts[i] += .25
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            parts.append(piece(
                f"Front course {course + 1} block {i + 1}",
                ((a + b) / 2, .10 + rng.uniform(-.012, .012), .099 + .19 * course),
                (b - a - .01, .23, .183), .016, stone,
            ))
        for x in (.078, 7.05):
            parts.append(piece("Stone return", (x, .76, .10 + .19 * course),
                               (.24, 1.35, .181), .015, stone))
        parts.append(piece("Wall-side course", (3.56, 1.38, .10 + .19 * course),
                           (7.1, .19, .181), .014, stone))
    for i in range(8):
        parts.append(piece(f"Coping slab {i + 1}", (.44 + i * .897, .095, .423),
                           (.892, .31, .107), .016, coping))
    parts.append(piece("Left coping return", (.07, .86, .423), (.29, 1.22, .105), .019, coping))
    parts.append(piece("Right coping return", (7.045, .86, .423), (.29, 1.22, .105), .019, coping))
    parts.append(piece("Rear coping at plaster", (3.56, 1.41, .417), (7.12, .28, .100), .018, coping))
    parts.append(piece("Soil below coping", (3.56, .77, .295), (6.98, 1.15, .192), .025, soil))
    return parts


def shutters(wood, shadow, stone):
    parts = [piece("Continuous stone sill", (2.05, -.011, 1.50), (4.20, .27, .127), .017, stone)]
    parts.append(piece("Header", (2.05, .028, 2.88), (4.14, .17, .110), .010, wood))
    for bay in range(4):
        x = .54 + bay * 1.01
        parts.append(piece("Shutter boards", (x, .021, 2.19), (.95, .060, 1.29), .006, shadow))
        for side in (-1, 1):
            parts.append(piece("Jamb", (x + side * .472, -.044, 2.205),
                               (.068, .135, 1.29), .006, wood))
            parts.append(piece("Rail", (x, -.049, 2.205 + side * .595),
                               (.95, .12, .067), .005, wood))
        parts.append(piece("Bottom panel", (x, -.054, 1.765), (.821, .074, .304), .009, wood))
        for offset in (-.275, -.138, 0, .138, .275):
            parts.append(piece("Lattice stile", (x + offset, -.061, 2.36),
                               (.034, .083, .84), .0035, wood))
        for z in (1.945, 2.16, 2.34, 2.435, 2.66, 2.77):
            parts.append(piece("Lattice crossbar", (x, -.060, z), (.853, .074, .029), .0035, wood))
        for offset in (-.342, .342):
            for z in (2.25, 2.56):
                parts.append(piece("Outer lattice return", (x + offset, -.059, z),
                                   (.028, .082, .28), .003, wood))
    return parts


def broadleaf(color):
    verts, faces, tint = [], [], []
    for index in range(14):
        yaw = 2 * pi * (index / 14) + rng.uniform(-.23, .23)
        direction = Vector((cos(yaw), sin(yaw), 0))
        tangent = Vector((-sin(yaw), cos(yaw), 0))
        length = rng.uniform(.38, .68)
        height = rng.uniform(.24, .60)
        width = rng.uniform(.065, .13)
        shade = rng.uniform(.74, 1.13)
        base = len(verts)
        for t in (0., .5, 1.):
            pos = direction * (.15 * t)
            pos.z = height * t * .77
            for side in range(5):
                angle = 2 * pi * side / 5
                offset = tangent * cos(angle) + direction * sin(angle)
                verts.append(pos + offset * (.007 - .002 * t))
                tint.append((.04, .081, .017, 1))
        for ring in range(2):
            for side in range(5):
                a = base + ring * 5 + side
                b = base + ring * 5 + (side + 1) % 5
                faces.append((a, b, b + 5, a + 5))

        first = len(verts)
        for i in range(11):
            t = i / 10
            center = direction * (.15 + length * t)
            center.z = height * (.77 + .53 * sin(pi * t * .90) - .30 * t)
            span = max(.025, sin(pi * t) ** .80) * width
            for side in (-1., -.50, 0, .50, 1):
                s = abs(side)
                p = center + tangent * span * side
                p.z -= span * (.30 * s + .10 * s * cos(i * .85 + index))
                verts.append(p)
                edge_color = (1.19 if side == 0 else 1. - s * .10) * shade
                tint.append((.055 * edge_color, .142 * edge_color, .025 * edge_color, 1))
        for i in range(10):
            for j in range(4):
                a = first + i * 5 + j
                faces.append((a, a + 5, a + 6, a + 1))
    geom = bpy.data.meshes.new("Broadleaf surfaces")
    geom.from_pydata(verts, [], faces)
    geom.update()
    for poly in geom.polygons:
        poly.use_smooth = True
    rgb = geom.color_attributes.new(name="FoliageColor", type="FLOAT_COLOR", domain="POINT")
    for dest, val in zip(rgb.data, tint):
        dest.color = val
    geom.materials.append(color)
    obj = bpy.data.objects.new("Broadleaf laminae", geom)
    bpy.context.collection.objects.link(obj)
    return [obj]


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    stone = material("Weathered stone", (.28, .29, .24), .78)
    coping = material("Dressed coping", (.37, .37, .32), .72)
    soil = material("Damp soil", (.074, .057, .039), .95)
    wood = material("Weathered cedar", (.19, .095, .046), .72)
    shadow = material("Dark shutter backing", (.041, .028, .017), .90)
    leaf = material("Understory leaf", (.058, .19, .022), .52)

    for name, parts in (
        ("CourtyardStonePlanter", planter(stone, coping, soil)),
        ("CourtyardCedarWindows", shutters(wood, shadow, coping)),
        ("CourtyardBroadleaf", broadleaf(leaf)),
    ):
        collection = bpy.data.collections.new(name)
        scene.collection.children.link(collection)
        move_parts(collection, parts)
        export(name, parts)

    # Present the editable parts in their rough relative arrangement in the patio.
    layout = bpy.data.collections["CourtyardCedarWindows"]
    for obj in layout.objects:
        obj.location += Vector((3.1, 1.47, 0))
    for obj in bpy.data.collections["CourtyardBroadleaf"].objects:
        obj.location += Vector((3.1, .78, .39))
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT / "CourtyardNearArchitecture.blend"))


if __name__ == "__main__":
    main()
