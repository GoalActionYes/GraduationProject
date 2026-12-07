"""Refresh the rain-garden apron reflections from the saved review cameras.

Open L_RainGardenTarget in the editor with a rendering backend, then run this
file from the Python console. The capture is transient and the map is not saved.
"""
from pathlib import Path
from math import cos, radians, sin, tan

import unreal as ue


MAP_PREFIX = "/Game/Game/Maps/L_RainGardenTarget."
TEXTURE = "/Game/Game/Maps/L_RainGardenTarget_Art/T_ApronReflectionView"
INSTANCE = "/Game/Game/Maps/L_RainGardenTarget_Art/MI_ApronReflectionView"
DIFFUSE_SKY_SLOT = "/Game/Game/Maps/L_RainGardenTarget_Art/M_ApronDiffuseSkySlot"
SIDE_TEXTURE = "/Game/Game/Maps/L_RainGardenTarget_Art/T_ApronReflectionSide"
MAIN_CAMERA = "Target frame review camera"
SIDE_CAMERA = "Apron reflection side review camera"
WATER_PLANE_CM = .27
CAPTURE_SIZE = (1920, 1080)
REFLECTION_OVERSCAN_DEGREES = 18.
DIFFUSE_SKY_SLOTS = (
    # World position in centimetres, then scale of the engine's 100 cm plane.
    ((3170., 715., 662.), (24., 5.8, 1.)),
    ((3375., 690., 435.), (20., 4.5, 1.)),
    # Inside the coping, behind the bamboo sampled by the middle puddle.
    ((2550., 534., 230.), (7.8, 1.72, 1.)),
)
MIRROR_GROUND_ACTORS = {
    "Worn slate flags from entry to moon gate",
    "Recessed mineral joints under the slate",
    "Path foundation follows the apron basins",
    "Woodland wet slate",
    "Woodland stone joint bed",
    "Undulating ground beyond moon gate",
    "Loam between the sill and the forest bank",
}


def exclude_from_capture(actor):
    if actor.get_editor_property("hidden") or isinstance(actor, ue.Pawn):
        return True
    if actor.actor_has_tag("RainReflectionExcluded") or actor.get_actor_label() == "Pooled rain":
        return True
    if actor.get_actor_label() == "Eave beam" and actor.get_actor_location().y > 400.:
        return True
    if not isinstance(actor, ue.StaticMeshActor):
        return False

    # The mirrored eye is below the path. Keep its walls and plants, and
    # exclude continuous terrain even when a bevel rises over the height test.
    if actor.get_actor_label() in MIRROR_GROUND_ACTORS:
        return True

    # Low court meshes would occlude the view from below the water.
    origin, extent = actor.get_actor_bounds(False)
    return origin.x < 2850 and origin.z + extent.z < 7 and extent.x + extent.y > 20


def set_projection(instance, eye, pitch, yaw, fov, prefix="Projection"):
    elevation, heading = radians(pitch), radians(yaw)
    ch, sh = cos(heading), sin(heading)
    se, ce = sin(elevation), cos(elevation)
    values = {
        "ProjectionEyeAndTanHalfFov": (*eye.to_tuple(), tan(radians(fov * .5))),
        "ProjectionForwardAndAspect": (ce * ch, ce * sh, se, CAPTURE_SIZE[1] / CAPTURE_SIZE[0]),
        "ProjectionRight": (-sh, ch, 0., 0.),
        "ProjectionUp": (-se * ch, -se * sh, ce, 0.),
    }
    materials = ue.MaterialEditingLibrary
    for key, value in values.items():
        materials.set_material_instance_vector_parameter_value(instance, key.replace("Projection", prefix, 1), ue.LinearColor(*value))


def spawn_diffuse_sky_slots(actors, slots):
    """Place feathered overcast backdrops behind the reflection's east foliage."""
    material = ue.EditorAssetLibrary.load_asset(DIFFUSE_SKY_SLOT)
    if not isinstance(material, ue.MaterialInterface):
        raise RuntimeError("The diffuse sky reflection material is missing.")
    plane = ue.load_asset("/Engine/BasicShapes/Plane.Plane")
    panels = []
    try:
        for location, scale in slots:
            panel = actors.spawn_actor_from_class(
                ue.StaticMeshActor, ue.Vector(*location), ue.Rotator(90., 0., 0.),
                transient=True,
            )
            panels.append(panel)
            panel.set_actor_label("Transient diffuse sky behind the east bamboo")
            panel.set_actor_scale3d(ue.Vector(*scale))
            panel.set_actor_enable_collision(False)
            component = panel.static_mesh_component
            component.set_static_mesh(plane)
            component.set_material(0, material)
            component.set_cast_shadow(False)
    except Exception:
        for panel in panels:
            actors.destroy_actor(panel)
        raise
    return panels

