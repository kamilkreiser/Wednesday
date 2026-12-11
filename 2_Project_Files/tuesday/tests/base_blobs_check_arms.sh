#!/bin/bash
# base_blobs_check_arms.sh: fire and quiet arms for tools/base_blobs_check.py (B3062, 2026-12-11). A bare call runs
# every arm and prints `ARMS base_blobs_check: <ok> of <n>`; rc 0 only when every arm behaved.
# Needs tuesday/.trials/oxpd2 (scratch clone holding 894acec6 and b5569e92). Writes only tuesday/.trials/arms-base_blobs/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/base_blobs_check.py"; TR="$T/.trials"; W="$TR/arms-base_blobs"
REPO="$TR/oxpd2"; REF=894acec6c1e4a3126285234538f7c71b233f41e9; DRAFT=b5569e9207b003ee2bddff3e8378fe98344934c3
KIT="$T/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md.pre-s551-stamp"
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
[ -f "$KIT" ] || { echo "ARMS base_blobs_check: NOT-RUN (kit absent)"; exit 3; }
# QUIET: B3050A at 894acec6 -> 15 EQUAL; with the drafting base b5569e92 the owned intersection is empty (X461's 5 files only)
arm quiet-15-equal 0 "blobs: 15 EQUAL of 15" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF"
arm quiet-drafting-base 0 "owned files changed since drafting: 0" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --drafting-base "$DRAFT"
# FIRE: one prefix altered by one hex (LP 717b0db128 -> 717b0db129) -> FAIL naming LP
sed 's/`LP` 717b0db128/`LP` 717b0db129/' "$KIT" > "$W/kit-onehex.md"
[ "$(/usr/bin/grep -c -F '`LP` 717b0db129' "$W/kit-onehex.md")" = 1 ] || echo "ARM setup: the one-hex plant did not land"
arm fire-one-hex 1 "FAIL: DIFFER LP" python3 -I "$TOOL" "$W/kit-onehex.md" --repo "$REPO" --ref "$REF"
# FIRE: an owned file changed since drafting (planted owned list holding X461's landed UniversalPrintRoutes.cs)
printf 'src/Datasec.Suite.Panel/LauncherPage.cs\nsrc/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs\n' > "$W/owned-planted.txt"
arm fire-owned-changed 1 "FAIL: OWNED-CHANGED src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref "$REF" --drafting-base "$DRAFT" --owned "$W/owned-planted.txt"
# FIRE: the pinned file absent at the ref (planted: the LP alias pointed at a path BASE does not hold)
sed 's#`LP` = `src/Datasec.Suite.Panel/LauncherPage.cs`#`LP` = `src/Datasec.Suite.Panel/NoSuchPage.cs`#' "$KIT" > "$W/kit-missing.md"
arm fire-missing 1 "FAIL: MISSING LP" python3 -I "$TOOL" "$W/kit-missing.md" --repo "$REPO" --ref "$REF"
# ZERO PAIRS: a kit with no blob table -> NOT-RUN, never PASS
printf '# a kit\n## REFUSE AT ONCE\nnothing pinned here\n' > "$W/kit-noblobs.md"
arm zero-pairs 3 "RESULT base_blobs_check: NOT-RUN" python3 -I "$TOOL" "$W/kit-noblobs.md" --repo "$REPO" --ref "$REF"
# UNREADABLE REF -> NOT-RUN
arm bad-ref 3 "RESULT base_blobs_check: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$REPO" --ref 0000000000000000000000000000000000000000
# --gh without GH_CONFIG_DIR -> NOT-RUN, nothing sent
arm gh-no-config 3 "RESULT base_blobs_check: NOT-RUN" env -u GH_CONFIG_DIR python3 -I "$TOOL" "$KIT" --gh datasecau/OXPd_2 --ref "$REF"
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS base_blobs_check: $OK of $N"
[ "$OK" = "$N" ]
