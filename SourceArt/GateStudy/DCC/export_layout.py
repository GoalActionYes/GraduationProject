"""Export the edited layout from Blender as two single-mesh glTF game assets."""
import bpy
from pathlib import Path


def export_layout():
    if not bpy.data.filepath or bpy.context.mode != "OBJECT":
        raise RuntimeError("Save the learning file and switch to Object Mode before exporting.")
    stones = bpy.data.collections.get("Flagstones")
    water_collection = bpy.data.collections.get("Water")
    if not stones or not water_collection:
        raise RuntimeError("The Flagstones and Water collections must exist.")

    # Use the rebuild script stored in the blend for an exact match to the current stones.
    tools = {"__name__":"water_tools"}
    exec(compile(bpy.data.texts["rebuild_water.py"].as_string(), "rebuild_water.py", "exec"), tools)
    water = tools["rebuild_water"]()
    folder = Path(bpy.data.filepath).resolve().parent / "Exports"
    folder.mkdir(exist_ok=True)
    view = bpy.context.view_layer
    old_active = view.objects.active
    old_selection = list(bpy.context.selected_objects)
    deps = bpy.context.evaluated_depsgraph_get()

    for name, originals in (("EditedFlagstones",list(stones.objects)),("EditedWater",[water])):
        copies = []
        owned_meshes = []
        try:
            bpy.ops.object.select_all(action="DESELECT")
            anchor_mesh = bpy.data.meshes.new(name)
            anchor = bpy.data.objects.new(name, anchor_mesh)
            bpy.context.scene.collection.objects.link(anchor)
            copies.append(anchor)
            owned_meshes.append(anchor_mesh)
            anchor.select_set(True)
            for original in originals:
                if original.type != "MESH":
                    continue
                evaluated = original.evaluated_get(deps)
                mesh = bpy.data.meshes.new_from_object(evaluated, preserve_all_data_layers=True, depsgraph=deps)
                mesh.materials.clear()
                owned_meshes.append(mesh)
                obj = bpy.data.objects.new("ExportSurface",mesh)
                bpy.context.scene.collection.objects.link(obj)
                obj.matrix_world = original.matrix_world.copy()
                obj.select_set(True)
                copies.append(obj)
            view.objects.active = anchor
            bpy.ops.object.join()
            bpy.ops.export_scene.gltf(
                filepath=str(folder/(name+".glb")), export_format="GLB",
                use_selection=True, export_yup=True, export_materials="NONE",
                export_vertex_color="ACTIVE", export_active_vertex_color_when_no_material=True)
        finally:
            for obj in copies:
                try:
                    bpy.data.objects.remove(obj,do_unlink=True)
                except ReferenceError:
                    pass
            for mesh in owned_meshes:
                try:
                    if not mesh.users:
                        bpy.data.meshes.remove(mesh)
                except ReferenceError:
                    pass
            for item in old_selection:
                item.select_set(True)
            view.objects.active = old_active
    print("Exported both metre-scale meshes to",folder)


if __name__ == "__main__":
    export_layout()
