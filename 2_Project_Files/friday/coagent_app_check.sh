#!/bin/bash
# coagent_app_check.sh — Friday's OWN clean-clone check of a CoAgent branch whose change is INSIDE the desktop app.
# WHY (2026-12-06): coagent_merge_check.sh runs the ROOT workspace's scripts/check.sh, and the root workspace EXCLUDES
# apps/desktop. For a lane that touched only apps/desktop (and appended to BACKLOG.md) the root run takes about 90 minutes
# and proves nothing about the change. This runs what does: (1) the scope, by git, against the base; (2) the app's own
# test suite and its four per-target licence runs, in a clone no seat has touched.
# "Never merge on a seat's own figures" stands: this is the coordinator's run, beside the independent check's.
#
# Usage: coagent_app_check.sh <work dir: NEW, SHORT (the test daemons' socket path must stay under 104 bytes)> <branch> <expected full sha> <base full sha>
# Reads the project repository only (a local clone is a read of the source). Writes only under <work dir>.
# Exit: 0 all green · 2 usage/setup · 3 head mismatch · 4 scope outside apps/desktop + BACKLOG.md (or BACKLOG not a
#       byte-prefix append) · 5 root programs failed to build · 6 app tests failed · 7 a licence run failed.
# Network: cargo fetch --locked only. Nothing is deleted. bash 3.2 safe.
set -u
PROJ="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent"
WORK="${1:?work dir}"; BRANCH="${2:?branch}"; WANT="${3:?expected full sha}"; BASE="${4:?base full sha}"
# The socket lives at <work>/it/<run>/<name>/ipc/daemon.sock by the app tests' layout; refuse a long work dir up front.
[ "${#WORK}" -le 40 ] || { echo "app_check: work dir path is ${#WORK} characters; use one of at most 40 (socket path limit)" >&2; exit 2; }
[ -x "$PROJ/tools/cargo/bin/cargo" ] || { echo "app_check: no toolchain at $PROJ/tools/cargo/bin/cargo" >&2; exit 2; }
mkdir -p "$WORK" || exit 2
[ -e "$WORK/clone" ] && { echo "app_check: $WORK/clone already exists; use a new work dir" >&2; exit 2; }
git clone --quiet --branch "$BRANCH" "$PROJ/2_Project_Files" "$WORK/clone" > "$WORK/clone.log" 2>&1 || { echo "app_check: clone failed, see $WORK/clone.log" >&2; exit 2; }
HEAD_SHA="$(git -C "$WORK/clone" rev-parse HEAD)"
echo "branch=$BRANCH head=$HEAD_SHA want=$WANT base=$BASE $(date '+%F %H:%M')" > "$WORK/head.txt"
[ "$HEAD_SHA" = "$WANT" ] || { echo "app_check: HEAD $HEAD_SHA is not the expected $WANT" >&2; exit 3; }
git -C "$WORK/clone" cat-file -e "$BASE^{commit}" 2>/dev/null || { echo "app_check: base $BASE is not in the clone" >&2; exit 2; }

# (1) scope: every changed path is under apps/desktop/ or is BACKLOG.md; BACKLOG.md at the base is a byte prefix of the head's.
git -C "$WORK/clone" diff --name-only "$BASE" "$HEAD_SHA" > "$WORK/changed.txt"
OUTSIDE="$(/usr/bin/grep -v -E '^(apps/desktop/|BACKLOG\.md$)' "$WORK/changed.txt")"
echo "changed paths: $(wc -l < "$WORK/changed.txt" | tr -d ' ')" >> "$WORK/head.txt"
# 2026-12-07: a lane that touches the app AND other crates (PC-UNINSTALL-GUARD) still needs the app's suite in a clean
# clone; the root check (coagent_merge_check.sh) covers the other crates. APP_CHECK_SCOPE_ANY='<reason>' lets the run
# continue past the scope refusal, LOUDLY: the outside paths and the reason are written into head.txt, and the last
# line of a green run says the scope was not enforced. Without it the refusal stands (exit 4).
if [ -n "$OUTSIDE" ]; then
  echo "scope: OUTSIDE apps/desktop and BACKLOG.md:" >> "$WORK/head.txt"; echo "$OUTSIDE" >> "$WORK/head.txt"
  if [ -n "${APP_CHECK_SCOPE_ANY:-}" ]; then echo "scope: NOT ENFORCED by APP_CHECK_SCOPE_ANY: $APP_CHECK_SCOPE_ANY" >> "$WORK/head.txt"
  else cat "$WORK/head.txt"; exit 4; fi
