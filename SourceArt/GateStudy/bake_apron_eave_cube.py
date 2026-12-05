"""Bake the apron-only cubemap with the east eave omitted from its fallback."""
import unreal as ue

from bake_reflection import owned_asset

ART = "/Game/Game/Maps/L_RainGardenTarget_Art"
MAP = "/Game/Game/Maps/L_RainGardenTarget"
TARGET = "/Game/Game/World/GateStudy/RT_MoonGateCapture"


def bake(on_complete=None):
    editor = ue.get_editor_subsystem(ue.UnrealEditorSubsystem)
    world = editor.get_editor_world()
    if world.get_path_name().split(".")[0] != MAP:
        raise RuntimeError("Open L_RainGardenTarget before baking the apron cube.")

    library = ue.EditorAssetLibrary
    materials = ue.MaterialEditingLibrary
    instance = library.load_asset(ART + "/MI_ApronReflectionView")
    if not isinstance(instance, ue.MaterialInstanceConstant):
        raise RuntimeError("The apron reflection material instance is missing.")
    cube = owned_asset(library, ART + "/T_RainReflection", ART + "/T_ApronQuietEaveReflection")
    if not isinstance(cube, ue.TextureCube):
        raise RuntimeError("The apron reflection asset must be a TextureCube.")
    target = library.load_asset(TARGET)
    if not isinstance(target, ue.TextureRenderTargetCube):
        raise RuntimeError("Bake the courtyard cube to create its render target first.")

    probe_origin = materials.get_material_instance_vector_parameter_value(instance, "ProbeOrigin")
    origin = ue.Vector(probe_origin.r, probe_origin.g, probe_origin.b)
    actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    scene = actors.get_all_level_actors()
    eaves = [a for a in scene if a.get_actor_label() == "Eave beam" and a.get_actor_location().y > 400.]
    if len(eaves) != 1:
        raise RuntimeError("Expected one east eave beam in the rain garden.")
    probe = actors.spawn_actor_from_class(ue.SceneCaptureCube, origin, transient=True)
    probe.set_actor_location(origin, False, True)
    capture = probe.get_component_by_class(ue.SceneCaptureComponentCube)
    capture.set_editor_property("capture_every_frame", False)
    capture.set_editor_property("capture_on_movement", False)
    capture.set_editor_property("texture_target", target)
    for actor in scene:
        if (actor in eaves or actor.get_editor_property("hidden") or isinstance(actor, ue.Pawn)
                or actor.get_actor_label() == "Pooled rain" or actor.actor_has_tag("RainReflectionExcluded")):
            capture.hide_actor_components(actor)

    ticks = 0

    def finish(_delta):
        nonlocal ticks
        ticks += 1
        if ticks <= 4:
            capture.capture_scene()
            return
        ue.unregister_slate_post_tick_callback(handle)
        try:
            ue.RenderingLibrary.convert_render_target_to_texture_cube_editor_only(world, target, cube)
        finally:
            actors.destroy_actor(probe)
        if not library.save_loaded_asset(cube, False):
            raise RuntimeError("Could not save the apron-specific cubemap.")
        materials.set_material_instance_texture_parameter_value(instance, "CourtyardCube", cube)
        if not library.save_loaded_asset(instance, False):
            raise RuntimeError("Could not save the apron reflection instance.")
        if on_complete:
            on_complete()

    handle = ue.register_slate_post_tick_callback(finish)


if __name__ == "__main__":
    bake()
