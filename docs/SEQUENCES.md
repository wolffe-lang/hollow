# What hollow understands

hollow calls itself `xterm-256color`. This is the whole list of what it acts on. `tests/cases/SET` is the same list for the
tests, and each entry has at least one case that shows what it does. Everything else is read to its end and has no effect.

`CSI` is `ESC [`, `OSC` is `ESC ]`, `DCS` is `ESC P`, and `ST` is `ESC \`. A number left out counts as 1, or as 0 where that is
a choice.

| Group | Sequences |
|---|---|
| Control characters | BS, HT, LF, VT and FF (as LF), CR, SO, SI, CAN and SUB (give up a sequence). BEL is accepted and silent |
| Cursor | `CSI n A B C D E F G I Z a e`, `` CSI n ` ``, `CSI row ; col H` and `f`, `CSI n d` |
| Save and restore | `ESC 7`, `ESC 8`; `CSI s`, `CSI u`, only without numbers |
| Lines | `ESC D`, `ESC E`, `ESC M`; `CSI n L M S T`; region `CSI top ; bottom r` |
| Erase | `CSI n J` (0, 1, 2; 3 forgets what left the screen), `CSI n K` (0, 1, 2), `CSI n X`. Erased cells take the background in force |
| Characters | `CSI n @`, `CSI n P`, `CSI n b` |
| Tabs | `ESC H`, `CSI 0 g`, `CSI 3 g` |
| Character sets | `ESC ( B`, `ESC ( 0`, `ESC ) B`, `ESC ) 0`. Any other set reads as ASCII |
| Attributes | `CSI ... m` with 0 to 5, 7, 8, 9, 21 to 25, 27, 28, 29, 53, 55, and `4:0` to `4:5` |
| Colours | `CSI ... m` with 30 to 37, 39, 40 to 47, 49, 90 to 97, 100 to 107; 38, 48 and 58 (underline) followed by `;5;n`, `;2;r;g;b`, `:5:n`, `:2:r:g:b` or `:2::r:g:b`; 59 |
| Modes | `CSI 4 h`; `CSI ? n h` with 1, 5, 6, 7, 9, 25, 47, 66, 1000, 1002, 1003, 1004, 1006, 1047, 1048, 1049, 2004, 2026; `l` turns them off. `ESC =`, `ESC >` |
| Shift with the mouse | `CSI > 1 s` asks for it, `CSI > 0 s` gives it back |
| Cursor shape | `CSI n SP q`, 0 to 6. The blinking shapes are shown steady |
| Keyboard | `CSI ? u`, `CSI > flags u`, `CSI < n u`, `CSI = flags ; how u`, with flags 1, 2, 4 and 8 |
| Reset | `ESC c`, `CSI ! p`; test pattern `ESC # 8` |
| Title | `OSC 0` and `OSC 2` |
| Directory | `OSC 7` with `file://HOST/PATH`, which only says where another window begins, if the host is this one |
| Colours of the window | `OSC 4`, `10`, `11`, `12` with `#rrggbb` or `rgb:r/g/b`; back with `OSC 104`, `110`, `111`, `112` |

## The mouse

| Mode | What a program is told |
|---|---|
| 9 | presses of the left, middle and right button, without what is held |
| 1000 | presses, releases and the wheel |
| 1002 | also that the mouse came to another cell while a button is down |
| 1003 | also that it did with none down |
| 1006 | all this as `CSI < button ; column ; row M`, with `m` for a release. Without it as `CSI M` and three bytes, which reach to column and row 223 |

Of the first four the last one set counts. Buttons are 0, 1 and 2 for left, middle and right, 64 and 65 for the wheel, 128 and 129 for back
and forward; a motion adds 32, Shift 4, Alt 8 and Ctrl 16. A notch is one report; of a touchpad, as much as moves hollow's own view as
far. `CSI ! p` and `ESC c` end these modes.

## The end of a program

The mouse, the keyboard flags, the modes 1, 25, 47, 66, 1004, 1047, 1049 and 2004 and `ESC =` end with the job that asked for them last, once nothing of
it is left. With the alternate screen end the scroll region, the cursor's shape and the modes 4, 5, 7 and 2026. What the shell itself asked for stays. Of a
program behind another one that still runs, such as ssh, hollow cannot tell.

## Questions

| Question | Answer |
|---|---|
| `CSI c` | `CSI ? 62 ; 22 c` |
| `CSI > c` | `CSI > 1 ; 0 ; 0 c` |
| `CSI > q` | `DCS > \| hollow VERSION ST` |
| `CSI 5 n`, `CSI 6 n`, `CSI ? 6 n` | `CSI 0 n`, `CSI row ; col R`, `CSI ? row ; col R` |
| `CSI n $ p`, `CSI ? n $ p` | the mode's state: 1 on, 2 off, 4 always off, 0 not known |
| `CSI 14 t`, `CSI 16 t`, `CSI 18 t` | the text's size in pixels, a cell's, the size in cells |
| `CSI ? u` | the keyboard flags in force |
| `OSC 4`, `10`, `11`, `12` with `?` | the colour as `rgb:rrrr/gggg/bbbb` |

No answer contains text that a program chose.

## In the terminfo entry, and without effect

Printing (`CSI i`, `CSI 4 i`, `CSI 5 i`), memory lock (`ESC l`, `ESC m`), eight-bit input (mode 1034), 132 columns (mode 3), and a
program setting the clipboard (`OSC 52`). Of the mouse, highlighting (mode 1001), the forms 1005, 1015 and 1016, and arrow keys
for the wheel (mode 1007). A blinking cursor (mode 12) is accepted and stays steady.

## Bounds

A sequence has at most 32 numbers, each at most 65,535. Of an `OSC`, 4,096 bytes are kept and the rest is dropped. A title has
at most 1,024 bytes. Bytes that are not UTF-8 are shown as U+FFFD, and the characters U+0080 to U+009F are ignored.
