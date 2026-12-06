"""Model the dressed stone trim of the courtyard moon gate in Blender."""
from math import atan2, cos, pi, sin
from pathlib import Path
from random import Random

import bmesh
import bpy


ROOT = Path(__file__).resolve().parent
RANDOM = Random(90231)
CENTRE_HEIGHT = 1.52
INNER_RADIUS = 1.60
OUTER_RADIUS = 1.94
START_ANGLE = -1.25
END_ANGLE = pi + 1.25
COURSES = 28


def build_wedge(name, start, end, face_x, inner, outer, shade, surface, bevel):
    profile = ((face_x, inner), (face_x, outer), (-face_x, outer), (-face_x, inner))
    if bevel:
        # Chamfer the dressed face and leave a narrow, recessed inner return.
        profile = (
            (face_x + .056, inner), (face_x + .012, inner + .026),
            (face_x, inner + .044), (face_x, outer - .021),
            (face_x + .026, outer), (-face_x - .026, outer),
            (-face_x, outer - .021), (-face_x, inner + .044),
            (-face_x - .012, inner + .026), (-face_x - .056, inner),
        )
    verts = []
    grain = [RANDOM.uniform(-.005, .005) if bevel else 0. for _ in range(5)]
    for depth, radius in profile:
        for j, offset in enumerate(grain):
            theta = start + j * (end - start) / 4
            verts.append((depth, (radius + offset) * cos(theta),
                          CENTRE_HEIGHT + (radius + offset) * sin(theta)))
    faces = []
    for row in range(len(profile)):
        a, b = row * 5, ((row + 1) % len(profile)) * 5
        faces.extend((a + k, a + k + 1, b + k + 1, b + k) for k in range(4))
    faces.extend(tuple(range(offset, len(verts), 5)) for offset in (0, 4))

    geometry = bpy.data.meshes.new(name)
    geometry.from_pydata(verts, [], faces)
    geometry.update()
    bm = bmesh.new()
    bm.from_mesh(geometry)
    bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces),
                         dist=.0001, plane_co=(0, 0, -.008), plane_no=(0, 0, 1),
                         clear_inner=True)
    if bm.faces:
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(geometry)
    bm.free()

    uv = geometry.uv_layers.new(name="Stone metres")
    tint = geometry.color_attributes.new(name="StoneTint", type="FLOAT_COLOR", domain="POINT")
    for vertex in geometry.vertices:
        tint.data[vertex.index].color = (shade, shade, shade, 1.)
    for face in geometry.polygons:
        axis = max(range(3), key=lambda i: abs(face.normal[i]))
        first, second = ((1, 2), (0, 2), (0, 1))[axis]
        for loop_index in face.loop_indices:
            p = geometry.vertices[geometry.loops[loop_index].vertex_index].co
            uv.data[loop_index].uv = (p[first] * 1.5 + shade, p[second] * 1.5)
    obj = bpy.data.objects.new(name, geometry)
    bpy.context.collection.objects.link(obj)
    geometry.materials.append(surface)
    if bevel:
        edge = obj.modifiers.new("Rounded chisel marks", "BEVEL")
        edge.width = bevel * .53
        edge.segments = 2
    return obj


def build_collection(name, mortar=False):
    material = bpy.data.materials.new(name)
    color = (.12, .12, .105) if mortar else (.35, .37, .35)
    material.diffuse_color = (*color, 1)
    material.roughness = .80 if mortar else .66
    interval = (END_ANGLE - START_ANGLE) / COURSES
    angles = [START_ANGLE + n * interval for n in range(COURSES + 1)]
    for n in range(1, COURSES):
        angles[n] += RANDOM.uniform(-.021, .021)
    result = []
    for n, (a, b) in enumerate(zip(angles, angles[1:])):
        gap = 0 if mortar else RANDOM.uniform(.0013, .0023)
        shade = .85 if mortar else RANDOM.uniform(.76, 1.0)
        depth = -.292 if mortar else -.350 - RANDOM.uniform(-.016, .010)
        inner = INNER_RADIUS + .020 if mortar else INNER_RADIUS
        outer = OUTER_RADIUS - .008 if mortar else OUTER_RADIUS
        result.append(build_wedge(f"{name} {n + 1:02}", a + gap, b - gap,
                                  depth, inner, outer, shade, material,
                                  0 if mortar else RANDOM.uniform(.006, .012)))
    return result


