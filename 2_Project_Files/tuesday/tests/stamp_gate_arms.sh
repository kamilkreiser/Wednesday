#!/bin/bash
# stamp_gate_arms.sh: fire and quiet arms for tools/stamp_gate.sh and tools/stamp_gate_legs.py (B3066, 2026-12-11).
# A bare call runs every arm and prints `ARMS stamp_gate: <ok> of <n>`; rc 0 only when every arm behaved. Needs
# tuesday/.trials/oxpd2 (holds 894acec6) and .trials/oxpd2-tree-894acec6 (a checkout at 894acec6). Writes only under
# tuesday/.trials/arms-stamp_gate/ (a copy of the tools for the broken-child arms, a scratch git repo for tools_sha).
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
G="$T/tools/stamp_gate.sh"; LEGS="$T/tools/stamp_gate_legs.py"; FX="$T/tests/fixtures/b3066"; W="$T/.trials/arms-stamp_gate"
OX="$T/.trials/oxpd2"; TREE="$T/.trials/oxpd2-tree-894acec6"; OXB=894acec6c1e4a3126285234538f7c71b233f41e9
KPRE="$(ls "$T"/briefs/*B3050A*launcher-tile-on.md.pre-s551-stamp)"
KST="$T/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md"
CEN="$T/tests/fixtures/b3062/census_b3050a_prestamp.txt"
[ -d "$W" ] && mv "$W" "$W.prev-$(date +%Y%m%d%H%M%S)"
mkdir -p "$W"; OK=0; N=0
arm() {
  local label="$1" want="$2" text="$3"; shift 3; N=$((N+1))
  local out rc; out="$("$@" 2>&1)"; rc=$?
  printf '%s\n' "$out" > "$W/$label.out"
  if [ "$rc" = "$want" ] && printf '%s\n' "$out" | /usr/bin/grep -q -F -- "$text"; then
    OK=$((OK+1)); echo "ARM $label: OK (rc $rc; saw '$text')"
  else
    echo "ARM $label: BROKEN (rc $rc, wanted $want; '$text' $(printf '%s\n' "$out" | /usr/bin/grep -c -F -- "$text") times)"
    printf '%s\n' "$out" | tail -n 6 | sed 's/^/    /'
  fi
}
# FIRE (a child's fire propagates): the B3050A pre-stamp kit with its prose census -> K6a FAIL naming SPT:207, gate FAIL
arm fire-census-propagates 1 "UNNAMED: SPT:207" bash "$G" "$KPRE" --repo "$OX" --base "$OXB" --tree "$TREE" \
  --drafting-base b5569e92 --census-patterns "$CEN" --client-project Datasec/OXPd
