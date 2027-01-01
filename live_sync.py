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

"""Live Sync engine: what is being edited in the Host, seen in the Client.

The Host streams each step of an edit in progress to every viewer over a
dedicated TCP channel, so viewers see it inside their own looping playback
without their timeline ever being touched. What is final goes apart, as a
commit of the datablock: see handlers.

What can be edited live are the types of the InteractionRegistry. This module
runs them and does not name any: each one is in its own file in ``live/``, and
follows the contract of live.adapter.

Everything here runs in the main thread, driven by ``tick()`` from a
``bpy.app.timers`` callback. The threads of live.transport never touch bpy.
"""

import collections
import logging
import queue
import time

import bpy

from replication.constants import STATE_ACTIVE
from replication.interface import session


from . import interaction_registry
from .live.adapter import CHANNEL, FORMAT, GREETING, IDLE, INTERACTING
from .live.transform import (dragging_keyframes, editing_keyframes,
                             interactive_transform_active, matrices_equal)
from .live.transport import (LiveSyncBroadcaster, LiveSyncReceiver,
                             decode_message, replaced_by)
from .utils import get_version

PORT_OFFSET = 1

TIMER_INTERVAL = 1.0 / 60.0  # main-thread tick rate
# Seconds after a frame change of the playback during which only the next one
# applies what has arrived: see LiveSyncEngine.apply_with_frame.
FRAME_DRAIN_TIMEOUT = 0.25

# Share of its time that a Client gives to applying, at most: with a whole rig
# selected, it would do nothing else. What takes less than QUICK, as some bones,
# never waits, and nothing waits longer than LONGEST_REST.
APPLY_SHARE, QUICK, LONGEST_REST = 1 / 3, 0.005, 0.1
RETRY_INTERVAL = 5.0  # to open the channel again, if its port is not free


def is_host() -> bool:
    """True when this peer is the session Host.

    Live Sync is a Host-only capability: continuous pushing and live streaming
    both flow outward from the Host, while a viewer stays passive.
    """
    try:
        return bool(bpy.context.window_manager.session.is_host)
    except AttributeError:
        return False


