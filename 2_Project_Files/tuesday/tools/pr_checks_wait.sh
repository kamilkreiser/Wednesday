#!/bin/bash
# pr_checks_wait.sh <owner/repo> <pr number> <head sha> [interval-seconds] [max-minutes]
#                   [--min-checks N] [--accept-superseded] [--superseding <check-run id>]...
#
# Waits until every GATED check-run on <head sha> has completed, then prints the table and exits 0 (all success, neutral or
# skipped) or 1 (any other conclusion). Run it as a tracked background task (run_in_background): its exit is the wake.
# Uses the caller's GH_CONFIG_DIR (export the project's own before running it).
#
# WHY (ledger _ledger_laptop_datasec.md 2026-10-17: a hand-written waiter grouped `.conclusion // .state` and counted
# in-progress checks as finished): the PENDING set is counted explicitly (status not "completed"), and a read that
# returns no check-runs at all is "not started", never "done". Also refuses if the PR head moved off <head sha>.
#
# --min-checks N (2026-11-18, ledger row s287): "all completed" is only "done" once at least N distinct check names
# exist. On NexusAI #220 this tool printed ALL GREEN one second after the PR opened, on a set of 1 of 7. Below N it
# keeps waiting (pending = expected but not yet created). Known repos have a default (EXPECTED below, each measured
# from a merged PR's check table); any other repo REFUSES to start without --min-checks (rc 2): an expected set
# nobody wrote down is the bug this flag exists for.
#
# MIXED (2026-11-18, same row): if a name's GATED run is green but an OLDER completed run of the same name in a
# pull_request suite of the same workflow is not, the verdict is "NOT GREEN (MIXED)" rc 5. --accept-superseded
# downgrades that to a printed warning, for a deliberate re-trigger (pr_retrigger.sh) whose older failure is the run
# you replaced; say so wherever you act on it.
#
# SUITES (v2, 2026-12-01, ledger s353 row: after a job re-run on OXPd #104 v1 printed ALL GREEN from the branch PUSH
# run's linux job while the PR run's re-run was still running). The gate reads ONLY the pull_request suites (and
# non-Actions app suites such as CodeQL), per workflow the newest such suite, per name the largest check-run id in it;
# push runs are printed as INFO and never gate. check-runs are read with filter=all (the default filter=latest hides
# the superseded run MIXED needs). Every row prints its suite id. A table that mixes suites for one name or one
# workflow is REFUSED rc 6. See pr_checks_newest.py's header for the rules and the measured heads.
# --superseding <check-run id> (repeatable): after you POST a job re-run, name the run you replaced; that name stays
# PENDING until a run with a larger id exists in the same suite, and that one failure is not MIXED. Arm the waiter
# AFTER the re-run POST returns, never in the same message (ledger s353).
# Exit codes: 0 green, 1 not green, 2 usage/refused input, 3 head moved, 4 gave up, 5 mixed, 6 mixed suites,
# 8 CodeQL completed but not exactly success (neutral = no comparison made; 2026-12-03).
POS=(); MIN=""; ACCEPT=0; SUP=()
while [ $# -gt 0 ]; do
  case "$1" in
    --min-checks) MIN="$2"; shift 2 ;;
    --accept-superseded) ACCEPT=1; shift ;;
    --superseding) case "$2" in ''|*[!0-9]*) echo "REFUSED: --superseding takes a check-run id, got '$2'" >&2; exit 2 ;; esac
                   SUP+=(--superseding "$2"); shift 2 ;;
    *) POS+=("$1"); shift ;;
  esac
done
R="${POS[0]}"; N="${POS[1]}"; SHA="${POS[2]}"; I="${POS[3]:-60}"; MAX="${POS[4]:-40}"
[ -n "$R" ] && [ -n "$N" ] && [ -n "$SHA" ] || { echo "usage: pr_checks_wait.sh <owner/repo> <pr> <head sha> [interval] [max-min] [--min-checks N] [--accept-superseded] [--superseding ID]..." >&2; exit 2; }
# Expected distinct check names per repo, read from a merged PR's table (source in the comment).
EXPECTED_datasecau_Reporting_Dashboard_Au=7   # NexusAI #216/#218 tables 2026-11-18: CodeQL, Analyze x3, audit-production-deps, build, scan (re-read on #281 2026-12-01: same 7)
EXPECTED_datasecau_OXPd_2=8                   # OXPd #103/#105 pull_request tables 2026-12-01: CodeQL, Analyze x3, linux, rules, secret-scan, windows
if [ -z "$MIN" ]; then
  V="EXPECTED_$(printf '%s' "$R" | tr '/-' '__')"
  MIN="${!V}"
  [ -n "$MIN" ] || { echo "REFUSED: no expected check count for $R; pass --min-checks N (count the names on the last merged PR's table)" >&2; exit 2; }
