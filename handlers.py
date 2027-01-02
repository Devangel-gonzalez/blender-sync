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

import logging
import time

import bpy
from bpy.app.handlers import persistent
from replication import porcelain
from replication.constants import (ADDED, COMMITED, STATE_ACTIVE,
                                   STATE_SYNCING, UP)
from replication.exception import ContextError, NonAuthorizedOperationError
from replication.interface import session

from . import client_undo, live_sync, shared_data, utils
from .bl_types.bl_action import animated_paths
from .bl_types.bl_image import packed_looks_unchanged
from .bl_types.bl_object import keeping_pose, rotation_values
from .bl_types.edits import edits

# Throttles the depsgraph-batch diagnostic in on_scene_update to one line per
# second; the handler itself fires on every evaluated change.
_last_batch_log_ms = 0
# D-60 / OBS-F1D-01: while a bone is merely selected (streaming, not dragging)
# object/armature commits are suppressed for performance. But the FIRST real
# keyframe assigns a brand-new Action to the object; if we never commit the
# object, that Action reference (and its node) never reaches viewers until the
# Host leaves pose mode. Remember the last published Action per object so we
# can commit exactly once when the reference changes, without per-frame cost.
_stream_action_cache = {}

# Turn of the external file read in full, see update_external_dependencies
_external_turn = 0

# Seconds without a frame change before sending what the changes reported.
FRAME_SETTLE_TIME = 0.2
# Seconds that a scene being edited without a rest waits at most to be sent.
SCENE_DRAG_TIME = 1.0
# Seconds that each step of that send may take before letting Blender redraw.
DEFERRED_STEP_TIME = 0.02
# Frame each scene was last evaluated at. Missing: not known, see track_frame.
_evaluated_frames = {}
# uuids reported by the frame changes that are still to be sent, as dict keys.
_deferred = {}
_deferred_scene_graph = False
# Those of them that an undo restored, or that an operator may have changed:
# they are sent as edits.
_edited = set()
# When each scene was last edited, and the first of those edits still to be sent.
_scene_edits = {}
_scene_held_since = None
# Scene that was shown before the undo in course.
_shown_scene = None
_last_frame_change = 0.0

# Objects and armatures reported while something is selected, still to be
# compared with their last commit: uuid -> whether the live channel carries
# their transform.
_reported = {}
# Names of the bones selected in them, which may have been posed.
_posed = {}
# Those of them whose mesh, curve... was sent too: applying the transform
# (Ctrl+A) changes both, and one without the other would be wrong.
_reshaped = set()
_last_report = 0.0
# The one being compared: its uuid and the steps left.
_comparing = None

# What the playback reports at every frame without being edited: its uuids.
_every_frame = None
# Reported by the playback apart from those, still to be sent, as dict keys.
_played = {}
# Last operator that was there the last time something was sent.
_last_operator = None
_undone = False


def sanitize_deps_graph(remove_nodes: bool = False):
    """ Cleanup the replication graph
    """
    if session and session.state == STATE_ACTIVE:
        start = utils.current_milli_time()
        rm_cpt = 0
        for node in session.repository.graph.values():
            node.instance = session.repository.rdp.resolve(node.data)
            if node is None \
                    or (node.state == UP and not node.instance):
                if remove_nodes and live_sync.is_host():
                    try:
                        porcelain.rm(session.repository,
                                     node.uuid,
                                     remove_dependencies=False)
                        logging.info(f"Removing {node.uuid}")
                        rm_cpt += 1
                    except NonAuthorizedOperationError:
                        continue
        logging.info(f"Sanitize took { utils.current_milli_time()-start} ms, removed {rm_cpt} nodes")


def update_external_dependencies():
    """Force external dependencies(files such as images) evaluation 

    It runs on every change in the scene. Reading what a packed image holds
    copies all of it, so only one image is read in full each time, by turns;
    the others are committed as soon as their settings or size differ.
    """
    global _external_turn
    external_types = ['WindowsPath', 'PosixPath', 'Image', 'Sound',
                      'VectorFont']
    nodes_ids = [n.uuid for n in session.repository.graph.values() if n.data['type_id'] in external_types]
    _external_turn += 1
    for index, node_id in enumerate(nodes_ids):
        node = session.repository.graph.get(node_id)
        if node and node.owner == session.repository.username:
            if (node.state == UP
                    and index != _external_turn % len(nodes_ids)
                    and packed_looks_unchanged(node.instance, node.data)):
                continue
            porcelain.commit(session.repository, node_id)
            porcelain.push(session.repository, 'origin', node_id)


