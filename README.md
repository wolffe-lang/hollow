# hollow

The terminal of aurora, a desktop for [PAX](https://github.com/wolffe-lang/pax), written in
[wolf](https://github.com/wolffe-lang/wolf-lang). One window, one shell: programs write to it as to any terminal, and it
draws the cells.

**Status: early.** A shell runs in a window: hollow draws its cells in JetBrains Mono, with real bold and italic letters, tells it its size, and
sends it the keys. The [yew](https://github.com/wolffe-lang/yew) editor runs correctly against the same terminal without a window, and
what it wrote there is shown in a window pixel for pixel. The wheel and Shift with PageUp, PageDown, Home
and End show what left the screen, and the mouse selects text, which can be copied to other windows, and theirs pasted here. A program that asks for the mouse gets it. Nothing has run on PAX.

## What it promises

- **It does what its `TERM` says.** hollow calls itself `xterm-256color`, and every string of that terminfo entry a program
  might send is either acted on or named in [docs/SEQUENCES.md](docs/SEQUENCES.md) as having no effect.
- **Unknown means nothing happens.** A sequence hollow does not know is swallowed whole. It is never taken for a similar one,
  and no answer hollow sends contains text a program chose.
- **Idle means zero.** With nothing changing, hollow does not wake: the tests leave it alone for a minute, and none of its
  threads may run in that time.
- **Your program gets the keys.** hollow keeps Ctrl+Shift with C (copy), V (paste), F (find), N (new window), `+`, `-` and 0 (text
  size) for itself. Every other Ctrl+Shift key goes to the program.
  Shift with PageUp, PageDown, Home and End moves the view, but not while a program has the whole window: then it gets them.
- **Tests first.** A row is committed failing before the code that turns it green, and planted faults show that the rows can
  fail.

## What it keeps

What leaves the top of the screen is kept until the window closes, in memory only and never in a file. A program that never
stops writing would take all the memory there is, so there is an end to it, counted in bytes: **32 MiB**, about 460,000 lines
of 60 letters. The memory is taken as lines are kept, 64 KiB at a time, and at the end the oldest 64 KiB of lines make room
for new ones. The end is yours to move: `hollow --history 500` for 500 MiB, `--history all` for no
end, `--history none` to keep nothing. `clear` and any program that sends `CSI 3 J` empties it. A program on the alternate
screen, such as an editor, leaves nothing behind. Lines are laid out anew for the width of the window when they are shown.

## Selecting

Drag with the left button; a double click takes a word, a triple click a line, and dragging on goes on by words or lines. A
word is what blanks, quotes and brackets leave together, so a path or an address is one. Shift and a click move the nearer
end. Held beyond the upper or lower edge, the view moves along. What is selected stays on its text while more is written, and
ends when that text changes, with the next click, or with a key that sends something.

A program that asks for the mouse, such as an editor, gets it instead: clicks, drags and the wheel. Hold Shift to select with
hollow all the same. Where the program has asked for Shift as well, as yew does, hold Ctrl and Shift: with both the mouse is always
hollow's, so yew's menu opens with the right button here and not with Ctrl, Shift and a click. While the view is above the bottom,
or a line of hollow's own is open, the mouse is hollow's too.

## When a program dies

A program that is killed cannot take back what it asked for. Once nothing of it is left, hollow does: the shell has its own screen
and cursor again, the mouse is hollow's, and keys, pasted text and the change of focus come in the forms that the shell reads. hollow sees
only what runs on this machine: when a program dies at the far end of ssh, `reset` does the same. A program that is only stopped keeps
what it has. A short program that asks for something on behalf of the shell, and ends, loses it; what the shell asks for itself stays.

## Finding

Ctrl+Shift+C copies what is selected; the display server keeps the text, so it is still there when the window is gone. With
nothing selected the key does nothing. Ctrl+Shift+V pastes. The program gets the text as if you had typed it, except that no
control character but tab reaches it, and between marks if it asked for them (mode 2004). It gets it as fast as it reads, and
Ctrl+C stops a paste that takes too long.

Ctrl+Shift+F opens a line at the foot of the window, and what you type into it is looked for upwards, in everything that is
kept. Enter goes on to older matches, Shift and Enter back to newer ones, Escape closes the line. Small and capital letters
are the same until you type a capital. There are no patterns: a point is a point. A match may go over the edge of a row, but
not from one line to the next. It is selected like anything else, and stays so when the line is gone. While the line is
there, your program gets no keys; it is not told anything, and goes on writing.

## Text size

Ctrl+Shift and `+` makes the text a step larger, `-` a step smaller, and 0 gives it its usual size again; the keypad's do the
same. The window keeps its size and holds fewer rows and columns, which your program is told. A step is one pixel for each em, times the
scale of the display, and the usual size is 14 of them: cells of 8 by 18 pixels. On a display of scale 2 the letters are drawn
from their outlines at twice the size, with cells of 17 by 37. The size is the window's own and is not remembered.

## Closing a window

A window closes at once when its shell waits at its prompt. A window in which a program runs asks first, on a line at its
foot: a shell's job, or a program given with `-e` that is not a shell, such as an editor. It asks when you close the window,
and when the desktop's session is about to end. The line names the program where the system says what it is, and asks whether to end it. **Cancel**, which has the focus,
keeps the window and with it the session; **End** closes the window and hangs up the program. Left, Right and Tab move, Enter
chooses, and Escape is Cancel. A click on either chooses it too: the button of the pointer has to go down and come up on it.
While the line is there the program gets no keys and goes on writing, and if it ends by itself the window closes. With
several windows each asks for itself.

A shell is asked at that moment only. A window closed between two commands of `make; deploy`, when the shell itself is in
front, closes at once; and a window that asked while the first ran closes if hollow looks between the two.

## The font

hollow reads four files, `JetBrainsMono-Regular.ttf`, `-Bold.ttf`, `-Italic.ttf` and `-BoldItalic.ttf` of version 2.304, from
`/usr/share/fonts/jetbrains-mono`. It looks nowhere else, keeps nothing on the disk, and takes only the files as they were published. The
regular one is read when the window opens and each other one when its style is first on the screen. The font is not a part of hollow:
whoever installs it installs its licence, the SIL Open Font License, beside it. [glyph](https://github.com/wolffe-lang/glyph)
has all of them under `fonts/jetbrains-mono`.

Without a file, or with one that was changed, the window has a font of 8 by 16 dots that is built in, and hollow says so once on standard error. A step
of the text size is then a whole pixel for each dot. The title is always drawn in that font. A character that the font lacks is a box.

`hollow --login` starts your shell as a login shell, which reads your profile, in your home directory. A session on the desktop
begins with it. The shell and the home are `$SHELL` and `$HOME` where those are full paths, and otherwise those of your account. If the
home cannot be entered, the shell begins in `/` with `HOME=/`, and the window says so. Nothing may follow `--login`; `--history`
may stand before it.

The title is what the program sets (`OSC 0` or `OSC 2`). Until it sets one, and when it sets an empty one, a window with your shell is called
`hollow`, and one opened with `-e` has the name of its program.

Ctrl+Shift+N opens another window with your shell, in the directory your shell is in if it says so (`OSC 7`,
which many do) and otherwise where this hollow was started. It is a process of its own:
neither window ends with the other. There are no tabs and no splits, and there will be none: the desktop arranges windows. The cursor does not blink.

## What it asks for

The manifest names what a program may do, and each capability has one reason:

| Capability | Why |
|---|---|
| `env` | the shell, the home directory and the display server's address come from the environment |
| `exec` | the shell runs on a terminal of its own, and hollow waits for its end |
| `fs` | the user's shell in `/etc/passwd`, the font, the terminal's end, and the memory for pictures |
| `net` | the display server's socket on this machine; hollow opens no other connection |
| `ffi` | it comes with [pigment](https://github.com/wolffe-lang/pigment), which draws the cells: that library calls the C library for memory and for mapping the pictures, and asks it of every program that uses it. hollow's own files contain no foreign call and no `unsafe`, which `tools/check-source` enforces |

## Working on it

```sh
python3 -I tools/fetch-toolchain     # the pinned wolf and lupin, into .wolf-bin/
python3 -I tools/fetch-pigment       # the library that draws, at the commit in pins/pigment
python3 -I tools/fetch-glyph         # the library that draws letters from outlines, at the commit in pins/glyph
python3 -I tools/check-source        # licences, copied files, formatting, no raw memory
python3 -I tools/check-rows          # every row, on every engine that can run it
python3 -I tools/build               # hollow itself, into .work/release/; with --static, on Linux, one that needs no libraries
python3 -I tools/build-server        # the display server without a screen, for the rows of the window:
python3 -I tools/check-rows --family window --server .work/server/horizon-headless
python3 -I tools/check-rows --family question --server .work/server/horizon-headless
python3 -I tools/check-plants        # each planted fault turns its own rows red
python3 -I tools/bench --server .work/server/horizon-headless     # how fast it is, beside what it is compared with
```

Python 3.11 or later. [CONTRIBUTING.md](CONTRIBUTING.md) has the rules, among them which sources may be read.

## Licence

GPL-3.0-or-later, with the wolf Training Data Permission
([LICENSE](LICENSE), [LICENSE-TRAINING-DATA](LICENSE-TRAINING-DATA)). [notices/](notices/README.md) lists what others made, and the
notices that must travel with hollow.
