#!/bin/bash
# stamp_gate.sh: run every MECHANICAL stamp check of design B3059 on one kit and print the M rows of its receipt (B3066).
#
# A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything: children run read-only and their
# output is held in memory; the rows go to stdout for the checker to paste into the receipt.
#   stamp_gate.sh <kit.md> --repo <scratch clone> --base <BASE sha40> [--tree <checkout at BASE>] [--drafting-base <sha>]
#                 [--project <project dir>] [--panes-file <file>] [--owned <file>] [--client-project <Client/Project>]
#                 [--gh <owner/repo>] [--key <lane key>]... [--file <pickup or note>]... [--report <drafter report>]
#                 [--census-patterns <file>] [--frozen-rules <file>]   (kit_census --patterns / frozen_conflicts --rules,
#                 for a kit without a CENSUS-PATTERNS / FROZEN-RULES block)
#   stamp_gate.sh --post <kit.md>          (after stamp_brief.py: item 8)
#   GH_CONFIG_DIR in the environment is used for GET calls only (stamp_paths_check, refs_zero); unset -> those legs NOT-RUN.
#
# LEGS (design 1a item -> instrument; each child is an existing or B3062/B3066 tool, never a copy of its logic):
#   K2a who_decided    stamp_gate_legs.py who_decided (grep + decision_queue.sh show + client_project equality)
#   K4  selectors      selector_check.py
#   K5  claims         stamp_check.py (STAMP mode: STAMP_CHECK_REPO=--tree) + sidecar_pick (5 lines at random)
#   K6a census         kit_census.py
#   K7  clock          stamp_gate_legs.py clock (CLOCK_X read from stamp_brief.py)
#   K9  lane_live      stamp_gate_legs.py lane_live (hit list; the coordinator reads it)
#   K12 never_run      stamp_gate_legs.py never_run (drafter report)
#   K13 frozen         frozen_conflicts.py
#   K15a partition     partition_check.py
#   K16a state words   state_words.py
#   K18 blobs          base_blobs_check.py
#   K19 paths          stamp_paths_check.py (GET)
#   K21 tools_sha, model_row (stamp_gate_legs.py), refs_zero (matching-refs heads/<bNNNx> = 0 with control heads/main > 0)
# VERDICT of a leg: rc 0 PASS, rc 1 FAIL, ANY other rc NOT-RUN (a child that cannot run is never PASS). A child that prints
# a `RESULT` line must print the verdict its rc says, or the leg is NOT-RUN (disagreement). stamp_check rc 1/3/4/5 = FAIL.
# RESULT stamp_gate: FAIL (rc 1) on any FAIL leg; else NOT-RUN (rc 3) on any NOT-RUN leg; else PASS (rc 0). rc 2 usage.
# Bash 3.2. Arms: tests/stamp_gate_arms.sh.
TOOLS="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="python3 -I"
usage() { sed -n '3,12p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//' >&2; exit 2; }
[ $# -ge 1 ] || usage

if [ "$1" = "--post" ]; then
  [ -n "$2" ] || usage
  out="$($PY "$TOOLS/stamp_gate_legs.py" post "$2" 2>&1)"; rc=$?
  printf '%s\n' "$out"
  case $rc in 0) echo "RESULT stamp_gate: PASS"; exit 0;; 1) echo "RESULT stamp_gate: FAIL"; exit 1;;
              *) echo "RESULT stamp_gate: NOT-RUN"; exit 3;; esac
fi

KIT="$1"; shift
REPO=""; BASE=""; TREE=""; DRAFT=""; PROJ=""; PANES=""; OWNED=""; CP=""; GHR=""; REPORT=""; CPAT=""; FRUL=""
KEYS=(); FILES=()
while [ $# -gt 0 ]; do
  case "$1" in
    --repo) REPO="$2";; --base) BASE="$2";; --tree) TREE="$2";; --drafting-base) DRAFT="$2";;
    --project) PROJ="$2";; --panes-file) PANES="$2";; --owned) OWNED="$2";; --client-project) CP="$2";;
    --gh) GHR="$2";; --report) REPORT="$2";; --census-patterns) CPAT="$2";; --frozen-rules) FRUL="$2";; --key) KEYS+=("$2");; --file) FILES+=("$2");;
    *) echo "stamp_gate: unknown argument $1" >&2; usage;;
  esac
  [ $# -ge 2 ] || usage
  shift 2
done
[ -f "$KIT" ] && [ -n "$REPO" ] && [ -n "$BASE" ] || usage

echo "KIT $KIT sha256 $(shasum -a 256 "$KIT" | cut -d' ' -f1)"
echo "BASE $BASE  REPO $REPO  TREE ${TREE:-none}  DRAFTING ${DRAFT:-none}  PROJECT ${PROJ:-none}"
echo "STARTED: $(date)"
NF=0; NN=0; NP=0; ROWS=""

row() { # item leg command rc out [has_result]
  local item="$1" leg="$2" cmd="$3" rc="$4" out="$5" res="$6" v dec ctl rl
  case "$rc" in 0) v=PASS;; 1) v=FAIL;; *) v=NOT-RUN;; esac
  if [ -n "$res" ]; then
    rl="$(printf '%s\n' "$out" | /usr/bin/grep -E '^RESULT [a-z_]+: (PASS|FAIL|NOT-RUN)$' | tail -n 1 | sed 's/^RESULT [a-z_]*: //')"
    if [ "$rl" != "$v" ]; then
      out="$out
