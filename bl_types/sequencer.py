# ##### BEGIN GPL LICENSE BLOCK #####
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU General Public License as published by
#   the Free Software Foundation, either version 3 of the License, or
#   (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   You should have received a copy of the GNU General Public License
#   along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# ##### END GPL LICENSE BLOCK #####


"""The strips of the Video Sequencer (AC-F5B-15).

Each peer reads the files of a strip from its own cache, where they are named by
their content.
"""

import logging

from .bl_action import action_aside
from .bl_datablock import find_datablock
from .bl_file import cached_name, get_filepath, is_file
from .dump_anything import Dumper, Loader
from .unchanged import read_only, same

# Other names of the settings that place a strip, interface state, and what is
# dumped apart.
IGNORED = [
    "frame_start", "frame_final_duration", "frame_final_start",
    "frame_final_end", "frame_offset_start", "frame_offset_end",
    "animation_offset_start", "animation_offset_end", "left_handle_offset",
    "right_handle_offset", "duration", "lock", "select", "select_left_handle",
    "select_right_handle", "strobe", "textbox_state", "directory", "elements",
    "filepath", "font", "fps", "scene", "scene_camera", "sound", "strips",
    "channels", "proxy",
]
PLACED = ("transform", "crop")
# The last two, and not the offsets, are what makes Blender place again the
# effects that use the strip.
SPAN = ("content_start", "left_handle", "right_handle")
# What a strip reads from another datablock.
USES = ("sound", "font", "scene", "scene_camera")
# Loaded in another way than the other settings.
APART = ("name", "type", "meta", "inputs", "files", "uses", *PLACED, *SPAN)


def _inputs(strip) -> list:
    return [getattr(strip, f"input_{index + 1}")
            for index in range(getattr(strip, "input_count", 0))]


def strip_files(strip) -> list:
    """Paths of the files that a strip reads by itself."""
    if strip.type == 'MOVIE':
        return [strip.filepath] if strip.filepath else []
    if strip.type == 'IMAGE':
        # Not joined with Path: on Windows it takes `//folder` for a share.
        return [strip.directory + element.filename
                if strip.directory[-1:] in {"/", "\\", ""}
                else f"{strip.directory}/{element.filename}"
                for element in strip.elements]
    return []


def dump_strip(strip) -> dict:
    dumper = Dumper()
    dumper.depth = 1
    dumper.exclude_filter = IGNORED
    data = dumper.dump(strip)
    for index in range(getattr(strip, "input_count", 0)):
        data.pop(f"input_{index + 1}", None)
    data["inputs"] = [other.name for other in _inputs(strip) if other]
    data["files"] = [cached_name(path) for path in strip_files(strip)]
    data["uses"] = {
        name: getattr(getattr(strip, name), "uuid", None)
        for name in USES if hasattr(strip, name)}
    parent = strip.parent_meta()
    data["meta"] = parent.name if parent else None

    dumper.exclude_filter = []
    for name in PLACED:
        if hasattr(strip, name):
            data[name] = dumper.dump(getattr(strip, name))
    return data


def dump_strips(scene) -> dict:
    editor = scene.sequence_editor
    if not editor:
        return {}
    return {strip.name: dump_strip(strip) for strip in editor.strips_all}


def _strips_of(strip, editor):
    """The collection that a strip is in."""
    parent = strip.parent_meta()
    return parent.strips if parent else editor.strips


def _outdated(strip, data: dict, editor) -> bool:
    """Whether the strip has to be created again to be like the Host's."""
    current = dump_strip(strip)
    if any(current[key] != data[key] for key in ("type", "meta", "files")):
        return True
    # It was created before its file was there: Blender only looks at how long
    # the file is when it creates the strip.
    if strip.content_duration > 1 or data["content_duration"] <= 1:
        return False
    if strip.type == 'SOUND':
        return strip.sound is not None and is_file(strip.sound.filepath)
    return strip.type == 'MOVIE' and is_file(strip.filepath)


