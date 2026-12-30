"""What small screens must look like in the shipped faces. The letters are drawn by Glyph's own drawer in Python, which shares no
code with the one under test; papers, lines and cursors are rectangles, written here by hand. `scenes.py GLYPH OUT` makes a picture
for each scene, and a list of them with the text to print."""
import json
import sys
from pathlib import Path

FACES = ("Regular", "Bold", "Italic", "BoldItalic")
INK, PAPER, CURSOR = "d0d0d0", "101418", "ffb000"
RED, BLUE, GREEN, MAGENTA = "cc2010", "2040a0", "20a040", "a030a0"
# For each size: 1/64 pixel per em, the pixels of a dot, and one cell's width, height and baseline.
SMALL = (896, 1, 8, 18, 14)
LARGE = (1792, 2, 17, 37, 29)
# Pixels left of the cells, above them, right of them and below them.
EDGE = (3, 2, 2, 3)


def text(col, row, letters, ink=INK, face=0, columns=1):
    return ("text", col, row, letters, ink, face, columns)


def paper(col, row, columns, colour):
    return ("paper", col, row, columns, colour)


def bar(col, row, x, y, w, h, colour=INK):
    """Pixels, from the corner of a cell."""
    return ("bar", col, row, x, y, w, h, colour)


# Name, size, rows and columns, whether the window has the keyboard, the pieces to print with a picture after each, what the last
# picture says has changed (None: not asked), and what is there then.
SCENES = [
    ("scale2", LARGE, 1, 6, True, ["\x1b[?25lAg \u00e9e\u0301"], None, [text(0, 0, "Ag"), text(3, 0, "\u00e9e\u0301")]),
    ("faces", SMALL, 1, 8, True, ["\x1b[?25lRg\x1b[1mBg\x1b[3mXg\x1b[22mIg"], None,
     [text(0, 0, "Rg"), text(2, 0, "Bg", face=1), text(4, 0, "Xg", face=3), text(6, 0, "Ig", face=2)]),
    ("faces.scale2", LARGE, 1, 8, True, ["\x1b[?25lRg\x1b[1mBg\x1b[3mXg\x1b[22mIg"], None,
     [text(0, 0, "Rg"), text(2, 0, "Bg", face=1), text(4, 0, "Xg", face=3), text(6, 0, "Ig", face=2)]),
    ("papers", SMALL, 2, 8, True, ["\x1b[?25l\x1b[31;44mA b\x1b[7mC\x1b[m d\x1b[2mf\r\n\x1b[m\x1b[44m\x1b[Kx"], None,
     [paper(0, 0, 3, BLUE), text(0, 0, "A", RED), text(2, 0, "b", RED), paper(3, 0, 1, RED), text(3, 0, "C", BLUE),
      text(5, 0, "d"), text(6, 0, "f", "909192"), paper(0, 1, 8, BLUE), text(0, 1, "x")]),
    ("lines", SMALL, 1, 6, True, ["\x1b[?25l\x1b[4mA\x1b[21mB\x1b[4:3mC\x1b[m\x1b[9mD\x1b[m\x1b[53mE\x1b[4;58;2;255;128;0mF"], None,
     [text(0, 0, "ABCDEF"), bar(0, 0, 0, 15, 8, 1), bar(1, 0, 0, 15, 8, 1), bar(1, 0, 0, 17, 8, 1),
      bar(2, 0, 0, 17, 2, 1), bar(2, 0, 2, 16, 2, 1), bar(2, 0, 4, 15, 2, 1), bar(2, 0, 6, 16, 2, 1),
      bar(3, 0, 0, 10, 8, 1), bar(4, 0, 0, 0, 8, 1), bar(5, 0, 0, 0, 8, 1), bar(5, 0, 0, 15, 8, 1, "ff8000")]),
    ("lines.scale2", LARGE, 1, 4, True, ["\x1b[?25l\x1b[4mA\x1b[21mB\x1b[4:3mC\x1b[m\x1b[9mD"], None,
     [text(0, 0, "ABCD"), bar(0, 0, 0, 31, 17, 2), bar(1, 0, 0, 31, 17, 2), bar(1, 0, 0, 35, 17, 2),
      bar(2, 0, 0, 35, 4, 2), bar(2, 0, 4, 33, 4, 2), bar(2, 0, 8, 31, 4, 2), bar(2, 0, 12, 33, 5, 2),
      bar(3, 0, 0, 20, 17, 2)]),
    # The cursor covers a letter, and only its cell is drawn again.
    ("cursor.block", SMALL, 1, 4, True, ["\x1b[?25labc", "\x1b[1;2H\x1b[?25h"], "11,2+8x18",
     [text(0, 0, "a"), paper(1, 0, 1, INK), text(1, 0, "b", PAPER), text(2, 0, "c")]),
    ("cursor.bar", SMALL, 1, 4, True, ["abc\x1b[6 q\x1b[1;2H"], None, [text(0, 0, "abc"), bar(1, 0, 0, 0, 2, 18, CURSOR)]),
    ("cursor.underline", LARGE, 1, 4, True, ["abc\x1b[4 q\x1b[1;2H"], None, [text(0, 0, "abc"), bar(1, 0, 0, 33, 17, 4, CURSOR)]),
    ("cursor.elsewhere", SMALL, 1, 4, False, ["\u65e5\r"], None,
     [text(0, 0, "\u65e5", columns=2), bar(0, 0, 0, 0, 16, 1, CURSOR), bar(0, 0, 0, 17, 16, 1, CURSOR),
      bar(0, 0, 0, 1, 1, 16, CURSOR), bar(0, 0, 15, 1, 1, 16, CURSOR)]),
    # Lines and blocks meet, whatever style the text around them has: all of them come from the regular face.
    ("boxes", SMALL, 3, 6, True, ["\x1b[?25l\u250c\u2500\x1b[1m\u2500\u2510\u2588\u2591\r\n\u2502\x1b[3m\u253c\u2500\u2524\u2580\u2592"
                                  "\r\n\x1b[m\u2514\u2534\u2500\u2518\u2584\u2593"], None,
     [text(0, 0, "\u250c\u2500\u2500\u2510\u2588\u2591"), text(0, 1, "\u2502\u253c\u2500\u2524\u2580\u2592"),
      text(0, 2, "\u2514\u2534\u2500\u2518\u2584\u2593")]),
    ("boxes.scale2", LARGE, 2, 3, True, ["\x1b[?25l\x1b[1m\u250f\u2501\u2513\r\n\u2503\x1b[m\u2588\u2503"], None,
     [text(0, 0, "\u250f\u2501\u2513"), text(0, 1, "\u2503\u2588\u2503")]),
    # A character that no face has is a box over its columns, and nothing of it stays.
    ("missing", SMALL, 1, 6, True, ["\x1b[?25l\u65e5x"], None, [text(0, 0, "\u65e5", columns=2), text(2, 0, "x")]),
    ("missing.then.narrow", SMALL, 1, 6, True, ["\x1b[?25l\u65e5x", "\r\x1b[Ca"], "3,2+16x18", [text(1, 0, "ax")]),
    ("narrow.then.missing", SMALL, 1, 6, True, ["\x1b[?25labx", "\r\u65e5"], "3,2+16x18",
     [text(0, 0, "\u65e5", columns=2), text(2, 0, "x")]),
    # Only the mark, or the slant, is another.
    ("another.mark", SMALL, 1, 6, True, ["\x1b[?25lxe\u0301y", "\x1b[1;2He\u0300"], "11,2+8x18", [text(0, 0, "xe\u0300y")]),
    ("another.slant", SMALL, 1, 6, True, ["\x1b[?25lxgy \x1b[3mi", "\x1b[1;2Hg"], "11,2+8x18",
     [text(0, 0, "x"), text(1, 0, "g", face=2), text(2, 0, "y"), text(4, 0, "i", face=2)]),
    # Letters that are alike are drawn as one run. It ends at another ink, paper or face, at an accent, a wide character and a line, and
    # goes over one blank but not over two; a line under some of it does not end it.
    ("runs", SMALL, 2, 16, True, ["\x1b[?25l\x1b[31;44mab cd\x1b[32mef\x1b[45mgh\x1b[1mij\x1b[22me\u0301kl\u2500m\r\n"
                                  "\x1b[m\x1b[44ma b  \x1b[4mcd\x1b[24m ef\u65e5gh"], None,
     [paper(0, 0, 7, BLUE), paper(7, 0, 9, MAGENTA), text(0, 0, "ab", RED), text(3, 0, "cd", RED), text(5, 0, "ef", GREEN), text(7, 0, "gh", GREEN),
      text(9, 0, "ij", GREEN, face=1), text(11, 0, "e\u0301kl\u2500m", GREEN),
      paper(0, 1, 14, BLUE), text(0, 1, "a"), text(2, 1, "b"), text(5, 1, "cd"), bar(5, 1, 0, 15, 16, 1), text(8, 1, "ef"),
      text(10, 1, "\u65e5", columns=2), text(12, 1, "gh")]),
    # Only a part of a run is drawn again, over what was there, in other colours and in the same.
    ("runs.partly", SMALL, 1, 8, True, ["\x1b[?25labcdefgh", "\x1b[1;3HCDE\x1b[1;7H\x1b[31;44m x"], "19,2+48x18",
     [text(0, 0, "abCDEf"), paper(6, 0, 2, BLUE), text(7, 0, "x", RED)]),
    ("runs.scale2", LARGE, 1, 8, True, ["\x1b[?25l\x1b[44mabc def\x1b[m#"], None,
     [paper(0, 0, 7, BLUE), text(0, 0, "abc"), text(4, 0, "def"), text(7, 0, "#")]),
    ("runs.cursor", SMALL, 1, 6, True, ["abcdef\x1b[1;4H"], None,
     [text(0, 0, "abc"), paper(3, 0, 1, INK), text(3, 0, "d", PAPER), text(4, 0, "ef")]),
    # The first letter of a style has its face opened, and all is drawn again.
    ("first.slant", SMALL, 1, 6, True, ["\x1b[?25lxgy", "\x1b[1;2H\x1b[3mg"], "0,0+53x23",
     [text(0, 0, "x"), text(1, 0, "g", face=2), text(2, 0, "y")]),
    # The program prints so many clusters around the second piece that the number of the first comes to mean the last.
    ("another.number", SMALL, 1, 6, True, ["\x1b[?25l", "\re\u0301", "\re\u0300"], None, [text(0, 0, "e\u0300")]),
    ("a.mark.on.a.space", SMALL, 1, 4, True, ["\x1b[?25l \u0301x"], None, [text(0, 0, " \u0301x")]),
]


