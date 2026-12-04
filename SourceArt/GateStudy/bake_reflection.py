"""Bake reflections and eave positions for the current moon-gate study or a copy.

Run from the UE editor. A copied map receives its own material instance and cube,
so students can change their courtyard without changing the original sample.
"""
import unreal as ue

ART = "/Game/Game/World/GateStudy"
MASTER_MAP = "/Game/Game/Maps/L_MoonGateRain"
MASTER_INSTANCE = ART + "/MI_CourtyardRainWater"
MASTER_CUBE = ART + "/T_GateReflection10"


def owned_asset(library, source, destination):
    if library.does_asset_exist(destination):
        return library.load_asset(destination)
    asset = library.duplicate_asset(source, destination)
    if not asset:
        raise RuntimeError("Could not create " + destination)
    return asset


def bake(on_complete=None):
    editor = ue.get_editor_subsystem(ue.UnrealEditorSubsystem)
    targets = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    levels = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
    library = ue.EditorAssetLibrary
    materials = ue.MaterialEditingLibrary
    world = editor.get_editor_world()
    map_path = world.get_path_name().split(".")[0]
    scene_actors = targets.get_all_level_actors()
    actors = {actor.get_actor_label(): actor for actor in scene_actors}
    water = actors.get("Pooled rain")
    if not map_path.startswith("/Game/") or not water or "Runnel flagstones" not in actors:
        raise RuntimeError("Open a saved moon-gate map with its stone and water actors.")
    component = water.static_mesh_component
    current = component.get_material(0)
    if not isinstance(current, ue.MaterialInstanceConstant):
        raise RuntimeError("Assign the rain-water material instance to Pooled rain.")
    master = library.load_asset(MASTER_INSTANCE)
    if not master:
        raise RuntimeError("The sample water material is missing.")

    if map_path == MASTER_MAP:
        instance = master
        cube = library.load_asset(MASTER_CUBE)
    else:
        folder, name = map_path.rsplit("/", 1)
        folder += "/" + name + "_Art"
        library.make_directory(folder)
        source_instance = current if current.get_editor_property("parent") == master.get_editor_property("parent") else master
        instance = owned_asset(library, source_instance.get_path_name(), folder + "/MI_RainWater")
        # Preserve the current source cube faces until the new capture is ready.
        cube = owned_asset(library, MASTER_CUBE, folder + "/T_RainReflection")
    if not isinstance(cube, ue.TextureCube):
        raise RuntimeError("A reflection TextureCube is required.")

    def position(label, fallback):
        return actors[label].get_actor_location() if label in actors else ue.Vector(*fallback)

    origin = position("Water reflection origin", (1215.,103.,12.))
    coordinates = {
        "ProbeOrigin": origin,
        "EaveDripA": position("Eave drip A", (1172.,118.,2.74)),
        "EaveDripB": position("Eave drip B", (1309.,75.,2.74)),
        "ReflectionBoundsMin": position("Water reflection lower corner", (-180.,-537.,-8.)),
        "ReflectionBoundsMax": position("Water reflection upper corner", (2580.,537.,444.)),
    }
    lo, hi = coordinates["ReflectionBoundsMin"], coordinates["ReflectionBoundsMax"]
    if not (lo.x < origin.x < hi.x and lo.y < origin.y < hi.y and lo.z < origin.z < hi.z):
        raise RuntimeError("Place the reflection origin between the lower and upper corners.")

    rt_path = ART + "/RT_MoonGateCapture"
    rt = library.load_asset(rt_path) if library.does_asset_exist(rt_path) else None
    if rt is None:
        rt = ue.AssetToolsHelpers.get_asset_tools().create_asset(
            "RT_MoonGateCapture", ART, ue.TextureRenderTargetCube,
            ue.TextureRenderTargetCubeFactoryNew())
        rt.set_editor_property("size_x", 512)
        if not library.save_loaded_asset(rt, False):
            raise RuntimeError("Could not save the cube render target.")
    probe = targets.spawn_actor_from_class(ue.SceneCaptureCube, origin, transient=True)
    capture = probe.get_component_by_class(ue.SceneCaptureComponentCube)
    capture.set_editor_property("capture_every_frame", False)
    capture.set_editor_property("capture_on_movement", False)
    capture.set_editor_property("texture_target", rt)
    for actor in scene_actors:
        label = actor.get_actor_label()
        if (actor.get_editor_property("hidden") or isinstance(actor, ue.Pawn)
                or label == "Pooled rain" or actor.actor_has_tag("RainReflectionExcluded")):
            capture.hide_actor_components(actor)
    capture.capture_scene()

    def finish(delta):
        ue.unregister_slate_post_tick_callback(handle)
        try:
            ue.RenderingLibrary.convert_render_target_to_texture_cube_editor_only(world, rt, cube)
        finally:
            targets.destroy_actor(probe)
        if not library.save_loaded_asset(cube, False):
            raise RuntimeError("Could not save the reflection cube. Close other games using this asset and retry.")
        for key, coord in coordinates.items():
            materials.set_material_instance_vector_parameter_value(instance, key, ue.LinearColor(coord.x,coord.y,coord.z,1.))
        materials.set_material_instance_texture_parameter_value(instance,"CourtyardCube",cube)
        if not library.save_loaded_asset(instance, False):
            raise RuntimeError("Could not save the rain-water material instance.")
        if component.get_material(0) != instance:
            water.modify()
            component.modify()
            component.set_material(0,instance)
        if not levels.save_current_level():
            raise RuntimeError("Could not save the current map.")
        ue.log("Moon gate reflection updated: "+cube.get_path_name())
        if on_complete:
            on_complete(instance, cube)
    handle = ue.register_slate_post_tick_callback(finish)


if __name__ == "__main__":
    bake()
