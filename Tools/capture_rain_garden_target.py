"""Capture the review frame from a standalone UE session without saving the map."""
import json
import os
import re
import struct
import time
import traceback
from pathlib import Path

import unreal as ue


class ReviewCapture:
    map_path = '/Game/Game/Maps/L_RainGardenTarget.L_RainGardenTarget'
    camera_label = 'Target frame review camera'
    ball_position = (1735., 0., 26.2)

    def __init__(self, folder):
        self.folder = folder
        self.screenshot = folder / 'RainGardenTarget.png'
        self.deadline = time.monotonic() + 90
        self.frame = 0
        self.world = self.controller = None
        self.camera = self.pawn = None
        self.captured_ball_position = None
        self.handle = ue.register_slate_post_tick_callback(self.tick)

    def set_pose(self):
        self.world = ue.find_object(None, self.map_path)
        if not self.world:
            return False
        self.controller = ue.GameplayStatics.get_player_controller(self.world, 0)
        pawn = ue.GameplayStatics.get_player_pawn(self.world, 0)
        if not pawn or not self.controller:
            return False
        cameras = ue.GameplayStatics.get_all_actors_of_class(self.world, ue.CameraActor)
        review, = [a for a in cameras if a.get_actor_label() == self.camera_label]
        lens = review.get_component_by_class(ue.CameraComponent)
        self.camera = pawn.get_component_by_class(ue.CameraComponent)
        body = pawn.get_component_by_class(ue.StaticMeshComponent)
        self.pawn = pawn
        self.controller.set_ignore_move_input(True)
        self.controller.set_ignore_look_input(True)
        body.set_physics_linear_velocity(ue.Vector())
        body.set_physics_angular_velocity_in_radians(ue.Vector())
        body.set_simulate_physics(False)
        pawn.set_actor_location(ue.Vector(*self.ball_position), False, True)
        pawn.set_actor_rotation(ue.Rotator(0., 15., 0.), True)
        self.camera.set_absolute(True, True, True)
        self.camera.set_field_of_view(lens.field_of_view)
        self.camera.set_world_location_and_rotation(
            lens.get_world_location(), lens.get_world_rotation(), False, True,
        )
        return True

    def command(self, command):
        ue.SystemLibrary.execute_console_command(self.world, command, self.controller)

    def tick(self, _delta):
        try:
            if time.monotonic() > self.deadline:
                raise TimeoutError('The review map or screenshot did not become available.')
            if self.frame == 0 and not self.set_pose():
                return
            self.frame += 1
            if self.frame == 120:
                self.captured_ball_position = tuple(round(v, 3) for v in self.pawn.get_actor_location().to_tuple())
                if self.captured_ball_position != self.ball_position:
                    raise RuntimeError(f'The review pawn moved before capture: {self.captured_ball_position}')
                self.command(f'Shot filename="{self.screenshot.as_posix()}" -nosuffix')
            if self.frame <= 120 or not self.screenshot.exists():
                return
            try:
                png = self.screenshot.read_bytes()
            except PermissionError:
                return  # The rendering thread may still be writing the PNG.
            if png[-12:-4] != b'\0\0\0\0IEND':
                return
            width, height = struct.unpack_from('>II', png, 16)
            if (width, height) != (1920, 1080):
                raise RuntimeError(f'Unexpected screenshot dimensions: {width} x {height}')
            (self.folder / 'Capture.json').write_text(json.dumps({
                'map': self.map_path,
                'camera': self.camera_label,
                'camera_location_cm': self.camera.get_world_location().to_tuple(),
                'camera_rotation_deg': self.camera.get_world_rotation().to_tuple(),
                'fov_deg': self.camera.field_of_view,
                'ball_position_cm': self.captured_ball_position,
                'size': [width, height],
            }, indent=2), encoding='utf-8')
            self.finish()
        except Exception:
            (self.folder / 'Error.txt').write_text(traceback.format_exc(), encoding='utf-8')
            self.finish()

    def finish(self):
        ue.unregister_slate_post_tick_callback(self.handle)
        self.command('quit')


tag = os.environ.get('RAIN_GARDEN_CAPTURE_ID', '')
if not re.fullmatch(r'\d+-\d+-\d+', tag):
    raise RuntimeError('Launch the capture with CaptureRainGardenTarget.cmd.')
output = Path(ue.Paths.project_saved_dir()).resolve() / 'Screenshots' / 'RainGardenTarget' / tag
capture = ReviewCapture(output)