/usr/bin/grep -E '^\| K6a |^RESULT stamp_gate|^legs:' "$W/fire-census-propagates.out" | sed 's/^/    /' | cut -c1-120
# NOT-RUN, never PASS: every leg that needs git reads a repo that does not exist; the planted kit has no other fault
printf '# planted kit\nIt writes BACKLOG.md only.\nREAD-WHOLE-BY-TUESDAY: DONE\n' > "$W/kit-plain.md"
arm child-cannot-run 3 "RESULT stamp_gate: NOT-RUN" bash "$G" "$W/kit-plain.md" --repo "$W/no-such-repo" --base "$OXB"
/usr/bin/grep -c -E '\| PASS \|$' "$W/child-cannot-run.out" | sed 's/^/    PASS rows (legs that need no repo): /'
# NOT-RUN on a child that exits 0 with no RESULT line, and on one that crashes rc 1 with none (copies of the tools)
mkdir -p "$W/tools-rc0" "$W/tools-crash"
cp "$T"/tools/stamp_gate.sh "$T"/tools/*.py "$W/tools-rc0/"; cp "$T"/tools/stamp_gate.sh "$T"/tools/*.py "$W/tools-crash/"
printf 'import sys\nsys.exit(0)\n' > "$W/tools-rc0/kit_census.py"
printf 'raise RuntimeError("planted crash")\n' > "$W/tools-crash/kit_census.py"
arm child-rc0-no-result 3 "DISAGREE: rc 0 says PASS, RESULT line says 'none'" bash "$W/tools-rc0/stamp_gate.sh" "$W/kit-plain.md" --repo "$OX" --base "$OXB"
arm child-crash-no-result 3 "DISAGREE: rc 1 says FAIL, RESULT line says 'none'" bash "$W/tools-crash/stamp_gate.sh" "$W/kit-plain.md" --repo "$OX" --base "$OXB"
# --post FIRE: a 0-byte kit; a wrong last line; a slot left; a temp sibling. QUIET: the stamped B3050A kit
: > "$W/kit-empty.md"
arm post-zero-bytes 1 "FAIL: the kit is empty or absent" bash "$G" --post "$W/kit-empty.md"
printf '# k\nREAD-WHOLE-BY-TUESDAY: ____\n' > "$W/kit-lastline.md"
arm post-wrong-last-line 1 "FAIL: last line" bash "$G" --post "$W/kit-lastline.md"
printf '# k\n- (S1) STAMP: ____\nREAD-WHOLE-BY-TUESDAY: DONE\n' > "$W/kit-slot.md"
arm post-slot-left 1 "FAIL: lines with four underscores: 1" bash "$G" --post "$W/kit-slot.md"
printf '# k\nREAD-WHOLE-BY-TUESDAY: DONE\n' > "$W/kit-temp.md"; printf 'x\n' > "$W/kit-temp.md.tmp.123"
arm post-temp-sibling 1 "FAIL: temp siblings: 1" bash "$G" --post "$W/kit-temp.md"
arm post-quiet-stamped 0 "RESULT stamp_gate: PASS" bash "$G" --post "$KST"
# K7 clock: a typed placeholder clock in the kit body -> FAIL; the stamped B3050A kit -> PASS
printf '# k\nstart 08:2x, push by 09:00\n' > "$W/kit-clock.md"
arm clock-fire 1 "FAIL: TYPED CLOCK line 2 '08:2x'" python3 -I "$LEGS" clock "$W/kit-clock.md"
arm clock-quiet 0 "typed-clock lines: 0" python3 -I "$LEGS" clock "$KST"
# K2a who_decided: a real card id (Datasec/OXPd) on a ruling line; a NexusAI lane -> FAIL, the OXPd lane -> PASS
printf '# k\nRuled by Kam on card datasec-oxpd-phone-app-native-hold-1211 (a).\n' > "$W/kit-card.md"
arm who-decided-fire 1 "FAIL: PROJECT DIFFERS line 2 card datasec-oxpd-phone-app-native-hold-1211" python3 -I "$LEGS" who_decided "$W/kit-card.md" --client-project Datasec/NexusAI
arm who-decided-quiet 0 "MATCH line 2 card datasec-oxpd-phone-app-native-hold-1211" python3 -I "$LEGS" who_decided "$W/kit-card.md" --client-project Datasec/OXPd
# K9 lane_live: a HELD line naming the lane -> FAIL (the coordinator reads); hits without HELD/DROPPED -> PASS
arm lane-live-fire 1 "HELD/DROPPED note_held.md:3" python3 -I "$LEGS" lane_live "$KST" --key X466 --key B3050A --file "$FX/note_held.md"
arm lane-live-quiet 0 "hit lines 1, DROPPED/HELD among them 0" python3 -I "$LEGS" lane_live "$KST" --key X466 --key B3050A --file "$FX/note_quiet.md"
# K21 refs_zero through a stub gh (GET only, PATH shim): lane refs 0 with main 3 -> PASS row; main 0 -> NOT-RUN row
mkdir -p "$W/bin"; cp "$FX/gh_stub.sh" "$W/bin/gh"
arm refs-zero-quiet 3 "| K21 | M | gh api -X GET repos/x/y/git/matching-refs/heads/b3050a | 0 |" env PATH="$W/bin:$PATH" GH_CONFIG_DIR="$W/no-config" bash "$G" "$KST" --repo "$OX" --base "$OXB" --gh x/y
arm refs-zero-control-dead 3 "| K21 | M | gh api -X GET repos/x/y/git/matching-refs/heads/b3050a | 3 |" env PATH="$W/bin:$PATH" GH_CONFIG_DIR="$W/no-config" STUB_MAIN=0 bash "$G" "$KST" --repo "$OX" --base "$OXB" --gh x/y
arm refs-zero-fire 1 "FAIL: matching-refs heads/b3050a: 2" env PATH="$W/bin:$PATH" GH_CONFIG_DIR="$W/no-config" STUB_LANE=2 bash "$G" "$KST" --repo "$OX" --base "$OXB" --gh x/y
# K19: stamp_paths_check's own GET refused (the stub refuses every call but matching-refs) -> the leg is NOT-RUN, not FAIL
arm k19-get-failed-not-run 3 "NOT-RUN: stamp_paths_check's own GET failed" env PATH="$W/bin:$PATH" GH_CONFIG_DIR="$W/no-config" bash "$G" "$KST" --repo "$OX" --base "$OXB" --gh x/y
# K13 through the gate: kit B2702A pre-stamp at its BASE with R2 as --frozen-rules -> the K13 row FAILs, the gate FAILs
K27="$T/briefs/2026-12-06_B2702A_SEAT-X299_oxpd2-signin-on-app-open.md.pre-stamp"
arm k13-frozen-propagates 1 "---- K13 frozen_conflicts: rc 1 -> FAIL" bash "$G" "$K27" --repo "$OX" --base 5ba45756fabadd0c7a90c87860b88cab49102cb2 --frozen-rules "$FX/frozen_b2702a_r2.txt"
# K21 tools_sha: a tracked tool equal to HEAD -> PASS; an untracked one -> NOT-RUN; a changed tracked one -> FAIL
arm tools-sha-tracked 0 "EQUAL 2_Project_Files/tuesday/tools/kit_census.py" python3 -I "$LEGS" tools_sha "$KST" --tool "$T/tools/kit_census.py"
printf 'print(1)\n' > "$W/untracked_tool.py"
arm tools-sha-untracked 3 "UNTRACKED" python3 -I "$LEGS" tools_sha "$KST" --tool "$W/untracked_tool.py"
git init -q "$W/repo" && printf 'print(1)\n' > "$W/repo/t.py" && git -C "$W/repo" add t.py && \
  git -C "$W/repo" -c user.name=arms -c user.email=arms@invalid commit -q -m planted && printf 'print(2)\n' > "$W/repo/t.py"
arm tools-sha-differ 1 "FAIL: DIFFER t.py" python3 -I "$LEGS" tools_sha "$KST" --tool "$W/repo/t.py"
# K21 model_row: the stamped B3050A kit (opus -> claude-opus-5-5) -> PASS; a kit naming another opus id -> FAIL
arm model-row-quiet 0 "BRIEF_SEAT_LEVEL=opus -> claude-opus-5-5" python3 -I "$LEGS" model_row "$KST"
printf '# k\nBRIEF_SEAT_LEVEL=opus, model claude-opus-5-4\n' > "$W/kit-model.md"
arm model-row-fire 1 "FAIL: the kit names claude-opus-5-4" python3 -I "$LEGS" model_row "$W/kit-model.md"
arm bare 2 "usage" bash "$G"
arm bare-legs 2 "usage" python3 -I "$LEGS"
echo "ARMS stamp_gate: $OK of $N"
[ "$OK" = "$N" ]
