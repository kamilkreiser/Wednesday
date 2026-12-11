#!/bin/bash
# frozen_conflicts_arms.sh: fire and quiet arms for tools/frozen_conflicts.py (B3066, 2026-12-11). A bare call runs every
# arm and prints `ARMS frozen_conflicts: <ok> of <n>`; rc 0 only when every arm behaved. Needs tuesday/.trials/oxpd2 (holds
# 5ba45756, kit B2702A's BASE). Writes only tuesday/.trials/arms-frozen_conflicts/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/frozen_conflicts.py"; W="$T/.trials/arms-frozen_conflicts"; FX="$T/tests/fixtures/b3066"
OX="$T/.trials/oxpd2"; B=5ba45756fabadd0c7a90c87860b88cab49102cb2
KIT="$T/briefs/2026-12-06_B2702A_SEAT-X299_oxpd2-signin-on-app-open.md.pre-stamp"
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
# FIRE (the real red-proof): B2702A's R2 (no added line starts with public/protected) x D1 (ToString() of the flow and
# entry, copying THE FORM SignInFlow.cs whose line 238 is `public override string ToString()`): seat X299's 09:47 STOP
arm fire-B2702A-R2xD1 1 "| R2 | D1 | FORM src/Datasec.Suite.Server/Oxpd1/SignInFlow.cs:238 (member ToString named by D1)" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$FX/frozen_b2702a_r2.txt"
/usr/bin/grep -E '^\| R2 \| D1 \| kit line' "$W/fire-B2702A-R2xD1.out" | sed 's/^/    /'
# QUIET: the same rule with the exemption line (the coordinator's accepted EXEMPT R2 D1) -> every conflict EXEMPTED, PASS
arm quiet-B2702A-exempt 0 "conflicts: 5 (live 0, exempted 5); stale exempts 0" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$FX/frozen_b2702a_r2_exempt.txt"
# FIRE: the same rule written INTO a kit copy as a ```FROZEN-RULES block (the proposed kit form; no --rules)
{ cat "$KIT"; echo; echo '```FROZEN-RULES'; cat "$FX/frozen_b2702a_r2.txt"; echo '```'; } > "$W/kit-block.md"
arm fire-block-form 1 "RULES FROM: kit block \`\`\`FROZEN-RULES (1 block(s))" python3 -I "$TOOL" "$W/kit-block.md" --repo "$OX" --base "$B"
# FIRE: an exemption that names no conflict is STALE
{ cat "$FX/frozen_b2702a_r2_exempt.txt"; echo 'EXEMPT R2 D4: planted, names nothing'; } > "$W/rules-stale.txt"
arm fire-stale-exempt 1 "STALE EXEMPT R2 D4" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$W/rules-stale.txt"
# QUIET zero with its control: a ban no D-line and no FORM line holds -> 0 conflicts, the ban's CONTROL FIRED
printf 'BAN R9 F Thread.Sleep(\nCONTROL R9 Thread.Sleep(5);\n' > "$W/rules-unrelated.txt"
arm quiet-zero-with-control 0 "CONTROL 'Thread.Sleep(5);' -> FIRED" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$W/rules-unrelated.txt"
# NOT-RUN: a ban whose control does not fire; a ban with no control; no rules at all; no D-line; an unreadable BASE
printf 'BAN R2 E ^\\s*public\\b\nCONTROL R2 internal int X;\n' > "$W/rules-deadctl.txt"
arm dead-control 3 "DID NOT FIRE" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$W/rules-deadctl.txt"
printf 'BAN R2 E ^\\s*public\\b\n' > "$W/rules-noctl.txt"
arm no-control 3 "CONTROL None -> DID NOT FIRE" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B" --rules "$W/rules-noctl.txt"
arm no-rules 3 "no BAN rule" python3 -I "$TOOL" "$KIT" --repo "$OX" --base "$B"
printf '# planted kit with no D-line\nIt writes `public int X`.\n' > "$W/kit-nod.md"
arm no-d-lines 3 "the kit has no \`- **D<n>\` line" python3 -I "$TOOL" "$W/kit-nod.md" --repo "$OX" --base "$B" --rules "$FX/frozen_b2702a_r2.txt"
arm bad-base 3 "RESULT frozen_conflicts: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$OX" --base 0000000000000000000000000000000000000000 --rules "$FX/frozen_b2702a_r2.txt"
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS frozen_conflicts: $OK of $N"
[ "$OK" = "$N" ]