fi
case "$MIN" in ''|*[!0-9]*|0) echo "REFUSED: --min-checks must be a positive integer, got '$MIN'" >&2; exit 2 ;; esac
HERE="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SEL() { printf '{"checks":%s,"runs":%s}' "$T" "$W" | python3 -I "$HERE/pr_checks_newest.py" --pr "$N" "${SUP[@]}" "$@"; }
START=$(date +%s)
while :; do
  HEAD=$(gh api -X GET "repos/$R/pulls/$N" --jq .head.sha 2>&1)
  [ "$HEAD" = "$SHA" ] || { echo "REFUSED: #$N head is $HEAD, not $SHA"; exit 3; }
  # check-runs FIRST, runs SECOND: the runs read is then at least as new, so an unmapped suite means a race (rc 7, re-read)
  T=$(gh api -X GET "repos/$R/commits/$SHA/check-runs?filter=all&per_page=100" 2>&1) || { echo "$(date +%H:%M:%S) check-runs read failed (UNKNOWN), retrying"; sleep "$I"; continue; }
  W=$(gh api -X GET "repos/$R/actions/runs?head_sha=$SHA&per_page=100" 2>&1) || { echo "$(date +%H:%M:%S) runs read failed (UNKNOWN), retrying"; sleep "$I"; continue; }
  ROWS=$(SEL); RC=$?
  case "$RC" in
    0) ;;
    7) echo "$(date +%H:%M:%S) $ROWS"; sleep "$I"; continue ;;
    6) printf '%s\n' "$ROWS"; SEL --info; echo "NOT GREEN (MIXED SUITES): #$N a gated name or workflow reads from two suites; read the INFO lines"; exit 6 ;;
    *) printf '%s\n' "$ROWS"; echo "REFUSED: selector rc $RC on #$N"; exit 2 ;;
  esac
  TOTAL=$(printf '%s\n' "$ROWS" | /usr/bin/grep -c -i -E '.')
  PEND=$(printf '%s\n' "$ROWS" | /usr/bin/grep -c -v -i -E '^completed')
  echo "$(date +%H:%M:%S) #$N gated checks $TOTAL of at least $MIN expected, pending $PEND"
  if [ "$TOTAL" -ge "$MIN" ] && [ "$PEND" -eq 0 ]; then
    printf '%s\n' "$ROWS"
    SEL --info
    BAD=$(printf '%s\n' "$ROWS" | /usr/bin/grep -c -v -i -E '^completed	(success|neutral|skipped)	')
    [ "$BAD" -eq 0 ] || { echo "NOT GREEN: #$N $BAD check(s)"; exit 1; }
    # CODEQL MUST BE SUCCESS (2026-12-03, ledger s365 row: on OXPd #141 this tool printed ALL GREEN with
    # 'completed neutral CodeQL' in its own table; that neutral meant 'Code scanning cannot determine the alerts
    # introduced by this pull request' = no comparison made, and GitHub held the PR). neutral/skipped stay green for
    # other jobs; the CodeQL summary must read exactly success. rc 8, with its output title and summary printed.
    CQBAD=$(printf '%s\n' "$ROWS" | awk -F'\t' '$3=="CodeQL" && !($1=="completed" && $2=="success")')
    if [ -n "$CQBAD" ]; then
      printf '%s\n' "$CQBAD"
      CQID=$(printf '%s\n' "$CQBAD" | head -1 | sed -n 's/.*id=\([0-9][0-9]*\).*/\1/p')
      [ -n "$CQID" ] && gh api -X GET "repos/$R/check-runs/$CQID" --jq '"CodeQL output title: \(.output.title)\nCodeQL output summary: \(.output.summary)"' 2>&1 | head -12
      echo "NOT GREEN (CODEQL NOT SUCCESS): #$N the CodeQL check must conclude exactly 'success'; never merge on neutral, never seek a bypass"
      exit 8
    fi
    MIXED=$(SEL --mixed)
    if [ -n "$MIXED" ]; then
      printf '%s\n' "$MIXED"
      [ "$ACCEPT" -eq 1 ] || { echo "NOT GREEN (MIXED): #$N an older run of a green check failed in a pull_request suite on this head; read both runs (or --accept-superseded for a deliberate re-trigger)"; exit 5; }
      echo "WARNING: superseded older failures accepted by --accept-superseded"
    fi
    echo "ALL GREEN: #$N $SHA ($TOTAL gated checks from the pull_request suites, at least $MIN expected; suite ids per row above)"
    # RULES CARD AT THE MERGE (2026-11-18, rules-card audit P3): advisory on stderr, never changes the exit code,
    # silent for a seat without a card file.
    python3 "$(dirname "$0")/../../tools/rules_card.py" --at merge --primary --if-card --top 8 >&2 2>/dev/null || true
    exit 0
  fi
  [ $(( $(date +%s) - START )) -ge $((MAX*60)) ] && { echo "GAVE UP after ${MAX} min ($TOTAL of at least $MIN gated checks); pending set:"; printf '%s\n' "$ROWS" | /usr/bin/grep -v -i -E '^completed'; exit 4; }
  sleep "$I"
done
