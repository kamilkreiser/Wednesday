#!/bin/sh
# Written by CoAgent for "Start Claude with CoAgent"; rewritten at every start.
cd -- '/private/tmp/ql4-d3f9f3f/ws/ge1n/w' || exit 1
# Claude Code gets this shell's variables except CLAUDE_CONFIG_DIR, CLAUDECODE,
# CLAUDE_CODE_ENTRYPOINT and every ANTHROPIC_* variable. No name or value is run.
set -f
IFS='
'
set --
if [ -n "$(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n 's/^\(ANTHROPIC_[^=]*\)=.*/\1/p' | LC_ALL=C /usr/bin/tr -dc '\001' | LC_ALL=C /usr/bin/tr '\001' x)" ]; then
  echo 'CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove.' >&2
  exit 1
fi
for n in $(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n 's/^\(ANTHROPIC_[^=]*\)=.*/\1/p'); do
  set -- "$@" -u "$n"
done
exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT "$@" '/private/tmp/ql4-d3f9f3f/sa/claude-a' '--plugin-dir' '/private/tmp/ql4-d3f9f3f/hm/ge1n/Library/Application Support/CoAgent/plugin'
