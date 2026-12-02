#!/bin/bash
# main_checks_wait.sh <owner/repo> <sha40> <expected-count> [interval-seconds] [max-minutes]
#
# Waits until a commit (normally main after a landing) has at least <expected-count> check-runs and
# every one is completed, then prints the table and exits 0 if all are success/neutral/skipped, 1 otherwise,
# 3 on timeout, 2 on usage. Uses the caller's GH_CONFIG_DIR. Run it as a tracked background task.
#
# WHY (Tuesday s363, 2026-12-02, ledger row the same day): a hand-written waiter on main 43e854cb piped
# the check_runs ARRAY into `.total_count` in jq, so every poll printed a jq error instead of a count and
# the waiter could never fire; main was green for minutes before anyone noticed. This tool reads one JSON
# object per poll with python and refuses to treat an unreadable answer as "not done yet" silently: every
# poll prints its counts, and an unreadable answer is printed as UNREADABLE with gh's own stderr.
set -u
REPO="${1:?usage: main_checks_wait.sh <owner/repo> <sha40> <expected-count> [interval] [max-minutes]}"
SHA="${2:?sha40 required}"; WANT="${3:?expected count required}"
IV="${4:-60}"; MAX="${5:-90}"
case "$SHA" in *[!0-9a-f]*|'') echo "REFUSED: sha must be 40 lower-case hex, got '$SHA'" >&2; exit 2;; esac
[ "${#SHA}" -eq 40 ] || { echo "REFUSED: sha must be 40 hex, got ${#SHA} chars" >&2; exit 2; }
end=$(( $(date +%s) + MAX*60 ))
while :; do
  raw=$(gh api "repos/$REPO/commits/$SHA/check-runs?per_page=100" 2>&1); rc=$?
  line=$(printf '%s' "$raw" | python3 -I -c '
import json,sys
try:
    d=json.load(sys.stdin)
    runs=d["check_runs"]
except Exception as e:
    print("UNREADABLE", type(e).__name__); sys.exit()
done=[r for r in runs if r.get("status")=="completed"]
bad=[r["name"] for r in done if r.get("conclusion") not in ("success","neutral","skipped")]
print(len(runs), len(done), ",".join(bad) or "-")
')
  echo "$(date +%H:%M:%S) $SHA check-runs: $line (gh rc $rc)"
  set -- $line
  if [ "${1:-}" != "UNREADABLE" ] && [ "${1:-0}" -ge "$WANT" ] && [ "$1" = "${2:-x}" ]; then
    printf '%s' "$raw" | python3 -I -c 'import json,sys; [print(r["name"], r["status"], r["conclusion"]) for r in json.load(sys.stdin)["check_runs"]]'
    if [ "${3:-}" = "-" ]; then echo "MAIN GREEN: $SHA ($1 of $1 completed, all success/neutral/skipped)"; exit 0; fi
    echo "MAIN NOT GREEN: $SHA failing: $3"; exit 1
  fi
  [ "$(date +%s)" -ge "$end" ] && { echo "TIMEOUT: $SHA last: $line"; exit 3; }
  sleep "$IV"
done