DISAGREE: rc $rc says $v, RESULT line says '${rl:-none}'"; v=NOT-RUN
    fi
  fi
  case $v in PASS) NP=$((NP+1));; FAIL) NF=$((NF+1));; *) NN=$((NN+1));; esac
  dec="$(printf '%s\n' "$out" | /usr/bin/grep -E '^(RESULT|FAIL|UNNAMED|OVERLAP|NOT-RUN|DISAGREE|HELD/DROPPED|stamp_check:)|\| (ZERO|STATE|LANDED|LANE|UNPARSED|CONFLICT) \|' | head -n 4 | tr '\n' '~' | sed 's/~$//; s/~/ \/ /g; s/|/\\|/g')"
  ctl="$(printf '%s\n' "$out" | /usr/bin/grep -E 'CONTROL|FIRED' | head -n 1 | sed 's/|/\\|/g')"
  ROWS="$ROWS| $item | M | ${cmd//|/\\|} | $rc | ${dec:-"(no deciding line)"} | ${ctl:-"-"} | $v |
"
  echo "---- $item $leg: rc $rc -> $v"
  printf '%s\n' "$out" | sed 's/^/    /'
}
run() { # item leg has_result cmd...
  local item="$1" leg="$2" res="$3"; shift 3
  local out rc; out="$("$@" 2>&1)"; rc=$?
  row "$item" "$leg" "$*" "$rc" "$out" "$res"
}
skip() { row "$1" "$2" "(not run)" 3 "NOT-RUN: $3" ""; }

L="$TOOLS/stamp_gate_legs.py"
if [ -n "$CP" ]; then run K2a who_decided y $PY "$L" who_decided "$KIT" --client-project "$CP"
else skip K2a who_decided "no --client-project"; fi
run K4 selector_check y $PY "$TOOLS/selector_check.py" "$KIT" --repo "$REPO" --base "$BASE"
if [ -n "$TREE" ] && [ -d "$TREE" ]; then
  out="$(STAMP_CHECK_REPO="$TREE" $PY "$TOOLS/stamp_check.py" "$KIT" 2>&1)"; rc=$?
  case $rc in 3|4|5) rc2=1;; *) rc2=$rc;; esac
  row K5/K20 stamp_check "STAMP_CHECK_REPO=$TREE $PY $TOOLS/stamp_check.py $KIT (rc $rc)" "$rc2" "$out" ""
