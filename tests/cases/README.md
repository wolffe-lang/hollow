# Cases

A case is what a program sends and the state that must result. One file holds many.

```
case erase.line.right          a name, unique in all files
size 4 10                      rows and columns; 4 10 when left out
covers CSI K                   what it proves, as SET spells it; more lines may follow
larger 2                       the text is drawn so many times as large
in abcdef\e[1;3H\e[K           bytes to send
resize 5 12                    in between, the window may change size
press 0 3                      or the mouse does something: also drag, extend, words, lines; the row and column from 0
want
|ab        |                   the screen, one line a row
|          |
|          |
|          |
cursor 1 3                     row and column from 1
end
```

In `in`, `reply` and `title`: `\e` escape, `\a` bell, `\r` `\n` `\t` `\b` `\\`, `\s` space, `\xHH` one byte. Everything else stands for itself.

After `want` comes the whole state in one fixed form, and **anything not written there must be at its start value**:

| Line | When it is there |
|---|---|
| `\|...\|` | always, one a row. A wide character fills its two columns by itself |
| `:...:` | when any cell has a style: a dot for a plain cell, else a letter |
| `a = bold fg1` | one for each letter, in order of appearance |
| `cursor ROW COL` | always. Then `wrap` (the next character wraps), `hidden`, `shape N` |
| `above N` | when the view shows N rows that left the screen. `up N` and `down N` move it |
| `marked ROW:FROM-TO ...` | when something is selected, and `text ...`, what one would get |
| `modes ...` | when any is not at its start: `alt appcursor keypad reverse origin nowrap insert focus paste sync mouse=N sgr shift keys=N` |
| `title ...` | when one was set |
| `place ...` | when a directory on the host `here` was named |
| `colour NAME #rrggbb` | when a program changed one: `fg`, `bg`, `cursor` or a number |
| `reply ...` | when hollow answered |

These lines are the mouse over a cell, for the program. Row and column are from 0; then a button (`left`, `right`, `middle`, `back`,
`forward`) or how many notches, and what is held of `shift`, `ctrl`, `alt` and `super`:

| Line | What happens |
|---|---|
| `hold 1 2 left ctrl`, `let 1 2 left` | a button goes down, and up |
| `move 1 3 alt` | the mouse comes to a cell. `busy 1 3` the same while it selects text or is over a line of hollow's own |
| `away 1 2 1`, `towards 1 2 3` | the wheel turns away from the user, or towards them |
| `asks 7`, `dies 7` | what was asked for just now was asked by job 7, and that job dies. 0 is the shell |

What the program is told is in `reply`. Of a button or a turn of the wheel that it does not get, the state ends with `not told hold`.

Each case is run whole, one byte at a time, and cut in two at every place. The result must be the same.
