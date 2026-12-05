"""Extend the stone planter to the entrance with the same coping and course height."""
from pathlib import Path
import sys
import bpy

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from courtyard_near_architecture import export, material, planter


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stone = material("Weathered stone", (.28,.29,.24), .78)
    coping = material("Dressed coping", (.37,.37,.32), .72)
    soil = material("Damp soil", (.074,.057,.039), .95)
    parts = planter(stone,coping,soil)
    for block in parts:
        block.location.x *= .48
        block.scale.x *= .48
    export("CourtyardEntryPlanter",parts)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"DCC"/"CourtyardEntryPlanter.blend"))


if __name__=="__main__":
    main()
