#!/bin/bash
# receipt_verify_arms.sh: fire and quiet arms for tools/receipt_verify.py (B3066, 2026-12-11). A bare call runs every arm
# and prints `ARMS receipt_verify: <ok> of <n>`; rc 0 only when every arm behaved. It builds one well-formed receipt for a
# copy of the stamped B3050A kit (QUIET), then single-change copies of it (FIRE). Writes only tuesday/.trials/arms-receipt_verify/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/receipt_verify.py"; W="$T/.trials/arms-receipt_verify"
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
    printf '%s\n' "$out" | /usr/bin/grep -E '^(FAIL|NOT-RUN|RESULT)' | head -n 6 | sed 's/^/    /'
  fi
}
KIT="$W/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md"
cp "$T/briefs/2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md" "$KIT"
KS="$(shasum -a 256 "$KIT" | cut -d' ' -f1)"; KL="$(wc -l < "$KIT" | tr -d ' ')"
s16() { shasum -a 256 "$1" | cut -c1-16; }
D="$(date)"; D2="$(date)"
TD="$T/tools"
{
  echo "# CHECK RECEIPT B3050A for $(basename "$KIT")"
  echo "CHECKER: arms-kc | MODEL: claude-opus-5-5 | KIND: KC"
  echo "KIT-SHA256-START: $KS  (shasum -a 256, printed)"
  echo "KIT-SHA256-END:   $KS  (must equal START)"
  echo "KIT-LINES-READ: $KL of $KL  (Read tool pages: 1-200, 201-$KL)"
  echo "BASE: 894acec6c1e4a3126285234538f7c71b233f41e9 (gh api -X GET repos/o/r/commits/main, printed at $D)"
  echo "DRAFTING-BASE: b5569e92 ahead 1 behind 0; files 5"
  for t in kit_census.py base_blobs_check.py partition_check.py state_words.py kitparse.py; do
    echo "TOOLS: $TD/$t sha256 $(s16 "$TD/$t")"
  done
  echo "STARTED: $D  ENDED: $D2"
  echo
  echo "| Item | Class | Instrument (exact command, absolute paths) | rc | Printed (verbatim, the deciding lines) | Control (what fired) | Verdict |"
  echo "|---|---|---|---|---|---|---|"
  echo "| K6a | M | python3 -I $TD/kit_census.py <kit> --repo <clone> --ref 894acec6 | 0 | census: 19 hit lines, 19 named, 0 unnamed | planted unnamed pin -> FAIL fired | PASS |"
  echo "| K18 | M | python3 -I $TD/base_blobs_check.py <kit> --repo <clone> --ref 894acec6 | 0 | blobs: 15 EQUAL of 15 | one-hex arm FAIL fired | PASS |"
  echo "| K15a | M | python3 -I $TD/partition_check.py <kit> --lanes-root <p>/.tools | 0 | LIVE 0 | OVERLAP control FIRED | PASS |"
  echo "| K16a | M | python3 -I $TD/state_words.py <kit> --repo <clone> --drafting-base b5569e92 --base 894acec6 | 0 | hits: 0 | CONTROL planted 'this lane is in build': matched (FIRED) | PASS |"
  for k in K1 K2a K2b K3 K4 K5 K6b K7 K9 K11 K12 K13 K14 K15b K16b K19 K20 K21; do
    echo "| $k | D | (reading) the kit's lines for $k against source, quoted in the notes | - | read: holds | - | PASS |"
  done
  echo "PROPOSALS FOR THE COORDINATOR (never applied by the checker):"
  echo "SLOTS-DRAFT: $W/slots.draft.json"
  echo "CHECK B3050A: PASS"
} > "$W/quiet.md"
arm quiet 0 "RESULT receipt_verify: PASS" python3 -I "$TOOL" "$W/quiet.md" "$KIT"
/usr/bin/grep -E '^AUDIT-PICK' "$W/quiet.out" | sed 's/^/    /'
# FIRE: one row's tool sha changed (kit_census.py prefix, last hex digit flipped)
KC="$(s16 "$TD/kit_census.py")"; KC2="${KC%?}$( [ "${KC: -1}" = 0 ] && echo 1 || echo 0 )"
sed "s/kit_census.py sha256 $KC/kit_census.py sha256 $KC2/" "$W/quiet.md" > "$W/f-toolsha.md"
arm fire-tool-sha-changed 1 "the file now $KC" python3 -I "$TOOL" "$W/f-toolsha.md" "$KIT"
# FIRE: a zero with no control (K16a's control cell emptied to '-')
sed "s/| hits: 0 | CONTROL planted 'this lane is in build': matched (FIRED) |/| hits: 0 | - |/" "$W/quiet.md" > "$W/f-zero.md"
arm fire-zero-no-control 1 "K16a: a zero" python3 -I "$TOOL" "$W/f-zero.md" "$KIT"
# FIRE: KIT-SHA256-END differs from the kit (a receipt that says the kit changed while it read)
sed "s/^KIT-SHA256-END:   $KS/KIT-SHA256-END:   $(printf '%064d' 0)/" "$W/quiet.md" > "$W/f-endsha.md"
arm fire-end-sha-mismatch 1 "FAIL: KIT-SHA256-END" python3 -I "$TOOL" "$W/f-endsha.md" "$KIT"
# FIRE: the kit changed AFTER the receipt (START = END, but not the kit now; lines differ too)
cp "$KIT" "$W/kit-after.md.src"; KIT2="$W/k2/$(basename "$KIT")"; mkdir -p "$W/k2"; { cat "$KIT"; echo "a line added after the check"; } > "$KIT2"
arm fire-kit-changed-after 1 "differs from the kit now" python3 -I "$TOOL" "$W/quiet.md" "$KIT2"
# FIRE: CHECK PASS while a NOT-RUN line stands in for an item
/usr/bin/grep -v '^| K13 ' "$W/quiet.md" | awk '/^PROPOSALS FOR/{print "NOT-RUN: K13: frozen_conflicts.py not built"} {print}' > "$W/f-passnr.md"
arm fire-pass-with-not-run 1 "CHECK PASS with 0 FAIL row(s), 0 NOT-RUN row(s), 1 NOT-RUN line(s)" python3 -I "$TOOL" "$W/f-passnr.md" "$KIT"
# FIRE: an item with neither a row nor a NOT-RUN line
/usr/bin/grep -v '^| K14 ' "$W/quiet.md" > "$W/f-missing.md"
arm fire-missing-item 1 "items with no row and no NOT-RUN line (KC): K14" python3 -I "$TOOL" "$W/f-missing.md" "$KIT"
# FIRE: an illegal last line; a typed clock; a Tuesday attestation; a FAIL row not named on the CHECK FAIL line
sed 's/^CHECK B3050A: PASS$/CHECK B3050A: LOOKS GOOD/' "$W/quiet.md" > "$W/f-last.md"
arm fire-last-line 1 "last line is not a legal CHECK line" python3 -I "$TOOL" "$W/f-last.md" "$KIT"
sed 's/^DRAFTING-BASE: b5569e92/DRAFTING-BASE: b5569e92 read at 17:2x/' "$W/quiet.md" > "$W/f-clock.md"
arm fire-typed-clock 1 "typed clock line 7" python3 -I "$TOOL" "$W/f-clock.md" "$KIT"
sed 's/^SLOTS-DRAFT: /SLOTS-DRAFT: checked by Tuesday, /' "$W/quiet.md" > "$W/f-tuesday.md"
arm fire-tuesday-attestation 1 "attests as Tuesday" python3 -I "$TOOL" "$W/f-tuesday.md" "$KIT"
sed 's/| hits: 0 | CONTROL planted .this lane is in build.: matched (FIRED) | PASS |/| hits: 2 | CONTROL FIRED | FAIL |/; s/^CHECK B3050A: PASS$/CHECK B3050A: FAIL K6a/' "$W/quiet.md" > "$W/f-failname.md"
arm fire-fail-not-named 1 "FAIL row K16a is not named on the CHECK FAIL line" python3 -I "$TOOL" "$W/f-failname.md" "$KIT"
# FIRE: a tool pinned at its file's sha but the file differs from the blob tracked at HEAD (someone's copy)
git init -q "$W/repo" && printf 'print(1)\n' > "$W/repo/t.py" && git -C "$W/repo" add t.py && \
  git -C "$W/repo" -c user.name=arms -c user.email=arms@invalid commit -q -m planted && printf 'print(2)\n' > "$W/repo/t.py"