def push_animation_dependencies(node):
    """Publish the Action nodes sitting behind an armed datablock.

    Inserting a keyframe reports the *Object* in depsgraph.updates, never the
    Action, and porcelain.commit only queues dependencies still in the ADDED
    state. An Action left in UP holding brand new keys therefore never reaches
    the server, so viewers never see the edit. Walk the dependency graph and
    publish those Actions explicitly. Ownership is still enforced.
    """
    repository = session.repository
    username = repository.username

    for dep_uuid in repository.graph.rbfs_from(node.uuid):
        if dep_uuid == node.uuid:
            continue
        dep = repository.graph.get(dep_uuid)
        if dep is None or (dep.data or {}).get('type_id') != 'Action':
            continue
        if dep.owner != username:
            continue
        try:
            # porcelain.commit only accepts ADDED or UP; porcelain.push only
            # accepts COMMITED unless forced. A node already in COMMITED
            # therefore still pushes on its own, so it is not stranded. Only
            # the remaining states need force to get back to UP.
            #
            # Forcing unconditionally is not free: it makes porcelain send the
            # whole node instead of the delta commit, and every such payload
            # makes each viewer rebuild the Action through BlAction.load, which
            # destroys the temporary keyframe the pose streamer just wrote.
            # Scrubbing the Host timeline then wiped the viewer's overlay on
            # every frame.
            stranded = dep.state not in (ADDED, UP, COMMITED)
            if stranded:
                # porcelain.commit refuses this state with a warning that never
                # names the state, so record the one that actually blocked it.
                logging.warning(
                    f"Animation dep {dep_uuid} is stranded in state "
                    f"{dep.state}; forcing it back to UP")
            state_before = dep.state
            porcelain.commit(repository, dep_uuid)
            if dep.state != state_before:
                # commit only moves the state when it found a real diff, so
                # this is one line per genuine Action edit and none while idle.
                # Moving a keyframe that never reaches viewers shows up here as
                # the absence of a line, which is what makes it diagnosable.
                logging.info(
                    f"Live Sync: committed Action {dep_uuid} "
                    f"(state {state_before} -> {dep.state})")
            porcelain.push(repository, 'origin', dep_uuid, force=stranded)
        except ReferenceError:
            logging.debug(f"Reference error on animation dep {dep_uuid}")
        except ContextError as e:
            logging.debug(e)
        except Exception as e:
            logging.error(e)


def can_publish(node, username: str, host_peer: bool) -> bool:
    """Whether this peer may commit and push the node.

    DD-51: rights/COMMON are gone. The Host owns every datablock
    (porcelain.add defaults to repository.username) and is the only peer that
    publishes; the Client is a passive receiver (README 1.4) that never commits
    or pushes. Ownership is the Host's username, so the rule reduces to role +
    owner. The old COMMON / bl_check_common branches let a viewer publish
    Collections and Actions, which tore the Host's objects down; they are gone.
    """
    if node is None:
        return False
    if not host_peer:
        return False
    return node.owner == username


