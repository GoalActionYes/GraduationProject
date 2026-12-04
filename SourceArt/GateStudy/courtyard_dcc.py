"""Assemble the editable DCC source for the courtyard target meshes."""
from pathlib import Path
from math import radians
import bpy

SOURCE=Path(__file__).resolve().parent
DATA=(
 ('Walls', 'CourtyardBrokenPlaster',(11.70,4.25,0),0,(.58,.54,.46,1)),
 ('Walls', 'CourtyardFieldstone',(11.70,4.25,0),0,(.27,.25,.21,1)),
 ('Walls', 'CourtyardMortarBed',(11.70,4.25,0),0,(.15,.13,.12,1)),
 ('Paving', 'CourtyardReflectingCourse',(20.055,0,0),-90,(.29,.30,.29,1)),
 ('Paving', 'CourtyardGateRainPockets',(20.055,0,0),-90,(.24,.43,.50,1)),
 ('Woodland', 'CourtyardWoodlandBank',(27.90,0,.02),0,(.19,.24,.12,1)),
 ('Woodland', 'CourtyardWoodlandTrunks',(28.80,0,0),0,(.23,.14,.085,1)),
 ('Woodland', 'CourtyardWoodlandLeaves',(28.80,0,0),0,(.17,.34,.07,1)),
)

if __name__=='__main__':
 bpy.ops.wm.read_factory_settings(use_empty=True)
 scene=bpy.context.scene
 scene.unit_settings.system='METRIC'
 grouped={}
 for category,name,offset,angle,color in DATA:
  if category not in grouped:
   grouped[category]=bpy.data.collections.new(category)
   scene.collection.children.link(grouped[category])
  bpy.ops.import_scene.gltf(filepath=str(SOURCE/f'{name}.glb'))
  obj=next(o for o in bpy.context.selected_objects if o.type=='MESH')
  obj.name=name
  obj.location=offset
  obj.rotation_euler.z=radians(angle)
  for old in list(obj.users_collection):old.objects.unlink(obj)
  grouped[category].objects.link(obj)
  mat=bpy.data.materials.new(name)
  mat.diffuse_color=color
  obj.data.materials.clear()
  obj.data.materials.append(mat)
 bpy.ops.object.select_all(action='DESELECT')
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    area.spaces.active.shading.color_type='MATERIAL'
    area.spaces.active.region_3d.view_location=(24,0,1)
    area.spaces.active.region_3d.view_distance=30
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE/'DCC/CourtyardTarget.blend'))
 print('Target source collections:',[(k,len(v.objects)) for k,v in grouped.items()])