sed "s#^TOOLS: $TD/kitparse.py .*#TOOLS: $W/repo/t.py sha256 $(s16 "$W/repo/t.py")#" "$W/quiet.md" > "$W/f-copy.md"
arm fire-tool-not-tracked-copy 1 "(someone's copy)" python3 -I "$TOOL" "$W/f-copy.md" "$KIT"
# NOT-RUN: a tool that is not tracked at HEAD (pinned at its true sha) -> NOT-RUN, never PASS
printf 'print(1)\n' > "$W/untracked.py"
sed "s#^TOOLS: $TD/kitparse.py .*#TOOLS: $W/untracked.py sha256 $(s16 "$W/untracked.py")#" "$W/quiet.md" > "$W/n-untracked.md"
arm untracked-tool-not-run 3 "RESULT receipt_verify: NOT-RUN" python3 -I "$TOOL" "$W/n-untracked.md" "$KIT"
# FIRE: an M row runs a tool no TOOLS line pins
/usr/bin/grep -v '^TOOLS: .*state_words.py' "$W/quiet.md" > "$W/f-unpinned.md"
arm fire-unpinned-tool 1 "an M row runs tools/state_words.py but no TOOLS line pins it" python3 -I "$TOOL" "$W/f-unpinned.md" "$KIT"
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS receipt_verify: $OK of $N"
[ "$OK" = "$N" ]