@persistent
def on_scene_update(scene):
    """Forward blender depsgraph update to replication"""
    
    # ==========================================
    # BLOQUEO SELECTIVO DURANTE ARRASTRE INTERACTIVO
    # ==========================================
    # Solo bloquear TODO si hay un arrastre interactivo real detectado
    dragging = live_sync.interactive_transform_active() is not None
    
    if dragging:
        if session and session.state == STATE_ACTIVE:
            live_sync.reported(reported_datablocks(
                bpy.context.view_layer.depsgraph), finished=False)
        return
    # ==========================================
    
    
    if session and session.state == STATE_ACTIVE:
        blender_depsgraph = bpy.context.view_layer.depsgraph
        dependency_updates = [u for u in blender_depsgraph.updates]
        incoming_updates = shared_data.session.applied_updates

        if not live_sync.is_host():
            find_own_edits(blender_depsgraph)

        # Diagnostic: what Blender actually reports
        global _last_batch_log_ms
        now_ms = utils.current_milli_time()
        if dependency_updates and now_ms - _last_batch_log_ms >= 1000:
            _last_batch_log_ms = now_ms
            logging.info(
                "Live Sync: depsgraph batch " + ", ".join(sorted({
                    f"{type(u.id).__name__}:{getattr(u.id, 'name', '?')}"
                    for u in dependency_updates
                })))

        # Updates we caused ourselves by applying remote data
        distant_uuids = set()
        local_uuids = set()
        for update in dependency_updates:
            # What was evaluated may have been copied before it got its uuid
            update_uuid = getattr(
                getattr(update.id, 'original', update.id), 'uuid', None)
            if update_uuid is None:
                continue
            if update_uuid in incoming_updates:
                incoming_updates.remove(update_uuid)
                distant_uuids.add(update_uuid)
            else:
                local_uuids.add(update_uuid)

        # Diagnostic for Actions
        for update in dependency_updates:
            if not isinstance(update.id, bpy.types.Action):
                continue
            action_id = getattr(update.id, 'original', update.id)
            action_uuid = getattr(action_id, 'uuid', None)
            if not action_uuid:
                logging.info(
                    f"Live Sync: Action '{update.id.name}' rejected - no uuid "
                    f"stamped on it")
            elif action_uuid in distant_uuids:
                logging.info(
                    f"Live Sync: Action {action_uuid} rejected - marked as a "
                    f"remote echo")
            else:
                action_node = session.repository.graph.get(action_uuid)
                if action_node is None:
                    logging.info(
                        f"Live Sync: Action {action_uuid} rejected - not a node "
                        f"in the replication graph")
                else:
                    if action_node.owner != session.repository.username:
                        logging.info(
                            f"Live Sync: Action {action_uuid} rejected - owner "
                            f"is '{action_node.owner}', not "
                            f"'{session.repository.username}'")

        if distant_uuids:
            logging.debug(f"Ignoring distant update of {sorted(distant_uuids)}")
            if not local_uuids:
                return

        scene_graph_changed = any(
            getattr(u.id, "uuid", None)
            and isinstance(u.id, (bpy.types.Scene, bpy.types.Collection))
            for u in dependency_updates)

        if frame_changed(scene):
            if live_sync.is_host():
                defer(local_uuids, scene_graph_changed)
            return

        # A slider of the Graph Editor, such as Breakdown
        sliding = live_sync.is_host() and live_sync.is_dragging()
        finished = not sliding and operator_finished()
        datablocks = [u.id.original for u in reversed(dependency_updates)]
        held = live_sync.reported(datablocks, finished)
        if held or sliding:
            # The rest is what those keyframes move. Reading it at each step,
            # meshes included, takes longer than the step itself.
            defer(local_uuids - held, scene_graph_changed)
            return
        dragged = dragged_scenes(datablocks)
        if dragged:
            defer(dragged, scene_graph_changed)
            datablocks = [datablock for datablock in datablocks
                          if getattr(datablock, 'uuid', None) not in dragged]
        publish(datablocks + new_scenes(), distant_uuids)
        publish_scene_graph(scene_graph_changed)


def reported_datablocks(depsgraph) -> list:
    return [update.id.original for update in depsgraph.updates]


def publish_handed_off(uuids):
    """Commit what the live channel was taking care of, once it is final."""
    for uuid in uuids:
        node = session.repository.graph.get(uuid)
        if node and node.instance:
            publish([node.instance])


def dragged_scenes(datablocks) -> set:
    """uuids of the scenes among these that were already edited a moment ago.

    Dragging a slider, such as that of the frame range, edits the scene at
    every step, and each Client would load it whole as many times."""
    global _scene_held_since
    if not live_sync.is_host():
        return set()
    now = time.monotonic()
    dragged = set()
    for scene in datablocks:
        if (not isinstance(scene, bpy.types.Scene) or not scene.uuid
                or is_copied_scene(scene)):
            continue
        if now - _scene_edits.get(scene.uuid, 0.0) < FRAME_SETTLE_TIME:
            dragged.add(scene.uuid)
            if _scene_held_since is None:
                _scene_held_since = now
        _scene_edits[scene.uuid] = now
    return dragged


def is_copied_scene(datablock) -> bool:
    """Whether this scene was made from another one: Blender copies the uuid of
    the current scene to a new one, also if the new one is empty."""
    if not isinstance(datablock, bpy.types.Scene) or not datablock.uuid:
        return False
    node = session.repository.graph.get(datablock.uuid)
    return node is not None and node.instance != datablock and any(
        scene != datablock and scene.uuid == datablock.uuid
        for scene in bpy.data.scenes)


def new_scenes() -> list:
    """Blender does not report a scene when it is created or copied, only when
    its settings or its collections change."""
    if not live_sync.is_host():
        return []
    return [scene for scene in bpy.data.scenes
            if session.repository.graph.get(scene.uuid) is None
            or is_copied_scene(scene)]


