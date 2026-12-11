#!/bin/bash
# state_words_arms.sh: fire and quiet arms for tools/state_words.py (B3062, 2026-12-11). A bare call runs every arm and
# prints `ARMS state_words: <ok> of <n>`; rc 0 only when every arm behaved. Needs tuesday/.trials/oxpd2 (it holds
# d1092ee0 = PR 213, the B2714A drafting base, and e373a5e8 = PR 214). Writes only tuesday/.trials/arms-state_words/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/state_words.py"; W="$T/.trials/arms-state_words"; REPO="$T/.trials/oxpd2"
KIT="$T/briefs/2026-12-06_B2714A_SEAT-R429_oxpd2-records-prs-211-212-213-gate-findings.md.pre-stamp"
D213=d1092ee0e869ce6820fd746536c2cf9b2f173810
P214="$(git -C "$REPO" --no-optional-locks log --format=%H --grep='(#214)' 894acec6c1e4a3126285234538f7c71b233f41e9 | head -n 1)"
mkdir -p "$W"; OK=0; N=0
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
[ -n "$P214" ] || { echo "ARMS state_words: NOT-RUN (no (#214) commit in $REPO)"; exit 3; }
echo "PR 214 squash in the scratch clone: $P214"
# FIRE: B2714A's frozen H-NOTDONE ("in build, not landed") against main after PR 214 -> a STATE hit on that line
arm fire-H-NOTDONE 1 "| STATE | 200 | in build | - Not done by this pass" python3 -I "$TOOL" "$KIT" --repo "$REPO" --drafting-base "$D213" --base "$P214"
/usr/bin/grep -F "#214" "$W/fire-H-NOTDONE.out" | head -n 2 | sed 's/^/    landed: /'
# FIRE: a lane name the coordinator passes (the sign-in lane's seat X299), anywhere in the kit
arm fire-lane-X299 1 "| LANE |" python3 -I "$TOOL" "$KIT" --repo "$REPO" --drafting-base "$D213" --base "$P214" --lane X299
# FIRE: a landed PR number in the kit's prose (a planted line naming pull request 214 as in flight)
{ cat "$KIT"; echo "Planted for the arm: pull request 214 is still in flight."; } > "$W/kit-pr214.md"
arm fire-landed-pr 1 "| LANDED |" python3 -I "$TOOL" "$W/kit-pr214.md" --repo "$REPO" --drafting-base "$D213" --base "$P214"
# QUIET: the same kit, main NOT moved (drafting = BASE = d1092ee0): state words are INFO, 0 hits, control fired
arm quiet-not-moved 0 "hits: 0" python3 -I "$TOOL" "$KIT" --repo "$REPO" --drafting-base "$D213" --base "$D213"
/usr/bin/grep -c -F "INFO (main not moved" "$W/quiet-not-moved.out" | sed 's/^/    INFO lines (state words true as drafted): /'
# QUIET: a kit with no state words in its frozen text, main moved -> 0 hits with the control token found
printf '# planted kit\n```\n[[TEXT T1]]\n- The pass recorded items 1 and 2.\n```\n' > "$W/kit-clean.md"
arm quiet-clean-moved 0 "CONTROL planted 'this lane is in build': matched (FIRED)" python3 -I "$TOOL" "$W/kit-clean.md" --repo "$REPO" --drafting-base "$D213" --base "$P214"
# NOT-RUN: no fenced block (and no --whole)
printf '# a kit with no frozen block; it is in build\n' > "$W/kit-nofence.md"
arm no-frozen 3 "RESULT state_words: NOT-RUN" python3 -I "$TOOL" "$W/kit-nofence.md" --repo "$REPO" --drafting-base "$D213" --base "$P214"
arm whole-fires 1 "| STATE | 1 | in build |" python3 -I "$TOOL" "$W/kit-nofence.md" --repo "$REPO" --drafting-base "$D213" --base "$P214" --whole
# NOT-RUN: an unreadable sha
arm bad-sha 3 "RESULT state_words: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$REPO" --drafting-base 0000000000000000000000000000000000000000 --base "$P214"
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS state_words: $OK of $N"
[ "$OK" = "$N" ]