class LiveSyncEngine:
    """Owns the transport and both halves of every live type."""

    def __init__(self):
        self.broadcaster = None
        self.receiver = None
        # kind -> the half of each live type that works in each role
        self.hosts, self.clients = {}, {}
        for kind in interaction_registry.INTERACTIONS:
            if interaction_registry.is_active(kind):
                host, client = interaction_registry.resolve_adapters_for(kind)
                self.hosts[kind], self.clients[kind] = host(), client()
        for client in self.clients.values():
            client.peers = tuple(self.clients.values())
        self._is_host = False
        self._endpoint = None
        self._last_tick_error_log = 0.0
        self._last_frame_drain = 0.0
        self._batch = []  # what has arrived and is not applied yet
        self._rest_until = 0.0  # what only moves waits until then
        self._retry_at = None  # when to try to open the channel again
        # Of the Host, for a Client: the format of its messages, None until it
        # is known, and what has to be told to the user about its add-on.
        self._host_format = None
        self._warned = None
        self._notice = None
        self._restart = False  # the connection is a new one

    # -- transport -------------------------------------------------------- #

    @staticmethod
    def _endpoint_for_session():
        """(is_host, address, port) for the current session, or None."""
        if not session or session.state != STATE_ACTIVE:
            return None
        repository = session.repository
        if repository is None or repository.remote is None:
            return None

        port = repository.remote.port + PORT_OFFSET
        address = repository.remote.address
        return is_host(), address, port

    def _sync_transport(self):
        endpoint = self._endpoint_for_session()

        if endpoint is None:
            if self._endpoint is not None:
                self.shutdown()
            self._retry_at = self._warned = None
            return False

        if self._retry_at and time.monotonic() < self._retry_at:
            return False

        is_host, address, port = endpoint
        if self._endpoint == endpoint and self._transport_alive():
            return True

        # Session changed (or the socket died): tear down and re-establish.
        if self._endpoint is not None:
            self.shutdown()

        self._is_host = is_host
        self._endpoint = endpoint
        logging.info(
            f"Live Sync: session endpoint {address}:{port} "
            f"(role={'HOST broadcaster' if is_host else 'VIEWER receiver'})"
        )
        try:
            if is_host:
                self.broadcaster = LiveSyncBroadcaster(port, {
                    "channel": CHANNEL, "action": GREETING,
                    "version": get_version(), "format": FORMAT})
                self.broadcaster.start()
            else:
                self.receiver = LiveSyncReceiver(address, port)
                self.receiver.start()
        except OSError as e:
            if self._retry_at is None:
                logging.warning(
                    f"Live Sync: transport unavailable on {address}:{port} "
                    f"({e}). Trying again every {RETRY_INTERVAL:.0f} s")
            self.shutdown()
            self._retry_at = time.monotonic() + RETRY_INTERVAL
            return False
        self._retry_at = None
        return True

    def _transport_alive(self) -> bool:
        end = self.broadcaster if self._is_host else self.receiver
        return end is not None and end.alive

    # -- main loop -------------------------------------------------------- #

    def tick(self):
        try:
            self._tick()
        except Exception as e:
            # Never let a Live Sync fault tear the whole session down: the
            # Timer base class disconnects on any exception it sees.
            #
            # Logged at WARNING, throttled to one line per second (tick runs at
            # 60 Hz). It used to be logging.debug, which never reaches the
            # session log file at INFO level: a streamer raising on every tick
            # was indistinguishable from one that was simply idle.
            now = time.monotonic()
            if now - self._last_tick_error_log >= 1.0:
                self._last_tick_error_log = now
                logging.warning(
                    f"Live Sync: tick error ({e!r})", exc_info=True)

    def _tick(self):
        if not self._sync_transport():
            return

        settings = self._runtime_settings()
        enabled = bool(getattr(settings, "pose_live_sync", False))

        if self._is_host:
            for host in self.hosts.values():
                if enabled:
                    host.tick(self.broadcaster)
                elif host.state != IDLE:
                    host.stop(self.broadcaster)
            return

        if not enabled:
            self._collect()
            self._batch.clear()
            if not dragging_keyframes():
                self._reset_clients()
        elif (time.monotonic() - self._last_frame_drain
                > FRAME_DRAIN_TIMEOUT):
            self._drain_inbox()
        self._tell()

    def apply_with_frame(self):
        """Apply what has arrived right before the playback evaluates the next
        frame. Between two frames, the one on screen would be evaluated and
        drawn again with another pose, which is seen as a flicker."""
        if self.receiver is not None and getattr(
                self._runtime_settings(), "pose_live_sync", False):
            self._last_frame_drain = time.monotonic()
            self._drain_inbox()

    def _drain_inbox(self):
        """Apply what has arrived, unless the user of this Client is dragging
        keyframes: it is then kept, and applied when they are released."""
        self._collect()
        if dragging_keyframes():
            return
        if self._restart:
            self._reset_clients()
        batch, self._batch = self._batch, []
        for early in (True, False):
            again = self._pending(early)
            chosen = [message for message in batch if self.clients[
                interaction_registry.message_kind(message)].early == early]
            start = time.monotonic()
            if not (early or again) and start < self._rest_until and all(
                    message.get("action") == "update" for message in chosen):
                self._batch = chosen
            elif self._apply(self._coalesce(again + chosen)) and not early:
                self._rest(time.monotonic() - start)

    def put_back(self):
        """Show again what a reload has taken out. At once: Blender may draw
        before the next tick, and it would be seen without it."""
        start = time.monotonic()
        try:
            for early in (True, False):
                self._apply(self._coalesce(self._pending(early)))
        except Exception as e:
            # It would end the session: see tick
            logging.warning(
                f"Live Sync: cannot show it again ({e!r})", exc_info=True)
        self._rest(time.monotonic() - start)

    def _pending(self, early: bool) -> list:
        return [message for client in self.clients.values()
                if client.early == early for message in client.pending()]

    def _apply(self, batch: list) -> bool:
        """Whether there was something to apply."""
        if not batch:
            return False
        kinds = [interaction_registry.message_kind(m) for m in batch]
        clients = [self.clients[kind] for kind in dict.fromkeys(kinds)]
        for client in clients:
            client.start()
        try:
            for kind, message in zip(kinds, batch):
                try:
                    self.clients[kind].apply(message)
                except Exception as e:
                    logging.info(f"Live Sync: bad message ignored ({e!r})")
        finally:
            for client in clients:
                client.finish()
        if logging.getLogger().isEnabledFor(logging.INFO):
            actions = collections.Counter(m.get("action") for m in batch)
            summary = ", ".join(f"{k}={v}" for k, v in sorted(actions.items()))
            logging.info(f"Live Sync: viewer applied {len(batch)} message(s) "
                         f"[{summary}]")
        return True

    def _rest(self, took: float):
        if took > QUICK:
            self._rest_until = time.monotonic() + min(
                LONGEST_REST, took * (1 / APPLY_SHARE - 1))

    def _collect(self):
        """Take what has arrived, one message for each thing."""
        inbox, arrived = self.receiver.inbox, []
        for _ in range(inbox.qsize()):
            try:
                arrived.append(inbox.get_nowait())
            except queue.Empty:
                break

        fresh = []
        for message in self._read(arrived):
            if not isinstance(message, dict):
                continue
            if (message.get("channel") == CHANNEL
                    and message.get("action") == GREETING):
                self._greet(message)
                fresh.clear()
                continue
            # D-55: the InteractionRegistry is the allow-list for live kinds.
            # Legacy pose messages (no "kind") are accepted as pose; unknown or
            # inactive kinds are dropped here, before coalescing and before
            # the applier, so they can never create an overlay or touch the
            # graph.
            if not interaction_registry.accepts(message):
                continue
            if self._host_format is None:
                self._greet({})  # an add-on from before there was a greeting
            if self._host_format == FORMAT:
                fresh.append(message)
        if fresh:
            self._batch = self._coalesce(self._batch + fresh)

    @staticmethod
    def _read(arrived: list) -> list:
        """Read those that came as they were sent, but for the replaced."""
        seen, messages = set(), []
        for message in reversed(arrived):
            if isinstance(message, bytes):
                if replaced_by(message) in seen:
                    continue
                seen.add(replaced_by(message))
                try:
                    message = decode_message(message)
                except ValueError as e:
                    logging.info(f"Live Sync: bad message ignored ({e!r})")
                    continue
            messages.append(message)
        messages.reverse()
        return messages

    @staticmethod
    def _coalesce(batch: list) -> list:
        """One message for each thing, and only the newest update of each. The
        start and end signals keep their order."""
        seen, parts = set(), []
        for message in reversed(batch):
            parts.append(interaction_registry.split(
                message, seen if message.get("action") == "update" else None))
        return [message for part in reversed(parts) for message in part]

    # -- the add-on of the Host ------------------------------------------- #

    def _greet(self, message: dict):
        """The Client has just connected, or connected again: what it was
        showing may have ended meanwhile."""
        self._restart = True
        self._batch.clear()
        # 0, for those that do not say it, is never the current one
        self._host_format = message.get("format") or 0
        theirs = str(message.get("version") or "older"), self._host_format
        ours = get_version(), FORMAT
        if theirs == ours or theirs == self._warned:
            return
        self._warned = theirs
        self._notice = (
            f"Host: {theirs[0]} (live format {theirs[1] or 'unknown'}). "
            f"This Client: {ours[0]} (live format {ours[1]}). "
            + ("Install the same version on both."
               if theirs[1] == FORMAT else
               "You can stay in the session, but what the Host is editing is "
               "not shown live until both have the same version."))
        logging.warning(f"Live Sync: different add-ons. {self._notice}")

    def _tell(self):
        """Show the notice. Never from a handler: a dialog cannot be opened
        while Blender evaluates the scene."""
        notice, self._notice = self._notice, None
        if notice is None or bpy.app.background:
            return
        window = bpy.context.window_manager.windows[0]
        with bpy.context.temp_override(window=window):
            bpy.ops.wm.session_notify_user(
                'INVOKE_DEFAULT', icon='WARNING',
                title="The Host has another version of the add-on",
                message=notice)

    @property
    def sending(self) -> bool:
        """Whether this is the Host and the live channel is on."""
        return self._is_host and self.broadcaster is not None and bool(
            getattr(self._runtime_settings(), "pose_live_sync", False))

    @staticmethod
    def _runtime_settings():
        try:
            return bpy.context.window_manager.session
        except AttributeError:
            return None

    # -- teardown --------------------------------------------------------- #

    def cleanup(self):
        """Take back all that is shown in this Client, for a moment."""
        for client in self.clients.values():
            client.cleanup()

    def _reset_clients(self):
        self._restart = False
        for client in self.clients.values():
            client.reset()

    def shutdown(self):
        for host in self.hosts.values():
            host.reset()
        self._reset_clients()

        if self.broadcaster is not None:
            self.broadcaster.stop()
            self.broadcaster = None
        if self.receiver is not None:
            self.receiver.stop()
            self.receiver = None

        self._batch.clear()
        self._host_format = self._notice = None
        self._endpoint = None
        self._is_host = False