def enter_host_scene() -> bool:
    """Show the scene that the Host is in, at its frame, and drop the empty one
    that is left of the file of a Client. False if any of it is not here yet.

    Only when connecting (D-65): nothing else moves the playhead of a Client."""
    host = next((user for user in session.online_users.values()
                 if user.get('authoritative')), None)
    metadata = (host.get('metadata') or {}) if host else {}
    name, frame = metadata.get('scene_current'), metadata.get('frame_current')
    graph = session.repository.graph
    scene = next((node.instance for node in graph.values()
                  if isinstance(node.instance, bpy.types.Scene)
                  and node.data.get('name') == name), None)
    if scene is None or frame is None:
        return False

    left = set()
    for window in bpy.context.window_manager.windows:
        left.add(window.scene)
        window.scene = scene
    for old in left - {scene}:
        editor = old.sequence_editor
        if not (graph.get(old.uuid) or old.collection.all_objects
                or old.collection.children or editor and editor.strips):
            bpy.data.scenes.remove(old)
    if scene.frame_current != frame:
        scene.frame_set(frame)
    show_playhead()
    return True


def show_playhead():
    """Centre on the playhead the Dope Sheets, timelines and Graph Editors that
    are open in this Blender, as numpad 0 does."""
    if bpy.app.background:
        # Nothing to see, and Blender crashes moving the view of a Dope Sheet
        return
    views = {'DOPESHEET_EDITOR': bpy.ops.action, 'GRAPH_EDITOR': bpy.ops.graph}
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            region = next((region for region in area.regions
                           if region.type == 'WINDOW'), None)
            if area.type not in views or region is None:
                continue
            try:
                with bpy.context.temp_override(
                        window=window, area=area, region=region):
                    views[area.type].view_frame()
            except (RuntimeError, TypeError) as e:
                logging.debug(f"Cannot show the playhead: {e!r}")


def publish(datablocks, distant_uuids=()):
    """Commit and push the given datablocks, if they changed."""
    # Resolved once per batch
    host_peer = live_sync.is_host()
    streaming = live_sync.is_streaming()

    reported, sent = [], set()

    # Main processing loop
    for original_obj in datablocks:
        if is_copied_scene(original_obj):
            original_obj.uuid = ""
        update_uuid = getattr(original_obj, 'uuid', None)
        if update_uuid:
            if update_uuid in distant_uuids:
                continue

            node = session.repository.graph.get(update_uuid)
            if not node:
                continue

            if can_publish(node, session.repository.username, host_peer):
                logging.debug(f"Evaluate {original_obj.name}")

                # ==========================================
                # FILTRO SELECTIVO POR TIPO DE DATABLOCK
                # ==========================================
                # A pose is not final (SRS 5.4), also with no bone selected.
                if streaming or getattr(original_obj, 'pose', None):
                    # Durante streaming activo:
                    # - BLOQUEAR commits de Armaduras y Objects (rendimiento)
                    # - PERMITIR commits de Actions (keyframes)
                    obj_type = getattr(original_obj, 'type', None)
                    is_action = isinstance(original_obj, bpy.types.Action)
                    is_armature = obj_type == 'ARMATURE' or isinstance(original_obj, bpy.types.Armature)
                    is_object = isinstance(original_obj, bpy.types.Object)

                    if is_armature or is_object:
                        # Suppress per-frame object commits while streaming
                        # (performance), BUT publish when the object's Action
                        # reference OR its governing slot changes, or when the
                        # Action is not yet a node in the graph. Covers:
                        #  - B: first real keyframe creates a new Action;
                        #  - C: existing Action with action_slot=None gets its
                        #    first slot / first keyframes (reference unchanged).
                        # Without this the new/updated Action never reaches
                        # viewers until pose mode ends (OBS-F1D-01 / VP-23 B,C).
                        # Any other edit is looked for later: see
                        # publish_edits.
                        ad = getattr(original_obj, 'animation_data', None)
                        cur = getattr(ad, 'action', None) if ad is not None else None
                        if cur is None:
                            # No Action: nothing to hand off (scenario A).
                            reported.append(original_obj)
                            continue
                        cur_uuid = getattr(cur, 'uuid', None)
                        slot_handle = getattr(ad, 'action_slot_handle', None)
                        key = (cur_uuid, slot_handle)
                        unregistered = bool(cur_uuid) and \
                            session.repository.graph.get(cur_uuid) is None
                        if _stream_action_cache.get(update_uuid) == key and not unregistered:
                            logging.debug(
                                f"Live Sync: skipping commit for "
                                f"{'armature' if is_armature else 'object'} "
                                f"'{getattr(original_obj, 'name', '?')}' "
                                f"while streaming (Action/slot unchanged)")
                            reported.append(original_obj)
                            continue
                        _stream_action_cache[update_uuid] = key
                        logging.info(
                            f"Live Sync: Action reference/slot changed on "
                            f"'{getattr(original_obj, 'name', '?')}' while "
                            f"streaming; publishing object + Action deps")
                        try:
                            porcelain.commit(session.repository, node.uuid)
                            porcelain.push(session.repository, 'origin', node.uuid)
                            push_animation_dependencies(node)
                        except ReferenceError:
                            logging.debug(f"Reference error {node.uuid}")
                        except ContextError as e:
                            logging.debug(e)
                        except Exception as e:
                            logging.error(e)
                        continue

                # ==========================================

                _reported.pop(update_uuid, None)
                if send(node):
                    sent.add(update_uuid)
            else:
                continue
        elif isinstance(original_obj, bpy.types.Scene):
            if host_peer:
                scene = bpy.data.scenes.get(original_obj.name)
                scn_uuid = porcelain.add(session.repository, scene)
                porcelain.commit(session.repository, scn_uuid)
                porcelain.push(session.repository, 'origin', scn_uuid)

    for datablock in reported:
        report(datablock)
    if sent and _reported:
        _reshaped.update(uuid for uuid in _reported if data_uuid(
            session.repository.graph[uuid].instance) in sent)


