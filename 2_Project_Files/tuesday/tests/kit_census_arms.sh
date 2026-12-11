#!/bin/bash
# kit_census_arms.sh: fire and quiet arms for tools/kit_census.py (B3062, 2026-12-11). A bare call runs every arm,
# prints one line per arm and `ARMS kit_census: <ok> of <n>`; rc 0 only when every arm behaved, else 1.
# Needs the scratch clone tuesday/.trials/oxpd2 holding 894acec6 (made by `git clone --no-checkout --no-hardlinks`
# from the X466 lane clone; never a project repo). Writes only under tuesday/.trials/arms-kit_census/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/kit_census.py"; FX="$T/tests/fixtures/b3062"; TR="$T/.trials"; W="$TR/arms-kit_census"
REPO="$TR/oxpd2"; REF=894acec6c1e4a3126285234538f7c71b233f41e9
KIT="$T/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md.pre-s551-stamp"
mkdir -p "$W"; OK=0; N=0
arm() { # arm <label> <expected rc> <text that must appear> <cmd...>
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
[ -f "$KIT" ] || { echo "ARMS kit_census: NOT-RUN (the B3050A pre-stamp kit is absent: $KIT)"; exit 3; }
git -C "$REPO" --no-optional-locks cat-file -e "$REF^{commit}" || { echo "ARMS kit_census: NOT-RUN ($REPO lacks $REF)"; exit 3; }
# FIRE: the pre-stamp kit's census at 894acec6 must FAIL naming SPT:207 (X466's 15:48 STOP)
arm fire-SPT207 1 "UNNAMED: SPT:207" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --patterns "$FX/census_b3050a_prestamp.txt"
# QUIET: the same census with ANSWER-1's four non-pins named (SPT:207 among them) -> PASS
arm quiet-answer1 0 "RESULT kit_census: PASS" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --patterns "$FX/census_b3050a_answer1.txt"
# EMPTY: a pattern with 0 hits -> NOT-RUN, never PASS
arm empty-pattern 3 "RESULT kit_census: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --patterns "$FX/census_zero_pattern.txt"
# BLOCK: the same bodies as a ```CENSUS-PATTERNS block inside a copy of the kit (the DRAFTER_RULES form)
{ cat "$KIT"; printf '\n```CENSUS-PATTERNS\n'; cat "$FX/census_b3050a_prestamp.txt"; printf '```\n'; } > "$W/kit-block-fire.md"
{ cat "$KIT"; printf '\n```CENSUS-PATTERNS\n'; cat "$FX/census_b3050a_answer1.txt"; printf '```\n'; } > "$W/kit-block-quiet.md"
arm block-fire 1 "UNNAMED: SPT:207" python3 -I "$TOOL" "$W/kit-block-fire.md" --repo "$REPO" --ref "$REF"
arm block-quiet 0 "RESULT kit_census: PASS" python3 -I "$TOOL" "$W/kit-block-quiet.md" --repo "$REPO" --ref "$REF"
# NO CENSUS AT ALL: the pre-stamp kit has no block and no --patterns -> NOT-RUN
arm no-block 3 "has no \`\`\`CENSUS-PATTERNS block" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF"
# STALE NOT-A-PIN: a not-a-pin pointer to a line no pattern hits -> FAIL
{ cat "$FX/census_b3050a_answer1.txt"; echo "NOT-A-PIN SPT:206 planted stale pointer"; } > "$W/stale.txt"
arm stale-not-a-pin 1 "STALE NOT-A-PIN SPT:206" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --patterns "$W/stale.txt"
# UNREADABLE REF: git cannot read -> NOT-RUN with git's own stderr
arm bad-ref 3 "RESULT kit_census: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref 0000000000000000000000000000000000000000 --patterns "$FX/census_b3050a_answer1.txt"
# BARE CALL: usage, rc 2
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS kit_census: $OK of $N"
[ "$OK" = "$N" ]
