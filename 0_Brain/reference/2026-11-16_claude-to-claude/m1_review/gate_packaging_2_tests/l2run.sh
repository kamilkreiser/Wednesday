#!/bin/bash
# l2run.sh <copy (git clone)> <world>
C="$1"; W="$2"
echo "== $(date +%T) copy $C ($(git -C "$C" rev-parse HEAD)) world $W scenario $(cat $W/scenario)"
echo "-- state before:"; cat "$W/state"
env -i HOME=/private/tmp/qa-g2-f8533b/home PATH="$W/shim:/usr/bin:/bin" COAGENT_TOOLS="$W/tools" PK_B="$W/pkb" CARGO_TARGET_DIR="$W/target" TMPDIR=/private/tmp/qa-g2-f8533b/tools/tmp /bin/bash "$C/apps/desktop/scripts/package-mac.sh" 2>&1
echo "PACKAGE EXIT $?"
echo "-- calls:"; cat "$W/calls.log"
echo "-- detach calls:"; grep '^hdiutil detach' "$W/calls.log" || echo "(none)"
echo "-- state after:"; cat "$W/state"
