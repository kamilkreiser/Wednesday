#!/bin/bash
# l2run.sh <copy (git clone)> <world>
# QA-PACKAGING-2A copy of <ev1>/l2run.sh (sha256 0426f609…); changes listed in STATUS_QA_PACKAGING_2A.md items 1-4.
# QA-PACKAGING-2B copy of <ev2a>/l2run.sh (sha256 9df8f22c…): line 4's Q points at this check's folder.
C="$1"; W="$2"; Q=/private/tmp/qa-2b-3a0440
TG="$(cat "$W/tgt")"
echo "== $(date +%T) copy $C ($(git -C "$C" rev-parse HEAD); porcelain: $(git -C "$C" status --porcelain | tr '\n' ' ')) world $W scenario $(cat "$W/scenario") target '$W/$TG'"
RUNENV=(env -i HOME="$Q/home" PATH="$W/shim:/usr/bin:/bin" COAGENT_TOOLS="$W/tools" PK_B="$W/pkb" CARGO_TARGET_DIR="$W/$TG" TMPDIR="$Q/tools/tmp")
shim="$("${RUNENV[@]}" /bin/bash -c ". '$C/scripts/env.sh'; command -v hdiutil")"
echo "-- shim check: command -v hdiutil -> $shim"
if [ "$shim" != "$W/shim/hdiutil" ]; then echo "NO RUN: hdiutil does not resolve to the world's shim"; exit 1; fi
echo "-- state before:"; cat "$W/state"
"${RUNENV[@]}" /bin/bash "$C/apps/desktop/scripts/package-mac.sh" 2>&1
echo "PACKAGE EXIT $?"
echo "-- calls:"; cat "$W/calls.log"
echo "-- detach calls:"; grep '^hdiutil detach' "$W/calls.log" || echo "(none)"
echo "-- state after:"; cat "$W/state"