fi
if /usr/bin/grep -q -x 'BACKLOG.md' "$WORK/changed.txt"; then
  git -C "$WORK/clone" show "$BASE:BACKLOG.md" > "$WORK/backlog_base"
  N="$(wc -c < "$WORK/backlog_base" | tr -d ' ')"
  # NOT `cmp -n`: on this macOS it still answers "EOF on <shorter file>" (rc 1) when the shorter file ends at the limit
  # (the tool's first run, 2026-12-06, called a clean 15-line append "not a prefix"). Cut the head to N bytes, then compare whole.
  head -c "$N" "$WORK/clone/BACKLOG.md" > "$WORK/backlog_head_prefix"
  if cmp -s "$WORK/backlog_base" "$WORK/backlog_head_prefix"; then echo "BACKLOG.md: base ($N bytes) is a byte prefix of head" >> "$WORK/head.txt"
  else echo "BACKLOG.md: base is NOT a byte prefix of head" >> "$WORK/head.txt"; cat "$WORK/head.txt"; exit 4; fi
fi
if [ -n "$OUTSIDE" ]; then echo "scope NOT ENFORCED (see above)" >> "$WORK/head.txt"; else echo "scope OK" >> "$WORK/head.txt"; fi

mkdir -p "$WORK/tools/cargo" "$WORK/troot" "$WORK/tapp" "$WORK/it" || exit 2
ln -s "$PROJ/tools/cargo/bin" "$WORK/tools/cargo/bin" || exit 2
ln -s "$PROJ/tools/rustup" "$WORK/tools/rustup" || exit 2
export COAGENT_TOOLS="$WORK/tools"
run_in_clone() { ( cd "$WORK/clone" && . scripts/env.sh && "$@" ); }

# (2) the root programs the app's tests start, then the app's own suite.
CARGO_TARGET_DIR="$WORK/troot" run_in_clone cargo build --locked -p coagent-daemon -p coagent-cli --bins > "$WORK/build_root.log" 2>&1; RC=$?
echo "root programs build exit $RC" >> "$WORK/head.txt"
[ "$RC" -eq 0 ] || { cat "$WORK/head.txt"; exit 5; }
CARGO_TARGET_DIR="$WORK/tapp" COAGENT_TEST_BIN_DIR="$WORK/troot/debug" COAGENT_TEST_SCRATCH="$WORK/it" \
  run_in_clone cargo test --manifest-path apps/desktop/Cargo.toml --locked --no-fail-fast -- --test-threads=1 > "$WORK/app_test.log" 2>&1; RC=$?
echo "app tests exit $RC; ok lines $(/usr/bin/grep -i -c 'test result: ok' "$WORK/app_test.log"); failed lines $(/usr/bin/grep -i -c 'test result: FAILED' "$WORK/app_test.log")" >> "$WORK/head.txt"
[ "$RC" -eq 0 ] || { cat "$WORK/head.txt"; exit 6; }

# (3) the four per-target licence runs the owner's ruling fixed (MPL-2.0 for the app only).
for T in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do
  run_in_clone cargo deny --manifest-path apps/desktop/Cargo.toml -t "$T" check licenses > "$WORK/deny_$T.log" 2>&1; RC=$?
  echo "deny $T exit $RC" >> "$WORK/head.txt"
  [ "$RC" -eq 0 ] || { cat "$WORK/head.txt"; exit 7; }
done
echo "APP CHECK OK $BRANCH $HEAD_SHA" >> "$WORK/head.txt"
cat "$WORK/head.txt"