def _create(data: dict, editor):
    """None if something that the strip needs is not there yet."""
    strips = editor.strips
    if data["meta"]:
        parent = editor.strips_all.get(data["meta"])
        if parent is None:
            return None
        strips = parent.strips
    kind, name = data["type"], data["name"]
    channel, start = data["channel"], int(data["content_start"])
    paths = [get_filepath(file) for file in data["files"]]

    if kind == 'SCENE':
        scene = find_datablock(data["uses"]["scene"])
        return scene and strips.new_scene(name, scene, channel, start)
    if kind == 'MOVIE':
        return strips.new_movie(name, paths[0], channel, start)
    if kind == 'SOUND':
        sound = find_datablock(data["uses"]["sound"])
        return sound and strips.new_sound(name, sound.filepath, channel, start)
    if kind == 'IMAGE':
        strip = strips.new_image(name, paths[0], channel, start)
        for file in data["files"][1:]:
            strip.elements.append(file)
        return strip
    if kind == 'META':
        return strips.new_meta(name, channel, start)

    inputs = [editor.strips_all.get(other) for other in data["inputs"]]
    if None in inputs:
        return None
    return strips.new_effect(
        name=name, type=kind, channel=channel, frame_start=start,
        length=max(1, data["content_duration"]),
        **{f"input{index + 1}": other for index, other in enumerate(inputs)})


def _load_settings(strip, current: dict, data: dict, editor):
    if not data["inputs"]:
        for name in SPAN:
            if not same(getattr(strip, name), data[name]):
                setattr(strip, name, data[name])
    for index, name in enumerate(data["inputs"]):
        other = editor.strips_all.get(name)
        if other and getattr(strip, f"input_{index + 1}") != other:
            setattr(strip, f"input_{index + 1}", other)
    for name, uuid in data["uses"].items():
        used = find_datablock(uuid) if uuid else None
        if getattr(strip, name) != used and (used or not uuid):
            setattr(strip, name, used)

    skipped = read_only(type(strip)).union(APART)
    loader = Loader()
    # Writing the trimmed length again shortens a strip without its file.
    loader.load(strip, {
        key: value for key, value in data.items()
        if key not in skipped and not same(current.get(key), value)})
    for name in PLACED:
        if name in data:
            loader.load(getattr(strip, name), data[name])
    strip.select = False


def load_strips(strips_data: dict, scene):
    """Leave the sequencer of a scene with these strips."""
    editor = scene.sequence_editor
    if not strips_data:
        if editor:
            with action_aside(scene):
                scene.sequence_editor_clear()
        return
    if editor is None:
        editor = scene.sequence_editor_create()

    with action_aside(scene):
        for name in editor.strips_all.keys():
            # An effect goes with its inputs, and a meta strip with its strips.
            strip = editor.strips_all.get(name)
            if strip and (name not in strips_data
                          or _outdated(strip, strips_data[name], editor)):
                _strips_of(strip, editor).remove(strip)

    waiting = [data for name, data in strips_data.items()
               if name not in editor.strips_all]
    while waiting:
        left = []
        for data in waiting:
            try:
                if _create(data, editor) is None:
                    left.append(data)
            except (KeyError, RuntimeError, TypeError, ValueError) as e:
                logging.error(f"Strip '{data['name']}' of type {data['type']} "
                              f"not created: {e!r}")
        if len(left) == len(waiting):
            for data in left:
                logging.warning(f"Strip '{data['name']}' not created: "
                                f"what it uses has not arrived")
            break
        waiting = left

    # A strip that lands on another that has not moved yet is sent to another
    # channel, and goes back in the next round.
    for _ in range(3):
        pending = False
        for name, data in strips_data.items():
            strip = editor.strips_all.get(name)
            current = strip and dump_strip(strip)
            if strip and not same(current, data, read_only(type(strip))):
                pending = True
                _load_settings(strip, current, data, editor)
        if not pending:
            break
