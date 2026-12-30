"""Make the expected terminal pixels with Glyph's independent Python drawer."""
import sys
from pathlib import Path


def main(glyph, out):
    sys.path.insert(0, str(glyph / "tools"))
    import pictures
    import reader

    font = glyph / "fonts/jetbrains-mono/JetBrainsMono-Regular.ttf"
    face = reader.Font(font.read_bytes())
    scene = ["picture 112 18 BGRX #101418", "font regular 896", "ink #d0d0d0", "cells 0 0 Ag café cafe\u0301"]
    pixels = pictures.draw(scene, lambda _: face, lambda text: text).px
    out.write_bytes(bytes(channel for row in pixels for a, r, g, b in row for channel in (r, g, b)))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]))