def bake_view(camera_label, texture_path, prefix, on_complete=None, *,
              sky_slots=DIFFUSE_SKY_SLOTS, save_projection=True):
    editor = ue.get_editor_subsystem(ue.UnrealEditorSubsystem)
    world = editor.get_editor_world()
    if not world.get_path_name().startswith(MAP_PREFIX):
        raise RuntimeError("Open L_RainGardenTarget before baking the apron reflection.")

    actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    scene = actors.get_all_level_actors()
    camera = next(a for a in scene if a.get_actor_label() == camera_label)
    eye = camera.get_actor_location()
    rotation = camera.get_actor_rotation()
    lens = camera.get_component_by_class(ue.CameraComponent)
    mirrored_eye = ue.Vector(eye.x, eye.y, 2 * WATER_PLANE_CM - eye.z)
    probe = actors.spawn_actor_from_class(
        ue.SceneCapture2D, mirrored_eye,
        ue.Rotator(0, -rotation.pitch, rotation.yaw), transient=True,
    )
    capture = probe.get_component_by_class(ue.SceneCaptureComponent2D)
    capture.set_editor_property("capture_every_frame", False)
    capture.set_editor_property("capture_on_movement", False)
    capture.set_editor_property("always_persist_rendering_state", True)
    capture_fov = min(110., lens.field_of_view + REFLECTION_OVERSCAN_DEGREES)
    capture.set_editor_property("fov_angle", capture_fov)
    capture.set_editor_property("capture_source", ue.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
    rendering = ue.RenderingLibrary
    target = rendering.create_render_target2d(
        world, *CAPTURE_SIZE, ue.TextureRenderTargetFormat.RTF_RGBA8
    )
    capture.set_editor_property("texture_target", target)
    for actor in scene:
        if exclude_from_capture(actor):
            capture.hide_actor_components(actor)

    texture = ue.EditorAssetLibrary.load_asset(texture_path)
    if not isinstance(texture, ue.Texture2D):
        actors.destroy_actor(probe)
        raise RuntimeError("The apron reflection Texture2D is missing.")
    instance = ue.EditorAssetLibrary.load_asset(INSTANCE)
    if not isinstance(instance, ue.MaterialInstanceConstant):
        actors.destroy_actor(probe)
        raise RuntimeError("The apron reflection material instance is missing.")

    try:
        panels = spawn_diffuse_sky_slots(actors, sky_slots)
    except Exception:
        actors.destroy_actor(probe)
        raise
    ticks = 0

    def cleanup():
        for panel in panels:
            actors.destroy_actor(panel)
        actors.destroy_actor(probe)

    def update(_delta):
        nonlocal ticks
        ticks += 1
        if ticks <= 28:
            try:
                capture.capture_scene()
            except Exception:
                ue.unregister_slate_post_tick_callback(handle)
                cleanup()
                raise
        if ticks < 35:
            return

        ue.unregister_slate_post_tick_callback(handle)
        try:
            rendering.convert_render_target_to_texture2d_editor_only(world, target, texture)
            texture.set_editor_property("srgb", True)
            if not ue.EditorAssetLibrary.save_loaded_asset(texture, False):
                raise RuntimeError("Could not save the apron reflection texture.")
            if save_projection:
                set_projection(instance, mirrored_eye, -rotation.pitch, rotation.yaw, capture_fov, prefix)
                if not ue.EditorAssetLibrary.save_loaded_asset(instance, False):
                    raise RuntimeError("Could not save the apron reflection projection.")
            directory = Path(ue.Paths.project_saved_dir()).resolve() / "GateStudy"
            directory.mkdir(exist_ok=True)
            rendering.export_render_target(world, target, str(directory), Path(texture_path).name.removeprefix("T_") + ".png")
            ue.log("Updated apron reflection from " + camera_label)
        finally:
            cleanup()
        if on_complete:
            on_complete()

    handle = ue.register_slate_post_tick_callback(update)


def bake(on_complete=None):
    """Keep the original entry point and refresh the optional side capture when present."""
    def bake_side():
        bake_view(SIDE_CAMERA, SIDE_TEXTURE, "SideProjection", on_complete)

    side = ue.EditorAssetLibrary.does_asset_exist(SIDE_TEXTURE)
    bake_view(MAIN_CAMERA, TEXTURE, "Projection", bake_side if side else on_complete)


if __name__ == "__main__":
    bake()