def drawer(glyph):
    """A function that draws `things` on a screen of so many rows and columns, with the pixels of `edge` around it."""
    sys.path.insert(0, str(glyph / "tools"))
    # Its tree is held to a digest, so nothing may be left in it.
    sys.dont_write_bytecode = True
    import pictures
    import reader

    fonts = [reader.Font((glyph / "fonts/jetbrains-mono" / f"JetBrainsMono-{x}.ttf").read_bytes()) for x in FACES]

    def draw(form, rows, cols, things, edge=EDGE):
        size, _, wide, high, _ = form
        w, h = edge[0] + cols * wide + edge[2], edge[1] + rows * high + edge[3]
        c = pictures.Canvas(w, h, "BGRX", (255, *pictures.colour("#" + PAPER)[1:]), pictures.Shelf())
        drawers = {}

        def fill(x, y, across, down, colour):
            for row in range(y, y + down):
                for col in range(x, x + across):
                    c.px[row][col] = (255, *pictures.colour("#" + colour)[1:])

        for kind, col, row, *rest in things:
            x, y = edge[0] + col * wide, edge[1] + row * high
            if kind == "paper":
                fill(x, y, rest[0] * wide, high, rest[1])
            elif kind == "bar":
                fill(x + rest[0], y + rest[1], *rest[2:])
            else:
                letters, ink, face, columns = rest
                if face not in drawers:
                    drawers[face] = pictures.Pictures(pictures.Face(fonts[face], size, False))
                    drawers[face].name = f"{FACES[face]} {size}"
                p = drawers[face]
                if (p.wide, p.high) != (wide, high):
                    raise SystemExit(f"FAIL {FACES[face]} has cells of {p.wide}x{p.high}, not {wide}x{high}")
                for cluster in pictures.clusters(letters):
                    c.cell(p, x, y, columns, cluster, pictures.colour("#" + ink))
                    x += columns * wide
        return [[px[1:] for px in row] for row in c.px]
    return draw


def main(glyph, out):
    draw = drawer(glyph)
    out.mkdir(parents=True, exist_ok=True)
    said = []
    for name, form, rows, cols, focused, steps, damage, things in SCENES:
        made = draw(form, rows, cols, things)
        (out / f"{name}.rgb").write_bytes(bytes(v for row in made for px in row for v in px))
        said.append({"name": name, "damage": damage, "args": [name, str(form[0]), str(form[1]), str(rows), str(cols),
                                                              "1" if focused else "0", damage or "", *steps]})
    (out / "scenes.json").write_text(json.dumps(said))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]))
