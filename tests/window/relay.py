"""Stand between hollow and the display server, and change one message or be slow.

    python3 -I relay.py refuse|cut|slow|still|unheard|watch SOCKET PROGRAM ARGUMENT...

refuse    the copy names a press that never was, so the server refuses it
cut       the second piece of a paste becomes the server's word that there is nothing more, for want of memory
slow      what hollow says is taken at five million bytes a second, as by a server that has much to do
still     hollow is never told to draw again, so its first picture stays
unheard   hollow is not told that it has the keyboard, as when something else has it

watch     nothing is changed

With `watch`, SOCKET.heard has a line for each picture that hollow sends, and one for each answer to a new size or state. With `still`
and `unheard` it says in which order the server gave the keyboard and asked for the next picture.

The bytes are those of gen/doc/link.md and gen/doc/clipboard.md of horizon: a message has its size, the object, the kind and
a number, four bytes each, and then its values.
"""
import os
import socket
import struct
import subprocess
import sys
import threading
import time

what, path, *program = sys.argv[1:]
listener = socket.socket(socket.AF_UNIX)
listener.bind(path)
listener.listen(1)
child = subprocess.Popen(program, env={**os.environ, "HORIZON_SOCKET": path})
near, _ = listener.accept()
far = socket.socket(socket.AF_UNIX)
far.connect(os.environ["HORIZON_SOCKET"])
clipboard = paste = pieces = core = surface = seat = keyboard = given = 0


def from_hollow(m, thing, kind):
    global paste, surface
    if thing == core != 0 and kind == 1:
        surface = struct.unpack_from("<I", m, 16)[0]
    if what == "watch" and thing == surface != 0 and kind in (1, 5):
        with open(path + ".heard", "a") as f:
            f.write("picture\n" if kind == 1 else "answer\n")
    if thing == clipboard != 0 and kind == 2:
        paste = struct.unpack_from("<I", m, 16)[0]
    if thing == clipboard != 0 and kind == 1 and what == "refuse":
        return m[:24] + struct.pack("<Q", 1) + m[32:]
    return m


def from_server(m, thing, kind):
    global clipboard, pieces, core, seat, keyboard, given
    if thing == 1 and kind == 1 and m[20:24] == b"core":
        core = struct.unpack_from("<I", m, 28)[0]
    if thing == core != 0 and kind == 2:
        seat = struct.unpack_from("<I", m, 16)[0]
    if thing == seat != 0 and kind == 2:
        keyboard = struct.unpack_from("<I", m, 16)[0]
    if what in ("still", "unheard"):
        now = "frame" if thing == surface != 0 and kind == 2 else "keyboard" if thing == keyboard != 0 and kind == 1 else ""
        if now:
            with open(path + ".heard", "a") as f:
                f.write(now + "\n")
        if now == {"still": "frame", "unheard": "keyboard"}[what]:
            return b""
        # What was left out leaves no gap in the numbers.
        given += 1
        m = m[:12] + struct.pack("<I", given) + m[16:]
    if thing == 1 and kind == 1 and m[20:29] == b"clipboard":
        clipboard = struct.unpack_from("<I", m, 36)[0]
    if thing == paste != 0 and kind == 2:
        pieces += 1
        if pieces == 2 and what == "cut":
            return struct.pack("<IIII", 24, thing, 3, struct.unpack_from("<I", m, 12)[0]) + struct.pack("<II", 2, 0)
    return m


def carry(a, b, change):
    have = b""
    try:
        while some := a.recv(65536):
            have += some
            if what == "slow" and a is near:
                time.sleep(len(some) / 5e6)
            while len(have) >= 16 and len(have) >= (size := struct.unpack_from("<I", have)[0]):
                m, have = have[:size], have[size:]
                b.sendall(change(m, *struct.unpack_from("<II", m, 4)))
        b.shutdown(socket.SHUT_WR)
    except OSError:
        # One of the two is gone, and its row says why.
        pass


threading.Thread(target=carry, args=(far, near, from_server), daemon=True).start()
carry(near, far, from_hollow)
sys.exit(child.wait())