engine = LiveSyncEngine()


def is_streaming() -> bool:
    """True while something is being sent live (state == INTERACTING).

    handlers consults this to suppress porcelain commits during an interactive
    G/R/S (VP-19: zero commits per frame). Unlike pose_stream_active(), it does
    not depend on detecting the modal operator.
    """
    return any(host.state == INTERACTING for host in engine.hosts.values())


def is_live(datablock) -> bool:
    """Whether the live channel is sending the transform of the object."""
    return any(host.state == INTERACTING and host.is_live(datablock)
               for host in engine.hosts.values())


def released() -> dict:
    """Bones that the Host has deselected since the last call: uuid of their
    armature -> names."""
    bones = {}
    if is_host():
        for host in engine.hosts.values():
            bones.update(host.released())
    return bones


def untouched() -> set:
    """Keys of what is where the live channel left it: nobody has moved it in
    this Client since then."""
    return set().union(*(client.untouched()
                         for client in engine.clients.values()))


def is_dragging() -> bool:
    """Whether an operator is moving something step by step in this Blender."""
    return interactive_transform_active() is not None or editing_keyframes()


def reported(datablocks, finished: bool) -> set:
    """uuids of those whose edit is still in course, and that a live type has
    taken care of: they are committed when it is over (see handed_off)."""
    if not engine.sending:
        return set()
    return {datablock.uuid for datablock in datablocks
            if any([host.reported(datablock, finished)
                    for host in engine.hosts.values()])}


