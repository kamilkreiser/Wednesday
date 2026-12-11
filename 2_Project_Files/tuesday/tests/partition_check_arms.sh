#!/bin/bash
# partition_check_arms.sh: fire and quiet arms for tools/partition_check.py (B3062, 2026-12-11). A bare call builds a
# planted lanes tree under tuesday/.trials/arms-partition/ (copies only; the OXPd tree is READ), runs every arm and prints
# `ARMS partition_check: <ok> of <n>`; rc 0 only when every arm behaved.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/partition_check.py"; W="$T/.trials/arms-partition"
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2'; PB="$P/1_Project_Definition/Briefs"
KA="$T/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md.pre-s551-stamp"
KC="$T/briefs/2026-12-11_B3050C_SEAT-R458_oxpd-records-timeout-sunday-and-gate-minors.md.pre-s550-stamp"
OK=0; N=0
arm() {
  local label="$1" want="$2" text="$3"; shift 3; N=$((N+1))
  local out rc; out="$("$@" 2>&1)"; rc=$?
  printf '%s\n' "$out" > "$W/$label.out"
  if [ "$rc" = "$want" ] && printf '%s\n' "$out" | /usr/bin/grep -q -F -- "$text"; then
    OK=$((OK+1)); echo "ARM $label: OK (rc $rc; saw '$text')"
  else
    echo "ARM $label: BROKEN (rc $rc, wanted $want; '$text' $(printf '%s\n' "$out" | /usr/bin/grep -c -F -- "$text") times)"
    printf '%s\n' "$out" | tail -n 8 | sed 's/^/    /'
  fi
}
# planted tree (a new folder per run; an older one is moved aside, never deleted)
[ -d "$W" ] && mv "$W" "$W.prev-$(date +%Y%m%d%H%M%S)"
mkdir -p "$W/lanes/b2947a-x412/gate" "$W/lanes/b9001a-x901/gate" "$W/lanes/b9002a-x902/gate" "$W/status" "$W/lanes-live412/b2947a-x412/gate" "$W/status-live412"
cp "$P/.tools/b2947a-x412/gate/owned_x412.txt" "$W/lanes/b2947a-x412/gate/"
cp "$PB/2026-12-09_B2947A_X412_STATUS.md" "$W/status/"
printf 'tests/Datasec.Suite.Panel.Tests/ShellPageTests.cs\tM\n' > "$W/lanes/b9001a-x901/gate/owned_x901.txt"
printf 'PROGRESS B9001A-X901: PENDING\nWORKING: Step 2 planted live lane (B3062 arm)\n' > "$W/status/2026-12-11_B9001A_X901_STATUS.md"
printf 'BACKLOG.md\n' > "$W/lanes/b9002a-x902/gate/owned_x902.txt"
printf 'READY B9002A-X902: planted, finished by STATUS but its pane is open\n' > "$W/status/2026-12-11_B9002A_X902_STATUS.md"
cp "$P/.tools/b2947a-x412/gate/owned_x412.txt" "$W/lanes-live412/b2947a-x412/gate/"
{ cat "$PB/2026-12-09_B2947A_X412_STATUS.md"; echo 'WORKING: Step 2 (planted: the same lane, not finished)'; } > "$W/status-live412/2026-12-09_B2947A_X412_STATUS.md"
printf 'BACKLOG.md\nCLARIFICATIONS.md\nSETUP_RUNBOOK.md\n' > "$W/owned-r458.txt"
printf '%%0|tuesday\n%%2278|Tuesday/X473-scripts\n' > "$W/panes-quiet.txt"
printf '%%0|tuesday\n%%9902|Datasec/OXPd2-X902\n' > "$W/panes-x902.txt"
: > "$W/panes-empty.txt"
COMMON="--project $P"
# QUIET (R458's 12-11 false STOP): kit B3050C's records paths against the FINISHED X412 lane (its real owned list and
# its real STATUS, copied) -> "finished, not counted", PASS
mkdir -p "$W/only412/b2947a-x412/gate"; cp "$W/lanes/b2947a-x412/gate/owned_x412.txt" "$W/only412/b2947a-x412/gate/"
arm quiet-only-x412 0 "RESULT partition_check: PASS" python3 -I "$TOOL" "$KC" --lanes-root "$W/only412" --status-dir "$W/status" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-quiet.txt"
# FIRE: the same X412 list with a non-final STATUS tail -> LIVE -> OVERLAP on BACKLOG.md
arm fire-x412-live 1 "OVERLAP: b2947a-x412 (X412, LIVE (STATUS tail not final)) owns BACKLOG.md" python3 -I "$TOOL" "$KC" --lanes-root "$W/lanes-live412" --status-dir "$W/status-live412" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-quiet.txt"
# FIRE: a planted LIVE lane owning one of B3050A's paths -> FAIL (OVERLAP SPT)
mkdir -p "$W/only901/b9001a-x901/gate"; cp "$W/lanes/b9001a-x901/gate/owned_x901.txt" "$W/only901/b9001a-x901/gate/"
arm fire-planted-live 1 "OVERLAP: b9001a-x901 (X901, LIVE (STATUS tail not final)) owns tests/Datasec.Suite.Panel.Tests/ShellPageTests.cs" python3 -I "$TOOL" "$KA" --lanes-root "$W/only901" --status-dir "$W/status" --project "$P" --panes-file "$W/panes-quiet.txt"
# FIRE: a lane whose STATUS reads READY but whose pane is open -> LIVE by pane
mkdir -p "$W/only902/b9002a-x902/gate"; cp "$W/lanes/b9002a-x902/gate/owned_x902.txt" "$W/only902/b9002a-x902/gate/"
arm fire-open-pane 1 "OVERLAP: b9002a-x902 (X902, LIVE (pane %9902)) owns BACKLOG.md" python3 -I "$TOOL" "$KC" --lanes-root "$W/only902" --status-dir "$W/status" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-x902.txt"
arm quiet-closed-pane 0 "RESULT partition_check: PASS" python3 -I "$TOOL" "$KC" --lanes-root "$W/only902" --status-dir "$W/status" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-quiet.txt"
# NOT-RUN: a pane list of 0 panes
arm no-panes 3 "RESULT partition_check: NOT-RUN" python3 -I "$TOOL" "$KC" --lanes-root "$W/only412" --status-dir "$W/status" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-empty.txt"
# NOT-RUN: a kit with no owned list (B3050C writes its own list in prose, so without --owned there is none)
arm no-owned 3 "no owned list for this kit" python3 -I "$TOOL" "$KC" --lanes-root "$W/only412" --status-dir "$W/status" --project "$P" --panes-file "$W/panes-quiet.txt"
# NOT-RUN: status_watch.sh's marker line unreadable
printf '#!/bin/bash\necho no case line here\n' > "$W/status_watch_broken.sh"
arm markers-unreadable 3 "final markers unreadable" python3 -I "$TOOL" "$KC" --lanes-root "$W/only412" --status-dir "$W/status" --project "$P" --owned "$W/owned-r458.txt" --panes-file "$W/panes-quiet.txt" --status-watch "$W/status_watch_broken.sh"
# REAL TREE (read only): the OXPd lanes now, kit B3050C's records paths; X412 must read finished, not counted
arm real-x412-not-counted 0 "| b2947a-x412 | X412 | 13 | READY B2947A-X412: 02 1543 lines | 05 316 lines, pdf | jira OXPD2-55 2 | finished, not counted |" python3 -I "$TOOL" "$KC" --lanes-root "$P/.tools" --status-dir "$PB" --project "$P" --owned "$W/owned-r458.txt"
arm real-list-live 0 "LIVE LANES (for a commission):" python3 -I "$TOOL" --list-live --lanes-root "$P/.tools" --status-dir "$PB" --project "$P"
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS partition_check: $OK of $N"
[ "$OK" = "$N" ]
