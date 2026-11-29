#!/bin/bash
# the planted loosenings (A) and the closed mutant list (F), one copy after another in the ONE reused target B/tp
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae5/a9ce68"; B=/private/tmp/qae5-a9ce68
H=0609a3f6612134f3a50d1e14cefb09b60c0e0c2e; A=c1073086be75c539708e654b955df9221db84252; BS=4aa910411365fbc5c808ea36a5806ba8ed3ad6b2
T=ae5_email,ae4_email,ae3_email,ae2_email,ae_email,redaction,gate_attacks,gate_r2
ALL="c3 c2 c1 cb ce ce5 cf cq cg cw ci1 ci2"
run() { echo "== $(date +%T) heavy=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) $(df -h /private/tmp | awk 'NR==2{print $4}') $*"; bash "$W/h/plsuite.sh" "$@"; }
# PL controls (probe every corpus; the tests where the copy is also a mutant)
run PL-1 $H cfg:email_colon_path_led_kept - "$ALL"
run PL-2 $H cfg:email_colon_git_token_kept - "$ALL"
run PL-5 $H cfg:email_git_any_case - "$ALL"
run PL-8 $H cfg:redact_no_url - "$ALL"
run PL-7 $H PL-7 $T "$ALL"
run PL-9 $H PL-9 - "$ALL"
run M-1 $H M-1 $T "$ALL"
run M-2 $H M-2 $T "$ALL"
run M-7 $H M-7 $T "$ALL"
# the other mutants at the head (tests + corpus (i))
for m in M-3 M-8 M-12 M-13 M-14 M-4 M-5 M-6 M-9 M-10 M-11; do run $m $H $m $T "ci1 ci2 cr"; done
# C-9 at c107308 and the opposite case at 4aa9104
for m in M-7 M-8 M-12 M-13 M-14; do run $m $A $m $T -; run $m $BS $m ae4_email -; done
# M-15 (equivalent): head copy probed on corpus (i) and the forms (29 loop inputs); then both built with email_userinfo_no_rfc_end
run M-15 $H M-15 $T "ci1 ci2 cr"
run M-15rfc $H M-15 - "cr"
run Hrfc 0609a3f6612134f3a50d1e14cefb09b60c0e0c2e cfg:email_userinfo_no_rfc_end - "cr"
echo "RUNF DONE $(date +%T)"
