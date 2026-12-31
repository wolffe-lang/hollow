# Contributing

## Sources

hollow is written from public knowledge: standards, the published control-sequence references and black-box runs. **Do not
read the source of another terminal emulator, multiplexer, windowing system, toolkit or font library**, whatever its licence,
while working on this one. The organization's own repositories may be read. [docs/SOURCES.md](docs/SOURCES.md) lists what was
used; add to it when you use something new.

## Tests come first

1. Write the row. Run it and see it fail, for the reason you expect.
2. Commit it failing. Then make it pass, in another commit.

A test that has never failed proves nothing, so every kind of mistake we guard against also has a planted fault in
`tests/plants.toml`, and `tools/check-plants` demands that the named rows catch it.

`tools/check-plants` runs only the rows that a fault names in `red`. With `--whole` it runs the fault's whole family, and what
turns red must be exactly what the fault names in `red` and `also`. That runs each night, and on a pull request with the label
`every-fault`: ask for it when you change a fault, or code that many rows go through.

Most rows are cases: text files in `tests/cases/` with a screen size, the bytes a program sends, and the picture that must
result. [tests/cases/README.md](tests/cases/README.md) has the form. An expected picture is worked out by hand from the
documents. It is never copied from what hollow drew. The same holds for the pictures of `paint/`: `tools/draw-goldens` draws
them from a description written by hand and the font file. What the shipped faces must look like is described in
`tests/font-cells/scenes.py`, and drawn by glyph's own second drawer, in Python.

There is one exception. `tests/session/editor.golden` is what hollow showed while the editor ran, since nobody can work out ten
screens of an editor by hand. Each was checked against what the keys should have done before it was recorded, two builds of the
editor gave the same, and a second terminal model that shares no code with hollow agrees with it wherever it can tell.
`tests/session/record` is what the editor wrote in that session. The window rows play it to hollow, and the display server's
screen must be the picture that `tools/check-rows` and `tools/draw-goldens` make of the golden and the font.

Every sequence in `tests/cases/SET` must be named by a case, and `tools/check-rows` holds that.

## The code

- `vt/` turns bytes into cells. It reads no clock, no file and no environment, and it knows nothing about pixels.
  `vt/kept.lu` packs the rows that leave the screen into one store of bytes, and lays out what the view shows of them.
- `unicode/` is copied from [yew](https://github.com/wolffe-lang/yew), so that the terminal and the editor agree on how wide a
  character is. Change it there. `tools/check-source` compares copied files with the digests in the `PIN` beside them.
- `horizon/` is copied from [horizon](https://github.com/wolffe-lang/horizon): the generated client of the display protocol and
  its socket. hollow never reads or writes the protocol's bytes itself.
- `ask/` is the question before a window closes over a running program: its keys and its words. `vt/` lays its line.
- `look/` says what a cell looks like, and `paint/` draws it. Only `paint/` calls [pigment](https://github.com/wolffe-lang/pigment)
  and [glyph](https://github.com/wolffe-lang/glyph), whose commits and digests are in `pins/`. `fontfiles/` reads the installed
  faces and refuses any that is not as it was published.
- `pace/` says how many cells fit and when a picture is due. `hollow.lu` is the window and its loop: each turn has a region of
  its own for memory, so what outlives a turn is kept as numbers and bytes in lists made before it.
- hollow's own files contain no `unsafe`, no `extern` and no `import c`.

## Style

`wolf fmt` decides the layout. Commits are small, imperative and one line. Text here is public: plain words, no private
names.