def is_holding() -> bool:
    """Whether a live type is taking care of an edit still in course."""
    return any(host.holding for host in engine.hosts.values())


def handed_off() -> set:
    """uuids of what the live types were taking care of and has to be committed
    now."""
    return set().union(*(host.handed_off() for host in engine.hosts.values()))


def cleanup():
    """Take back all that the live channel shows in this Client. It is shown
    again at the next tick."""
    engine.cleanup()


def tick():
    """Main-thread entry point, driven by timers.LiveSyncTimer."""
    engine.tick()


def pose_stream_active():
    """True only while a real drag is in progress, not while merely selected.

    The overlay follows what is selected so that viewers see timeline scrubs,
    and treating a mere selection as an active transform would block porcelain
    for as long as the user has something selected (README 7.8).
    """
    return any(host.transform_active for host in engine.hosts.values())


def invalidate_overlays(reason: str, actions=None):
    """Drop what is shown over those Actions (uuids), or over all of them,
    without restoring it.

    Called by timers.ApplyTimer after an Action is reloaded: the reload rebuilds
    every slot, so the overlay's fcurve wrappers and backed-up values are dead
    and restoring them would overwrite the data that was just applied.
    """
    for client in engine.clients.values():
        client.invalidate_overlays(reason, actions)


def received(uuid: str):
    """The final data of this datablock has just been loaded in this Client."""
    for client in engine.clients.values():
        client.received(uuid)


def shutdown():
    engine.shutdown()
