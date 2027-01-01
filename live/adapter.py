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

"""The contract of a live type (ADR 8.4, D-64).

A live type has two halves, one in the Host and one in the Client. The engine
(live_sync) only knows them through these methods, and finds them in the
InteractionRegistry: to add a type, write both halves and register them there.

Nothing here takes for granted that there are keyframes, an Action or a frame.
What several types need, such as the temporary keyframe (overlay) or following
the selection (transform), is apart, for those that want it.

What is final never travels through here: once the edit ends, it is sent by the
handlers as a commit of the datablock (the durable hand-off of the contract).
"""

CHANNEL = "live_sync"

# Goes up each time that what travels changes. The first thing that a Client
# receives is this number and the version of the add-on of the Host: it applies
# nothing if the number is not its own (SRS 5.7).
FORMAT = 2
GREETING = "hello"

IDLE = "IDLE"
INTERACTING = "INTERACTING"
RESOLVING = "RESOLVING"


class HostAdapter:
    """Watches what is edited in the Host, and sends each step of it."""

    state = IDLE
    # Whether something is being dragged, and not only selected
    transform_active = False
    # Whether it is taking care of a datablock that is not committed yet
    holding = False

    def tick(self, broadcaster):
        """Look for changes, and broadcast them. Called at every tick."""
        raise NotImplementedError

    def reported(self, datablock, finished: bool) -> bool:
        """Blender says that this datablock has changed, and whether an
        operator has just `finished`. Whether the edit is still in course and
        this type takes care of it: it is not committed until `handed_off`."""
        return False

    def handed_off(self) -> set:
        """The uuids of what was being edited and is final now, once."""
        return set()

    def stop(self, broadcaster):
        """Send nothing more, and tell the viewers so."""
        self.reset()

    def reset(self):
        """Forget what was being sent."""
        self.state = IDLE

    def is_live(self, datablock) -> bool:
        """Whether what is sent now is the transform of this datablock."""
        return False

    def released(self) -> dict:
        """Bones deselected since the last call: uuid of their armature ->
        names."""
        return {}


class ClientAdapter:
    """Shows in the Client what arrives, and takes it back when it ends."""

    state = IDLE
    # Whether it changes what the other types show something over
    early = False
    # The Client halves of all the types
    peers = ()

    def apply(self, message: dict):
        """Show a message of this type, or stop showing what it says ended."""
        raise NotImplementedError

    def cleanup(self):
        """Take back all that is shown, leaving everything as it was. It is
        shown again as soon as `pending` is asked for."""
        self.state = IDLE

    def pending(self) -> list:
        """What was taken back and the Host is still sending: the last message
        of each thing, to be applied again."""
        return []

    def reset(self):
        """Take back all that is shown, for good."""
        self.cleanup()

    def invalidate_overlays(self, reason: str, actions=None):
        """The final data has arrived: forget what was shown over it, without
        taking it back. In those Actions (a set of uuids), or everywhere."""

    def untouched(self) -> set:
        """Keys of what is still as it was shown, unedited in this Client."""
        return set()

    def received(self, uuid: str):
        """The final data of this datablock has just been loaded."""

    def lift(self, action, curves: dict):
        """Those curves of the Action, by slot handle, path and index, are
        about to be rewritten: take out what is shown in them. It is then
        pending."""

    def start(self):
        """Several messages that arrived together are about to be applied."""

    def finish(self):
        """They have been. Redraw what Blender does not by itself."""
