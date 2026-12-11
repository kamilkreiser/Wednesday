#!/bin/bash
# selector_check_arms.sh: fire and quiet arms for tools/selector_check.py (B3066, 2026-12-11). A bare call runs every arm
# and prints `ARMS selector_check: <ok> of <n>`; rc 0 only when every arm behaved. Needs tuesday/.trials/nexusai (holds
# 7bc1c5d2, kit B1687's BASE) and tuesday/.trials/oxpd2 (holds 894acec6). Writes only tuesday/.trials/arms-selector_check/.
T="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOL="$T/tools/selector_check.py"; W="$T/.trials/arms-selector_check"
NX="$T/.trials/nexusai"; OX="$T/.trials/oxpd2"
NXB=7bc1c5d201c6f39b78fc2af9e0ca10c1436565c1; OXB=894acec6c1e4a3126285234538f7c71b233f41e9
KIT="$T/briefs/2026-11-18_B1687_SEAT-N149_nexusai-lane-nx-l-log-sink-tests.md"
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
# FIRE (the real red-proof): kit B1687 at its BASE 7bc1c5d2; the grep-syntax `-t 'MASK-\|C-BODY-HOURS'` matches 0 names
arm fire-B1687-grep-or 1 "| 320 | jest | MASK-\\\\|C-BODY-HOURS | all 453 test files | 0 | 0 | ZERO |" python3 -I "$TOOL" "$KIT" --repo "$NX" --base "$NXB"
/usr/bin/grep -E '^\| [0-9,]+ \| jest' "$W/fire-B1687-grep-or.out" | sed 's/^/    row: /' | cut -c1-150
# QUIET: the same kit with the JavaScript-regex form `MASK-|C-BODY-HOURS` -> every jest selector matches >= 1, PASS
sed 's/MASK-\\|C-BODY-HOURS/MASK-|C-BODY-HOURS/g' "$KIT" > "$W/kit-b1687-jsform.md"
arm quiet-B1687-js-or 0 "RESULT selector_check: PASS" python3 -I "$TOOL" "$W/kit-b1687-jsform.md" --repo "$NX" --base "$NXB"
/usr/bin/grep -F '| MASK-\|C-BODY-HOURS |' "$W/quiet-B1687-js-or.out" | sed 's/^/    row: /' | cut -c1-150
# FIRE: case differs from the real title (mask-iso vs MASK-ISO): the verdict is case-sensitive, the INFO count shows it
printf '# planted\nrd798 with `-t '"'"'mask-iso'"'"'`\n' > "$W/kit-case.md"
arm fire-case 1 "case-insensitive" python3 -I "$TOOL" "$W/kit-case.md" --repo "$NX" --base "$NXB"
# UNPARSED: an inline flag JavaScript rejects -> NOT-RUN (the checker judges it), never PASS
printf '# planted\n`-t '"'"'(?i)mask-iso'"'"'`\n' > "$W/kit-unparsed.md"
arm unparsed-inline-flag 3 "UNPARSED" python3 -I "$TOOL" "$W/kit-unparsed.md" --repo "$NX" --base "$NXB"
# C# QUIET: VSTest FullyQualifiedName~ and an MTP --filter-class on PrintTests at 894acec6 -> 12 names each, PASS
printf '# planted\n`dotnet test --filter "FullyQualifiedName~Datasec.Suite.Lab.Tests.Print.PrintTests.R07_"`\n`dotnet run -- --filter-class Datasec.Suite.Lab.Tests.Print.PrintTests`\n' > "$W/kit-cs-quiet.md"
arm quiet-cs 0 "RESULT selector_check: PASS" python3 -I "$TOOL" "$W/kit-cs-quiet.md" --repo "$OX" --base "$OXB"
/usr/bin/grep -E '^\| [0-9]+ \| (vstest|mtp)' "$W/quiet-cs.out" | sed 's/^/    row: /' | cut -c1-150
# C# FIRE: a method prefix that no test has, and a class name off by one letter -> ZERO, FAIL
printf '# planted\n`--filter "FullyQualifiedName~PrintTests.R99_"`\n`--filter-class Datasec.Suite.Lab.Tests.Print.PrintTest`\n' > "$W/kit-cs-fire.md"
arm fire-cs 1 "ZERO 2" python3 -I "$TOOL" "$W/kit-cs-fire.md" --repo "$OX" --base "$OXB"
# C# UNPARSED: a property this tool does not read (Category) -> NOT-RUN
printf '# planted\n`--filter "Category=Slow"`\n' > "$W/kit-cs-prop.md"
arm unparsed-cs-prop 3 "UNPARSED" python3 -I "$TOOL" "$W/kit-cs-prop.md" --repo "$OX" --base "$OXB"
# NEW class QUIET (real kit B3057D, X471): its `DT` alias names a test file absent at 894acec6 with `namespace` stated;
# the --filter-class names that new class -> NEW 1, PASS. FIRE: the same kit with the selector's namespace off by one letter
K57D="$T/briefs/2026-12-11_B3057D_SEAT-X471_oxpd-up-direct-release.md"
arm quiet-new-cs-class 0 "| 0 | 1 | MATCH |" python3 -I "$TOOL" "$K57D" --repo "$OX" --base "$OXB"
sed 's/--filter-class Datasec.Suite.Server.Tests.PanelCells.DirectPrintCellTests/--filter-class Datasec.Suite.Server.Tests.PanelCell.DirectPrintCellTests/' "$K57D" > "$W/kit-b3057d-typo.md"
arm fire-new-cs-class-typo 1 "| 0 | 0 | ZERO |" python3 -I "$TOOL" "$W/kit-b3057d-typo.md" --repo "$OX" --base "$OXB"
# NOT-RUN: a kit with no selector; an unreadable BASE
printf '# a kit with no selector\n' > "$W/kit-none.md"
arm no-selector 3 "no checkable selector" python3 -I "$TOOL" "$W/kit-none.md" --repo "$NX" --base "$NXB"
# QUIET: a kit with no selector word at all -> PASS with the word control FIRED (a zero with a control)
printf '# a records kit\nIt writes BACKLOG.md only.\n' > "$W/kit-nowords.md"
arm quiet-no-words 0 "FIRED" python3 -I "$TOOL" "$W/kit-nowords.md" --repo "$NX" --base "$NXB"
# QUIET (real kit B3050A pre-stamp, line 213): the flag in its own backticks, a brace list of five classes -> 5 MATCH
KA="$(ls "$T"/briefs/*B3050A*launcher-tile-on.md.pre-s551-stamp)"
arm quiet-B3050A-brace-classes 0 "selectors: 5 checked, ZERO 0" python3 -I "$TOOL" "$KA" --repo "$OX" --base "$OXB"
arm bad-base 3 "RESULT selector_check: NOT-RUN" python3 -I "$TOOL" "$KIT" --repo "$NX" --base 0000000000000000000000000000000000000000
arm bare 2 "usage" python3 -I "$TOOL"
echo "ARMS selector_check: $OK of $N"
[ "$OK" = "$N" ]