def build_spandrel():
    # Match the original wall collision silhouette and give each side metric UVs.
    outer_y, top, bottom, radius = 5.69, 3.37, -.32, 1.78
    corners = {atan2(z - CENTRE_HEIGHT, y) % (2 * pi)
               for y in (-outer_y, outer_y) for z in (bottom, top)}
    angles = sorted(corners | {i * 2 * pi / 112 for i in range(112)})
    vertices, faces = [], []
    for i, a in enumerate(angles):
        b = angles[(i + 1) % len(angles)]
        start = len(vertices)
        for depth in (-.227, .227):
            for theta in (a, b):
                c, s = cos(theta), sin(theta)
                z_limit = ((top - CENTRE_HEIGHT) / max(s, 1e-9) if s > 0
                           else (CENTRE_HEIGHT - bottom) / max(-s, 1e-9))
                outer = min(outer_y / max(abs(c), 1e-9), z_limit)
                for r in (radius, outer):
                    vertices.append((depth, c * r, CENTRE_HEIGHT + s * r))
        faces.extend(tuple(start + j for j in face) for face in
                     ((0, 2, 3, 1), (4, 5, 7, 6), (1, 3, 7, 5), (0, 4, 6, 2)))

    mesh = bpy.data.meshes.new("Plaster screen")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    uv = mesh.uv_layers.new(name="Aligned plaster metres")
    for face in mesh.polygons:
        axis = max(range(3), key=lambda i: abs(face.normal[i]))
        first, second = ((1, 2), (0, 2), (0, 1))[axis]
        for loop_index in face.loop_indices:
            p = mesh.vertices[mesh.loops[loop_index].vertex_index].co
            uv.data[loop_index].uv = (p[first] * .83, p[second] * .83)
    surface = bpy.data.materials.new("Weathered grey limewash")
    surface.diffuse_color = (.44, .44, .39, 1.)
    mesh.materials.append(surface)
    wall = bpy.data.objects.new("CourtyardMoonGateSpandrel", mesh)
    bpy.context.collection.objects.link(wall)
    return wall


def export(name, objects):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.duplicate()
    copies = list(bpy.context.selected_objects)
    bpy.ops.object.convert(target="MESH")
    bpy.context.view_layer.objects.active = copies[0]
    if len(copies) > 1:
        bpy.ops.object.join()
    mesh = bpy.context.object
    mesh.name = name
    if name == "CourtyardMoonGateAshlar":
        # The bevel can leave zero-length edges where it meets the floor cut.
        bm = bmesh.new()
        bm.from_mesh(mesh.data)
        bmesh.ops.dissolve_degenerate(bm, dist=.000015, edges=list(bm.edges))
        bm.to_mesh(mesh.data)
        bm.free()
    bpy.ops.export_scene.gltf(
        filepath=str(ROOT / f"{name}.glb"), use_selection=True,
        export_format="GLB", export_vertex_color="ACTIVE",
    )
    bpy.data.objects.remove(mesh, do_unlink=True)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    for mortar, name in ((False, "CourtyardMoonGateAshlar"), (True, "CourtyardMoonGateJoints")):
        objects = build_collection(name, mortar)
        collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(collection)
        for obj in objects:
            for old in list(obj.users_collection):
                old.objects.unlink(obj)
            collection.objects.link(obj)
        export(name, objects)

    wall = build_spandrel()
    export(wall.name, [wall])
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "DCC" / "CourtyardMoonGateMasonry.blend"))


if __name__ == "__main__":
    main()
