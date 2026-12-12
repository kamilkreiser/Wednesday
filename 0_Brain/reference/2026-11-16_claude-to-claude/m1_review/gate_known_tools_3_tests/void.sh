#!/bin/bash
# void rule of the brief, section 3. usage: void.sh LOG TREE [word]
f=$1; w=${3:-Compiling}; v=ok
/usr/bin/grep -q 'rustc 1.100.0 (0ef1bc386 2026-11-09)' $f || v=VOID-rustc
/usr/bin/grep -q -x '/private/tmp/qk3n/t/cargo/bin/cargo' $f || v=VOID-cargo
/usr/bin/grep -q -i -E 'env.sh: no toolchain|is not installed|syncing channel|downloading component|installing component' $f && v=VOID-words
/usr/bin/grep -q '^exit=' $f || v=VOID-exit
echo "$(basename $f) $v; $w of $2: $(/usr/bin/grep -c "$w coagent-policy v0.0.1 ($2/crates/coagent-policy)" $f); Compiling lines $(/usr/bin/grep -c 'Compiling ' $f); $(/usr/bin/grep Finished $f | tail -1 | sed 's/^ *//'); $(/usr/bin/grep '^exit=' $f)"
