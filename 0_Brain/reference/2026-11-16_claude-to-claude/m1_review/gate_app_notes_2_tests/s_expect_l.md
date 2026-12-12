
### (L) rows and expected outcomes (before the run; the programs are `Q/prog/lfprep.py` and `Q/prog/lfrun.py`)
Stand-in `claude` (`Q/lf/claude`): `#!/bin/sh`, `/usr/bin/env -0 > Q/lf/rec/env`, `/bin/pwd -P > Q/lf/rec/pwd`, `exit 0`. Environment of every row: PATH=/usr/bin:/bin, HOME and TMPDIR in Q, and the row's own names.

| row | expected |
|---|---|
| base | exit 0, no words, the stand-in runs in its folder |
| sx (a link at the path) | exit 1, the MOVED line, not run |
| sx-real (another real folder at the path) | exit 0, the stand-in runs in the OTHER folder |
| gone (nothing at the path) | exit 1, the shell's own message, not the MOVED line |
| up-link (a folder ABOVE is now a link to another tree) | exit 1, the MOVED line |
| up-real (a folder ABOVE is another real one) | exit 0, runs |
| CONTROL the compare cut, then a link | the stand-in runs in the link's folder |
| a break in an ANTHROPIC_ name; `echo` a silent function | exit 1, no words, not run |
| the same; `echo` prints other text | exit 1, that text |
| the same; `echo` is `exit 0` | exit 0, no words, not run |
| the moved arm; `echo` silent, then `exit 0` | exit 1 without words; exit 0 without words; not run |
| `cd` a function that fails without a word (mine) | exit 1, NO words: neither CoAgent's line nor the shell's |
| `cd` a function that is `exit 0` (mine) | exit 0, no words, not run |
| `cd` a function that does nothing (mine) | exit 1, the MOVED line |
| copy without `LC_ALL=C `, UTF-8, a lone byte FF in a kept name | names listed before it: removed; after it: through, but the three in capitals removed |
| the same with a valid letter (C3 A9) | nothing stops: every name removed (the doc's "one byte above 0x7F in any value" is then too wide) |
| the same in an 8-bit locale | the same |
| the file as emitted, each of these | every planted name removed |