def is_same_scene(node) -> bool:
    """Whether the scene is as in its last commit.

    A click that selects something already reports the scene, and committing it
    looks for each file of its strips among all the datablocks."""
    if not isinstance(node.instance, bpy.types.Scene):
        return False
    return session.repository.rdp.dump(
        node.instance, stamp_uuid=node.uuid) == node.data


def send(node) -> bool:
    """Commit and push a datablock. Whether it had changed."""
    if node.state != UP or is_same_scene(node):
        return False
    committed = False
    try:
        state_before = node.state
        porcelain.commit(session.repository, node.uuid)
        committed = node.state != state_before
        if committed:
            logging.info(
                f"Live Sync: committed "
                f"{(node.data or {}).get('type_id')} "
                f"{node.uuid} "
                f"(state {state_before} -> {node.state})")
        porcelain.push(session.repository,
                       'origin', node.uuid)
    except ReferenceError:
        logging.debug(f"Reference error {node.uuid}")
    except ContextError as e:
        logging.debug(e)
    except Exception as e:
        logging.error(e)
    return committed


def report(datablock):
    """Have the datablock compared with its last commit, once Blender rests.

    Blender does not tell a pose from an edit of the object (SRS 6.1)."""
    global _last_report, _comparing
    uuid = datablock.uuid
    _reported[uuid] = _reported.get(uuid, False) or live_sync.is_live(datablock)
    if getattr(datablock, 'mode', None) == 'POSE':
        _posed.setdefault(uuid, set()).update(
            bone.name for bone in datablock.pose.bones if bone.select)
    _last_report = time.monotonic()
    if _comparing and _comparing[0] == uuid:
        _comparing = None
    if not bpy.app.timers.is_registered(publish_edits):
        bpy.app.timers.register(
            publish_edits, first_interval=FRAME_SETTLE_TIME)


def report_released():
    """Have the bones just deselected compared with their last commit.

    Blender may tell an edit only once its bone is not selected any more, when
    both are quick, and nothing says how long it takes. What counts is how the
    bone is when it is deselected."""
    if not session or session.state != STATE_ACTIVE:
        return
    for uuid, bones in live_sync.released().items():
        node = session.repository.graph.get(uuid)
        try:
            if node and node.instance:
                report(node.instance)
                _posed.setdefault(uuid, set()).update(bones)
        except ReferenceError:
            logging.debug(f"Reference error {uuid}")


def publish_edits():
    """Timer: send the reported objects that were edited, not only posed or
    moved, comparing them in short steps."""
    global _comparing
    if not session or session.state != STATE_ACTIVE:
        forget_reported()
        return None

    remaining = (max(_last_report, _last_frame_change) + FRAME_SETTLE_TIME
                 - time.monotonic())
    if remaining > 0:
        return remaining
    if (any(uuid not in _scene_edits for uuid in _deferred)
            or live_sync.is_dragging()):
        return FRAME_SETTLE_TIME

    start = time.monotonic()
    while _reported:
        if _comparing is None:
            uuid = next_reported()
            if uuid is None:
                return FRAME_SETTLE_TIME
            node = session.repository.graph.get(uuid)
            if not node or not node.instance or not node.data:
                del _reported[uuid]
                _posed.pop(uuid, None)
                continue
            _comparing = (uuid, edits(
                node.instance, node.data,
                _reported[uuid] and uuid not in _reshaped,
                _posed.get(uuid, ())))
        uuid, steps = _comparing
        try:
            edited = next(steps, None)
        except Exception as e:
            # Reading it failed: committing it says what is wrong with it.
            logging.debug(f"Cannot compare {uuid}: {e!r}")
            edited = True
        if edited is not False:
            live = _reported.pop(uuid) and uuid not in _reshaped
            _reshaped.discard(uuid)
            _comparing = None
            node = session.repository.graph.get(uuid)
            if edited and node:
                send_edit(node, live, _posed.get(uuid, ()))
            _posed.pop(uuid, None)
        if time.monotonic() - start > DEFERRED_STEP_TIME:
            return 0.0
    return None


