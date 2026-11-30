"""Run in MoonGatePath.blend after moving stones to rebuild the level water surface."""
import bpy
from mathutils import Vector


def rebuild_water():
    scene = bpy.context.scene
    stones = bpy.data.collections.get("Flagstones")
    water_layer = bpy.data.collections.get("Water")
    if not stones or not water_layer:
        raise RuntimeError("Open MoonGatePath.blend to rebuild the water.")
    level = float(scene.get("water_level_m", 0.029))
    half_length = float(scene.get("pool_half_length_m", 2.03))
    deps = bpy.context.evaluated_depsgraph_get()
    vertices, faces, colors = [], [], []
    for stone in stones.objects:
        if stone.type != "MESH":
            continue
        evaluated = stone.evaluated_get(deps)
        mesh = evaluated.to_mesh()
        try:
            mesh.calc_loop_triangles()
            points = [evaluated.matrix_world @ v.co for v in mesh.vertices]
            for tri in mesh.loop_triangles:
                a, b, c = [points[i] for i in tri.vertices]
                if (b-a).cross(c-a).z <= 1e-10:
                    continue
                if abs((a.y+b.y+c.y)/3) > half_length:
                    continue
                polygon = []
                for start, end in ((a,b), (b,c), (c,a)):
                    if start.z < level:
                        polygon.append(start)
                    if (start.z < level) != (end.z < level):
                        polygon.append(start.lerp(end, (level-start.z)/(end.z-start.z)))
                for i in range(1, len(polygon)-1):
                    first = len(vertices)
                    for point in (polygon[0], polygon[i], polygon[i+1]):
                        vertices.append((point.x, point.y, level+.0004))
                        colors.append((1,1,1,min(1,max(0,(level-point.z)/.011))))
                    faces.append((first,first+1,first+2))
        finally:
            evaluated.to_mesh_clear()
    new_mesh = bpy.data.meshes.new("RainPockets")
    new_mesh.from_pydata(vertices, [], faces)
    new_mesh.update()
    attr = new_mesh.color_attributes.new("COLOR_0", "FLOAT_COLOR", "POINT")
    if colors:
        attr.data.foreach_set("color", [channel for rgba in colors for channel in rgba])
    old = water_layer.objects.get("RainPockets")
    if old:
        previous = old.data
        old.data = new_mesh
        if not previous.users:
            bpy.data.meshes.remove(previous)
    else:
        old = bpy.data.objects.new("RainPockets", new_mesh)
        water_layer.objects.link(old)
    mat = bpy.data.materials.get("Shallow water")
    if mat:
        new_mesh.materials.append(mat)
    print("Water surface rebuilt:", len(faces), "triangles")
    return old


if __name__ == "__main__":
    rebuild_water()
