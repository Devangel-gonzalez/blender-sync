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

"""The TCP channel of the live updates: messages, broadcaster and receiver.

The bundled ``replication`` wheel only relays a fixed list of command types, so
the live channel is a plain length-prefixed JSON stream over its own port, away
from the porcelain commit/push path.

The background threads only touch sockets and JSON. Every read or write of
``bpy.data`` happens in the main thread: see live_sync.tick.
"""

import collections
import json
import logging
import os
import queue
import socket
import struct
import threading
import time
import zlib

_LEN = struct.Struct("!I")
_encoder = json.JSONEncoder(separators=(",", ":"), check_circular=False)
MAX_MESSAGE_SIZE = 1 * 1024 * 1024
COMPRESS_FROM = 1024  # bytes. Smaller messages travel as plain JSON
# Before the number of a message that replaces the previous one that had it
REPLACES = b"="

SOCKET_TIMEOUT = 1.0  # per-client send timeout on the broadcaster
RECONNECT_INTERVAL = 1.0  # viewer reconnect backoff


class Replacing(dict):
    """A message that makes useless the previous ones with the same number: a
    Client knows without reading them."""

    number = 0


def encode_message(payload: dict) -> bytes:
    """Serialize one message as a 4-byte length prefix plus UTF-8 JSON,
    compressed if it is long.

    The number of a Replacing goes first, out of the JSON."""
    body = _encoder.encode(payload).encode("utf-8")
    if len(body) >= COMPRESS_FROM:
        body = zlib.compress(body, 1)
    if isinstance(payload, Replacing):
        body = REPLACES + _LEN.pack(payload.number) + body
    return _LEN.pack(len(body)) + body


def replaced_by(body: bytes):
    """What tells this message apart from those it does not replace."""
    return body[:len(REPLACES) + _LEN.size]


def decode_message(body: bytes) -> dict:
    if body.startswith(REPLACES):
        body = body[len(replaced_by(body)):]
    if not body.startswith(b"{"):
        try:
            unpacker = zlib.decompressobj()
            body = unpacker.decompress(body, MAX_MESSAGE_SIZE)
        except zlib.error as e:
            raise ValueError(f"live_sync frame not readable ({e})") from e
        if unpacker.unconsumed_tail:
            raise ValueError("live_sync frame too large once decompressed")
    return json.loads(body.decode("utf-8"))


class FrameDecoder:
    """Turn a raw byte stream into complete JSON messages.

    Never assumes one recv() equals one message. With `keep`, those that can be
    replaced are left as they came: reading a whole rig takes a while, and most
    are never used by a viewer that falls behind.
    """

    def __init__(self, keep=False):
        self._keep = keep
        self._buffer = bytearray()

    def feed(self, data: bytes) -> list:
        if not data:
            return []
        self._buffer.extend(data)
        messages = []
        while True:
            if len(self._buffer) < 4:
                break
            length, = _LEN.unpack_from(self._buffer, 0)
            if length > MAX_MESSAGE_SIZE:
                raise ValueError(f"live_sync frame too large ({length} bytes)")
            if len(self._buffer) < 4 + length:
                break
            body = bytes(self._buffer[4:4 + length])
            del self._buffer[:4 + length]
            messages.append(
                body if self._keep and body.startswith(REPLACES)
                else decode_message(body))
        return messages