def next_reported():
    """The next to compare, armatures first. Not one being edited, which can't
    be read: it waits."""
    waiting = None
    for uuid in _reported:
        node = session.repository.graph.get(uuid)
        instance = node.instance if node else None
        try:
            if isinstance(instance, bpy.types.Armature):
                if not instance.is_editmode:
                    return uuid
            elif instance is None or instance.mode != 'EDIT':
                waiting = waiting or uuid
        except ReferenceError:
            return uuid
    return waiting


def send_edit(node, live: bool, posed):
    with keeping_pose(node.uuid, transform=live, posed=posed,
                      animated=animated_paths(node.instance)):
        if send(node) and isinstance(node.instance, bpy.types.Armature):
            _reshaped.update(
                uuid for uuid in _reported
                if data_uuid(session.repository.graph[uuid].instance)
                == node.uuid)


def data_uuid(datablock):
    """The uuid of the mesh, curve, armature... that an object shows."""
    try:
        return getattr(getattr(datablock, 'data', None), 'uuid', None)
    except ReferenceError:
        return None


def forget_reported():
    global _comparing
    _reported.clear()
    _posed.clear()
    _reshaped.clear()
    _comparing = None


def publish_scene_graph(scene_graph_changed: bool):
    """Drop the nodes that nothing uses any more and send the changed files."""
    if scene_graph_changed:
        porcelain.purge_orphan_nodes(session.repository)

    if live_sync.is_host():
        update_external_dependencies()


def frame_changed(scene) -> bool:
    """Whether the update being handled comes from a change of frame."""
    global _last_frame_change
    frame = scene.frame_current_final
    known = _evaluated_frames.get(scene.name, frame)
    _evaluated_frames[scene.name] = frame
    if known == frame:
        return False
    _last_frame_change = time.monotonic()
    return True


@persistent
def track_frame(scene, depsgraph=None):
    """Playback, and scripts that set the frame, only call frame_change_post.
    Without this, the next edit would pass for a change of frame."""
    _evaluated_frames[scene.name] = scene.frame_current_final
    if not (depsgraph and session and session.state == STATE_ACTIVE):
        return
    if not live_sync.is_host():
        find_own_edits(depsgraph)
    elif is_playing():
        find_played_edits(depsgraph)


@persistent
def apply_live(*_):
    if (session and session.state == STATE_ACTIVE
            and not live_sync.is_host() and is_playing()):
        live_sync.engine.apply_with_frame()


def is_playing() -> bool:
    manager = bpy.context.window_manager
    return bool(manager) and any(
        window.screen.is_animation_playing for window in manager.windows)


def operator_finished() -> bool:
    """Whether an operator that can edit something, or an undo, has finished
    since the last call."""
    global _undone
    undone, _undone = _undone, False
    return bool(finished_operators()) or undone


def finished_operators() -> list:
    """Names of the operators that can edit something and have finished since
    the last call."""
    global _last_operator
    known, _last_operator = _last_operator, None
    names = []
    for operator in reversed(bpy.context.window_manager.operators):
        pointer = operator.as_pointer()
        _last_operator = _last_operator or pointer
        if pointer == known:
            break
        if 'select' not in operator.bl_idname.lower():
            names.append(operator.bl_idname)
    return names


def find_own_edits(depsgraph):
    """Remember what is edited in a Client, for the next undo."""
    client_undo.note_updates(depsgraph)
    client_undo.note_operators(finished_operators())


def find_played_edits(depsgraph):
    """Blender evaluates most of the edits made during the playback along with
    the next frame, and only reports them there, among all that is animated.

    What is not reported at every frame was edited. For the rest, only that an
    operator has finished tells that it may have been."""
    global _every_frame
    if live_sync.is_dragging():
        live_sync.reported(reported_datablocks(depsgraph), finished=False)
        return
    updated = {uuid for uuid in (getattr(update.id.original, 'uuid', None)
                                 for update in depsgraph.updates) if uuid}
    if _every_frame is None:
        _every_frame = set(updated)
    _every_frame &= updated
    _played.update(dict.fromkeys(updated - _every_frame))
    if operator_finished():
        defer_edits(_every_frame, of_selected=True)
    if _played and not bpy.app.timers.is_registered(publish_played):
        bpy.app.timers.register(publish_played, first_interval=0.0)


