"""Create the editable stone-by-stone learning file in a dedicated background Blender process."""
import bpy
from pathlib import Path
import sys
import bmesh

if not bpy.app.background:
    raise RuntimeError("Run in a separate background Blender process.")
base = Path(__file__).resolve().parent.parent
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
stones = bpy.data.collections.new("Flagstones")
water = bpy.data.collections.new("Water")
scene.collection.children.link(stones)
scene.collection.children.link(water)
bpy.ops.import_scene.gltf(filepath=str(base/"BalancedFlagstones.glb"))
obj = next(obj for obj in bpy.context.selected_objects if obj.type=="MESH")
bpy.context.view_layer.objects.active = obj
for old in list(obj.users_collection):
    old.objects.unlink(obj)
stones.objects.link(obj)
bm = bmesh.new()
bm.from_mesh(obj.data)
bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=.00001)
bm.to_mesh(obj.data)
bm.free()
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.separate(type="LOOSE")
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.select_all(action="DESELECT")
for part in stones.objects:
    part.select_set(True)
bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY",center="MEDIAN")
ordered = sorted(stones.objects,key=lambda ob:(round(ob.location.y,1),ob.location.x))
slate = bpy.data.materials.new("Cleaved slate")
slate.diffuse_color = (.13,.17,.18,1)
slate.use_nodes = True
shader = slate.node_tree.nodes.get("Principled BSDF")
shader.inputs["Roughness"].default_value = .65
image = bpy.data.images.load(str(base/"StoneAlbedo.jpg"))
texture = slate.node_tree.nodes.new("ShaderNodeTexImage")
texture.image = image
texture.location = (-380,100)
slate.node_tree.links.new(texture.outputs["Color"],shader.inputs["Base Color"])
for i,part in enumerate(ordered):
    part.name = "Flagstone_%02d" % (i+1)
    rim = [v.index for v in part.data.vertices if abs((part.matrix_world @ v.co).z + .016) < .000002]
    if not rim:
        raise RuntimeError(f"No buried edge found on {part.name}")
    part.vertex_groups.new(name="BuriedEdge").add(rim, 1.0, "REPLACE")
    part.data.materials.clear()
    part.data.materials.append(slate)
pool = bpy.data.materials.new("Shallow water")
pool.diffuse_color = (.13,.38,.42,.65)
pool.use_nodes = True
shader = pool.node_tree.nodes.get("Principled BSDF")
shader.inputs["Base Color"].default_value = (.045,.13,.15,1)
shader.inputs["Roughness"].default_value = .11
shader.inputs["Transmission Weight"].default_value = .6
shader.inputs["IOR"].default_value = 1.333
scene["bedding_z_m"] = -.016
scene["water_level_m"] = .029
scene["pool_half_length_m"] = 2.03
script = base/"DCC/rebuild_water.py"
text = bpy.data.texts.load(str(script))
ns = {"__name__":"water_tools"}
exec(compile(text.as_string(),text.name,"exec"),ns)
ns["rebuild_water"]()
bpy.ops.object.select_all(action="DESELECT")
bpy.context.view_layer.objects.active = ordered[len(ordered)//2]
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="TEXT_EDITOR":
            area.spaces.active.text = text
        if area.type=="VIEW_3D":
            area.spaces.active.region_3d.view_distance = 7.6
            area.spaces.active.region_3d.view_location = (0,0,0)
            area.spaces.active.shading.color_type = "MATERIAL"
seat_text = bpy.data.texts.load(str(base/"DCC/seat_edges.py"))
seat_text.filepath = "//seat_edges.py"
export_text = bpy.data.texts.load(str(base/"DCC/export_layout.py"))
export_text.filepath = "//export_layout.py"
scene.unit_settings.system = "METRIC"
image.filepath = "//../StoneAlbedo.jpg"
text.filepath = "//rebuild_water.py"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(base/"DCC/MoonGatePath.blend"))
print("Authored separate stone objects:",len(ordered))