else skip K5/K20 stamp_check "no --tree (STAMP mode needs a checkout at BASE)"; fi
run K5 sidecar_pick y $PY "$L" sidecar_pick "$KIT"
a=(--repo "$REPO" --ref "$BASE"); [ -n "$CPAT" ] && a+=(--patterns "$CPAT")
run K6a kit_census y $PY "$TOOLS/kit_census.py" "$KIT" "${a[@]}"
run K7 clock y $PY "$L" clock "$KIT"
if [ ${#KEYS[@]} -gt 0 ] && [ ${#FILES[@]} -gt 0 ]; then
  a=(); for k in "${KEYS[@]}"; do a+=(--key "$k"); done; for f in "${FILES[@]}"; do a+=(--file "$f"); done
  run K9 lane_live y $PY "$L" lane_live "$KIT" "${a[@]}"
else skip K9 lane_live "no --key/--file (lane id and keys; the pickup and today's note)"; fi
if [ -n "$REPORT" ]; then run K12 never_run y $PY "$L" never_run "$KIT" --report "$REPORT"
else skip K12 never_run "no --report (the drafter report)"; fi
if [ -f "$TOOLS/frozen_conflicts.py" ]; then a=(--repo "$REPO" --base "$BASE"); [ -n "$FRUL" ] && a+=(--rules "$FRUL")
  run K13 frozen_conflicts y $PY "$TOOLS/frozen_conflicts.py" "$KIT" "${a[@]}"
else skip K13 frozen_conflicts "tools/frozen_conflicts.py is not built"; fi
if [ -n "$PROJ" ]; then
  a=(--lanes-root "$PROJ/.tools" --status-dir "$PROJ/1_Project_Definition/Briefs" --project "$PROJ")
  [ -n "$OWNED" ] && a+=(--owned "$OWNED"); [ -n "$PANES" ] && a+=(--panes-file "$PANES")
  run K15a partition_check y $PY "$TOOLS/partition_check.py" "$KIT" "${a[@]}"
else skip K15a partition_check "no --project"; fi
if [ -n "$DRAFT" ]; then run K16a state_words y $PY "$TOOLS/state_words.py" "$KIT" --repo "$REPO" --drafting-base "$DRAFT" --base "$BASE"
else skip K16a state_words "no --drafting-base"; fi
a=(--repo "$REPO" --ref "$BASE"); [ -n "$DRAFT" ] && a+=(--drafting-base "$DRAFT"); [ -n "$OWNED" ] && a+=(--owned "$OWNED")
run K18 base_blobs_check y $PY "$TOOLS/base_blobs_check.py" "$KIT" "${a[@]}"
if [ -n "$GHR" ] && [ -n "$GH_CONFIG_DIR" ]; then
  # stamp_paths_check exits 1 when its OWN GET fails (`stamp_paths_check: gh api ... failed rc N`): that is a check that
  # did not run, so it is NOT-RUN here, never FAIL and never PASS (proposal B3066 P1: the tool should exit 3 itself)
  out="$($PY "$TOOLS/stamp_paths_check.py" "$KIT" "$GHR" "$BASE" --gh-config "$GH_CONFIG_DIR" --show 20 2>&1)"; rc=$?
  rc2=$rc
  if [ $rc -eq 1 ] && printf '%s\n' "$out" | /usr/bin/grep -q -E '^stamp_paths_check: gh api .* failed rc'; then
    rc2=3; out="$out
NOT-RUN: stamp_paths_check's own GET failed (rc 1 from the tool = did not run)"
  fi
  row K19 stamp_paths_check "$PY $TOOLS/stamp_paths_check.py $KIT $GHR $BASE --gh-config $GH_CONFIG_DIR --show 20 (rc $rc)" "$rc2" "$out" ""
  PFX="$(basename "$KIT" | sed -n 's/^[0-9-]*_B\([0-9]*[A-Za-z]\{0,1\}\)_.*/b\1/p' | tr 'A-Z' 'a-z')"
  if [ -n "$PFX" ]; then
    c="$(gh api -X GET "repos/$GHR/git/matching-refs/heads/main" --jq length 2>&1)"; crc=$?
    o="$(gh api -X GET "repos/$GHR/git/matching-refs/heads/$PFX" --jq length 2>&1)"; orc=$?
    msg="matching-refs heads/$PFX: $o (rc $orc); CONTROL heads/main: $c (rc $crc)"
    if [ $crc -ne 0 ] || [ $orc -ne 0 ] || ! [ "$c" -gt 0 ] 2>/dev/null || ! [ "$o" -ge 0 ] 2>/dev/null; then
      row K21 refs_zero "gh api -X GET repos/$GHR/git/matching-refs/heads/$PFX" 3 "NOT-RUN: $msg (control not FIRED or GET failed)" ""
    elif [ "$o" -eq 0 ]; then row K21 refs_zero "gh api -X GET repos/$GHR/git/matching-refs/heads/$PFX" 0 "$msg FIRED" ""
    else row K21 refs_zero "gh api -X GET repos/$GHR/git/matching-refs/heads/$PFX" 1 "FAIL: $msg FIRED" ""; fi
  else skip K21 refs_zero "no B-number in the kit's file name"; fi
else skip K19 stamp_paths_check "no --gh or GH_CONFIG_DIR"; skip K21 refs_zero "no --gh or GH_CONFIG_DIR"; fi
run K21 tools_sha y $PY "$L" tools_sha "$KIT"
run K21 model_row y $PY "$L" model_row "$KIT"

echo "ENDED: $(date)"
echo
echo "| Item | Class | Instrument (exact command, absolute paths) | rc | Printed (verbatim, the deciding lines) | Control (what fired) | Verdict |"
echo "|---|---|---|---|---|---|---|"
printf '%s' "$ROWS"
echo
echo "legs: PASS $NP, FAIL $NF, NOT-RUN $NN"
if [ $NF -gt 0 ]; then echo "RESULT stamp_gate: FAIL"; exit 1; fi
if [ $NN -gt 0 ]; then echo "RESULT stamp_gate: NOT-RUN"; exit 3; fi
echo "RESULT stamp_gate: PASS"; exit 0