def publish_played():
    """Timer: send what the playback reported apart from what is animated."""
    if not session or session.state != STATE_ACTIVE:
        _played.clear()
        return None
    if live_sync.is_dragging():
        return FRAME_SETTLE_TIME

    graph = session.repository.graph
    nodes = [node for node in map(graph.get, _played)
             if node and node.instance]
    _played.clear()
    known = [(node, node.data) for node in nodes]
    try:
        scene_graph_changed = any(
            isinstance(node.instance, (bpy.types.Scene, bpy.types.Collection))
            for node in nodes)
        held = live_sync.reported(
            [node.instance for node in nodes], finished=False)
        publish([node.instance for node in nodes if node.uuid not in held]
                + new_scenes())
        publish_scene_graph(scene_graph_changed)
    except ReferenceError as e:
        logging.debug(f"Reference error in the edits of the playback: {e}")
    if _every_frame is not None:
        # It is now animated too, or moves with something that is.
        _every_frame.update(node.uuid for node, data in known
                            if node.data is data)
    return None


def defer_edits(uuids, of_selected=False):
    """Have what the playback reports at every frame compared with its last
    commit. `of_selected`: of the objects, only those that are selected, as
    comparing all of them takes long."""
    chosen = {obj.uuid for obj in bpy.context.view_layer.objects
              if obj.select_get() or obj.mode != 'OBJECT'} \
        if of_selected else uuids
    others = []
    for uuid in uuids:
        node = session.repository.graph.get(uuid)
        if not node or not node.instance:
            continue
        if not isinstance(node.instance,
                          (bpy.types.Object, bpy.types.Armature)):
            others.append(uuid)
        elif uuid in chosen or isinstance(node.instance, bpy.types.Armature):
            report(node.instance)
    _edited.update(others)
    defer(others, scene_graph_changed=False)


@persistent
def keep_received(*_):
    """An undo in a Client goes back to a step that is the same as now.

    The history of Blender does not know what arrives from the Host. Going back
    in it would lose that, and leave what it keeps pointing at datablocks that
    are no longer there, which crashes Blender. What was edited here is undone
    apart: see client_undo."""
    if (session and session.state == STATE_ACTIVE
            and not live_sync.is_host()):
        client_undo.note_operators(finished_operators())
        client_undo.note_live()
        # The temporary keyframes come back right after
        live_sync.cleanup()
        for _ in range(2):
            bpy.ops.ed.undo_push(message="Multiuser")


@persistent
def undo_own_edit(*_):
    if (session and session.state == STATE_ACTIVE
            and not live_sync.is_host()):
        client_undo.undo()


@persistent
def forget_played(*_):
    global _every_frame
    _every_frame = None


@persistent
def finish_played(*_):
    """The playback has ended: send any edit that it did not tell apart, such
    as those of the properties of something animated."""
    if (_every_frame and session and session.state == STATE_ACTIVE
            and live_sync.is_host()):
        defer_edits(_every_frame)
    forget_played()


def defer(uuids, scene_graph_changed: bool):
    """Leave the datablocks to be sent once the frame stops changing, or the
    keyframes that are being dragged are dropped.

    A change of frame reports everything that is animated, and reading all of
    it takes several times longer than the frame itself. The live channel does
    not wait: it already sends the selected bones and the frame."""
    global _deferred_scene_graph
    _deferred.update(dict.fromkeys(uuids))
    _deferred_scene_graph |= scene_graph_changed
    if not bpy.app.timers.is_registered(publish_deferred):
        bpy.app.timers.register(
            publish_deferred, first_interval=FRAME_SETTLE_TIME)


def publish_deferred():
    """Timer: send what the changes of frame left pending, in short steps."""
    global _deferred_scene_graph, _scene_held_since
    if not session or session.state != STATE_ACTIVE:
        forget_deferred()
        return None

    now = time.monotonic()
    remaining = _last_frame_change + FRAME_SETTLE_TIME - now
    if _scene_held_since is not None:
        remaining = max(remaining, min(
            max(_scene_edits.values()) + FRAME_SETTLE_TIME,
            _scene_held_since + SCENE_DRAG_TIME) - now)
    if remaining > 0:
        return remaining
    if live_sync.is_dragging() or live_sync.is_holding():
        return FRAME_SETTLE_TIME

    start = time.monotonic()
    while _deferred:
        uuid, _ = _deferred.popitem()
        node = session.repository.graph.get(uuid)
        try:
            if node and node.instance and (
                    uuid in _edited or not only_animated(node)):
                publish([node.instance])
        except ReferenceError:
            logging.debug(f"Reference error {uuid}")
        _edited.discard(uuid)
        if time.monotonic() - start > DEFERRED_STEP_TIME:
            return 0.0

    _scene_held_since = None
    changed, _deferred_scene_graph = _deferred_scene_graph, False
    publish_scene_graph(changed)
    return None


