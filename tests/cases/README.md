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
| `modes ...` | when any is not at its start: `alt appcursor keypad reverse origin nowrap insert focus paste sync keys=N` |
| `title ...` | when one was set |
| `place ...` | when a directory on the host `here` was named |
| `colour NAME #rrggbb` | when a program changed one: `fg`, `bg`, `cursor` or a number |
| `reply ...` | when hollow answered |

Each case is run whole, one byte at a time, and cut in two at every place. The result must be the same.
