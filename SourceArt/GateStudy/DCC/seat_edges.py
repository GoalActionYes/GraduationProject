"""Extend the selected flagstones' buried side walls to the bedding plane."""
import bpy

GROUP = "BuriedEdge"


def seat_selected():
    if bpy.context.mode != "OBJECT":
        raise RuntimeError("Switch to Object Mode and select one or more flagstones.")
    collection = bpy.data.collections.get("Flagstones")
    stones = [obj for obj in bpy.context.selected_objects
              if collection and obj.type == "MESH" and collection.objects.get(obj.name) == obj]
    if not stones:
        raise RuntimeError("Select one or more objects in the Flagstones collection.")
    bed = float(bpy.context.scene.get("bedding_z_m", -.016))
    prepared = []
    for obj in stones:
        group = obj.vertex_groups.get(GROUP)
        if group is None:
            raise RuntimeError(f"{obj.name} needs a {GROUP} vertex group on its bottom rim.")
        rim = [v for v in obj.data.vertices if any(g.group == group.index for g in v.groups)]
        rim_ids = {v.index for v in rim}
        surface = [v for v in obj.data.vertices if v.index not in rim_ids]
        if not rim or not surface:
            raise RuntimeError(f"Check the bottom-rim selection on {obj.name}.")
        world = obj.matrix_world
        floor = min(bed, min((world @ v.co).z for v in surface) - .005)
        prepared.append((obj, rim, rim_ids, floor))

    fitted = 0
    for obj, rim, rim_ids, floor in prepared:
        world = obj.matrix_world
        inverse = world.inverted()
        moved = False
        for vertex in rim:
            position = world @ vertex.co
            if abs(position.z - floor) > .000001:
                position.z = floor
                vertex.co = inverse @ position
                fitted += 1
                moved = True
        if not moved:
            continue
        obj.data.update()
        # Keep the cap UVs. A newly exposed vertical face needs height in its UVs.
        uv = obj.data.uv_layers.active
        if uv is not None:
            for face in obj.data.polygons:
                if not any(i in rim_ids for i in face.vertices):
                    continue
                axis = 1 if abs(face.normal.x) > abs(face.normal.y) else 0
                for loop_id in face.loop_indices:
                    vertex = obj.data.vertices[obj.data.loops[loop_id].vertex_index]
                    position = world @ vertex.co
                    local = vertex.co
                    uv.data[loop_id].uv = (local[axis] * .67, position.z * .67)
        obj.data.update()
    print(f"Seated {len(stones)} stone(s), moved {fitted} bottom-rim vertices.")
    return fitted


if __name__ == "__main__":
    seat_selected()