def forget_deferred():
    global _deferred_scene_graph, _scene_held_since
    _deferred.clear()
    _edited.clear()
    _scene_edits.clear()
    _scene_held_since = None
    _deferred_scene_graph = False


def only_animated(node) -> bool:
    """Whether the frame is all that changed in an object, as far as it can be
    told without reading it whole: weights and poses take long to read.

    The peers have the same animation, so they do not need its result. An edit
    of the object was already sent when it was made."""
    obj = node.instance
    if not isinstance(obj, bpy.types.Object):
        return False
    animation = obj.animation_data
    if animation and (animation.action or animation.nla_tracks
                      or animation.drivers):
        return True
    transforms = (node.data or {}).get('transforms') or {}
    return (transforms.get('matrix_basis') == [
        list(row) for row in obj.matrix_basis]
            and transforms.get('rotation') == rotation_values(obj))


@persistent
def keep_shown_scene(dummy):
    global _shown_scene
    _shown_scene = bpy.context.scene.name if bpy.context.scene else None


@persistent
def resolve_deps_graph(dummy):
    """Resolve deps graph

    Temporary solution to resolve each node pointers after a Undo.
    A future solution should be to avoid storing dataclock reference...

    """
    global _comparing, _undone
    # An undo can move the frame, and what it restores has to be sent.
    _evaluated_frames.clear()
    _undone = True
    # The datablocks are other ones now.
    _comparing = None

    if session and session.state == STATE_ACTIVE:
        sanitize_deps_graph(remove_nodes=True)
        scene = bpy.context.scene
        if live_sync.is_host() and scene and scene.name != _shown_scene:
            # What was undone is in a scene that is no longer shown, and
            # Blender only reports the one that is.
            uuids = list(session.repository.graph.keys())
            _edited.update(uuids)
            defer(uuids, scene_graph_changed=True)


@persistent
def load_pre_handler(dummy):
    if session and session.state in [STATE_ACTIVE, STATE_SYNCING]:
        bpy.ops.wm.session_quit()


@persistent
def update_client_frame(scene):
    if session and session.state == STATE_ACTIVE:
        porcelain.update_user_metadata(session.repository, {
            'frame_current': scene.frame_current
        })


def register():
    bpy.app.handlers.undo_pre.append(keep_shown_scene)
    bpy.app.handlers.undo_pre.append(keep_received)
    bpy.app.handlers.redo_pre.append(keep_shown_scene)
    bpy.app.handlers.redo_pre.append(keep_received)
    bpy.app.handlers.undo_post.append(resolve_deps_graph)
    bpy.app.handlers.undo_post.append(undo_own_edit)
    bpy.app.handlers.redo_post.append(resolve_deps_graph)

    bpy.app.handlers.load_pre.append(load_pre_handler)
    bpy.app.handlers.frame_change_pre.append(update_client_frame)
    bpy.app.handlers.frame_change_pre.append(apply_live)
    bpy.app.handlers.frame_change_post.append(track_frame)
    bpy.app.handlers.animation_playback_pre.append(forget_played)
    bpy.app.handlers.animation_playback_post.append(finish_played)


def unregister():
    bpy.app.handlers.undo_pre.remove(keep_shown_scene)
    bpy.app.handlers.undo_pre.remove(keep_received)
    bpy.app.handlers.redo_pre.remove(keep_shown_scene)
    bpy.app.handlers.redo_pre.remove(keep_received)
    bpy.app.handlers.undo_post.remove(resolve_deps_graph)
    bpy.app.handlers.undo_post.remove(undo_own_edit)
    bpy.app.handlers.redo_post.remove(resolve_deps_graph)

    bpy.app.handlers.load_pre.remove(load_pre_handler)
    bpy.app.handlers.frame_change_pre.remove(update_client_frame)
    bpy.app.handlers.frame_change_pre.remove(apply_live)
    bpy.app.handlers.frame_change_post.remove(track_frame)
    bpy.app.handlers.animation_playback_pre.remove(forget_played)
    bpy.app.handlers.animation_playback_post.remove(finish_played)
