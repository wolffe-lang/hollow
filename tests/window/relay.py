"""Stand between hollow and the display server, and change one message.

    python3 -I relay.py refuse|cut SOCKET PROGRAM ARGUMENT...

refuse    the copy names a press that never was, so the server refuses it
cut       the second piece of a paste becomes the server's word that there is nothing more, for want of memory

The bytes are those of gen/doc/link.md and gen/doc/clipboard.md of horizon: a message has its size, the object, the kind and
a number, four bytes each, and then its values.
"""
import os
import socket
import struct
import subprocess
import sys
import threading

what, path, *program = sys.argv[1:]
listener = socket.socket(socket.AF_UNIX)
listener.bind(path)
listener.listen(1)
child = subprocess.Popen(program, env={**os.environ, "HORIZON_SOCKET": path})
near, _ = listener.accept()
far = socket.socket(socket.AF_UNIX)
far.connect(os.environ["HORIZON_SOCKET"])
clipboard = paste = pieces = 0


def from_hollow(m, thing, kind):
    global paste
    if thing == clipboard != 0 and kind == 2:
        paste = struct.unpack_from("<I", m, 16)[0]
    if thing == clipboard != 0 and kind == 1 and what == "refuse":
        return m[:24] + struct.pack("<Q", 1) + m[32:]
    return m


def from_server(m, thing, kind):
    global clipboard, pieces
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