class LiveSyncBroadcaster:
    """Owns the live sync TCP port and fans messages out to every viewer.

    A single background thread accepts connections and flushes the outbound
    deque as soon as there is something in it; the main thread only ever
    appends to that deque.

    The greeting is the first thing that each viewer receives.
    """

    def __init__(self, port: int, greeting: dict = None):
        self.port = port
        self._greeting = encode_message(greeting) if greeting else b""
        self.joined = 0  # how many viewers have connected so far
        self._listener = None
        self._clients = []
        self._outbound = collections.deque()
        self._pending = threading.Event()  # there is something to send
        self._stop = threading.Event()
        self._thread = None

    @property
    def client_count(self) -> int:
        return len(self._clients)

    @property
    def alive(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self):
        self._listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if os.name == "posix":
            # On Windows this would take a port that another program is using
            self._listener.setsockopt(
                socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._listener.bind(("0.0.0.0", self.port))
        self._listener.listen(16)
        # The loop waits for something to send, not for a viewer to connect.
        self._listener.setblocking(False)
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._service_loop,
            name="multiuser-live-sync-host",
            daemon=True,
        )
        self._thread.start()
        logging.info(f"Live Sync: broadcasting on port {self.port}")

    def broadcast(self, payload: dict):
        """Queue one message for every connected viewer (main thread)."""
        self._outbound.append(encode_message(payload))
        self._pending.set()

    def _service_loop(self):
        while not self._stop.is_set():
            # Without anything to send, look for new viewers this often.
            self._pending.wait(0.1)
            self._pending.clear()
            try:
                conn, _addr = self._listener.accept()
            except BlockingIOError:
                conn = None
            except OSError:
                break

            if conn is not None:
                try:
                    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
                    conn.settimeout(SOCKET_TIMEOUT)
                    conn.sendall(self._greeting)
                except OSError:
                    conn.close()
                else:
                    self._clients.append(conn)
                    self.joined += 1

            while self._outbound:
                chunk = self._outbound.popleft()
                for conn in list(self._clients):
                    try:
                        conn.sendall(chunk)
                    except OSError:
                        # Slow or dead viewer: drop it rather than stall the
                        # fan-out for everyone else.
                        self._drop(conn)

        for conn in list(self._clients):
            self._drop(conn)

    def _drop(self, conn):
        if conn in self._clients:
            self._clients.remove(conn)
        try:
            conn.close()
        except OSError:
            pass

    def stop(self):
        self._stop.set()
        self._pending.set()
        if self._thread is not None:
            self._thread.join(timeout=2.0)
            self._thread = None
        for conn in list(self._clients):
            self._drop(conn)
        if self._listener is not None:
            try:
                self._listener.close()
            except OSError:
                pass
            self._listener = None
        self._outbound.clear()
        logging.info("Live Sync: broadcaster stopped")


class LiveSyncReceiver:
    """Viewer side connection: reads the wire and parks messages on a queue.

    The reader thread never touches bpy - the main thread drains ``inbox``.
    """

    def __init__(self, address: str, port: int):
        self.address = address
        self.port = port
        self.inbox = queue.Queue()
        self._sock = None
        self._stop = threading.Event()
        self._thread = None
        self._connected = False

    @property
    def connected(self) -> bool:
        return self._connected

    @property
    def alive(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self):
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._read_loop,
            name="multiuser-live-sync-client",
            daemon=True,
        )
        self._thread.start()

    def _read_loop(self):
        while not self._stop.is_set():
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(RECONNECT_INTERVAL)
                sock.connect((self.address, self.port))
                sock.settimeout(None)
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError:
                # Host not up yet (or gone): keep retrying in the background.
                try:
                    sock.close()
                except (OSError, UnboundLocalError):
                    pass
                self._connected = False
                time.sleep(RECONNECT_INTERVAL)
                continue

            self._sock = sock
            self._connected = True
            decoder = FrameDecoder(keep=True)
            logging.info(f"Live Sync: connected to {self.address}:{self.port}")

            try:
                while not self._stop.is_set():
                    data = sock.recv(65536)
                    if not data:
                        break
                    for message in decoder.feed(data):
                        self.inbox.put(message)
            except (OSError, ValueError) as e:
                logging.debug(f"Live Sync: connection lost ({e})")
            finally:
                self._connected = False
                try:
                    sock.close()
                except OSError:
                    pass
                self._sock = None

            if not self._stop.is_set():
                time.sleep(RECONNECT_INTERVAL)

    def stop(self):
        self._stop.set()
        sock = self._sock
        if sock is not None:
            try:
                sock.close()
            except OSError:
                pass
        if self._thread is not None:
            self._thread.join(timeout=2.0)
            self._thread = None
        self._connected = False
        logging.info("Live Sync: receiver stopped")
