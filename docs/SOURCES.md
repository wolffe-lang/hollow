# Sources

No other terminal emulator's, multiplexer's or windowing system's source was read.

| Used for | Source |
|---|---|
| Control functions, cursor movement, erasing, attributes | ECMA-48, 5th edition, 1991 |
| Private modes, queries and answers, colours, titles | [XTerm Control Sequences](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html), read 2026-12-25 |
| The states of the parser and how it recovers | [the state diagram for DEC's terminals](https://vt100.net/emu/dec_ansi_parser) by Paul Williams |
| Key reports beyond the old encoding, and a table of the old one | [the kitty keyboard protocol](https://sw.kovidgoyal.net/kitty/keyboard-protocol/), the document only, read 2026-12-25 |
| Mode 2026 | [the synchronized output note](https://github.com/contour-terminal/vt-extensions/blob/master/synchronized-output.md) |
| What programs expect of `TERM=xterm-256color` | the terminfo entry of that name, as data |
| Decoding broken UTF-8 | the Unicode Standard, section 3.9 |
| Character properties | the Unicode Character Database 16.0.0, through yew's tables |
| What an editor and a shell send | [yew](https://github.com/wolffe-lang/yew) and [pelt](https://github.com/wolffe-lang/pelt), the organization's own |
