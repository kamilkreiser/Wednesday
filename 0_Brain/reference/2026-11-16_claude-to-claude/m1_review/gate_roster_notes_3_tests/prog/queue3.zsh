. /private/tmp/r3qa/prog/env.zsh; . $Q/prog/slot.zsh
until /usr/bin/grep -q 'QUEUE2 DONE' "$S"; do sleep 5; done
lsr() { { date '+%F %T %Z'; git -C "$r" ls-remote origin refs/heads/main refs/heads/audit-notes; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_refs.log 2>&1; }
lsr; /usr/bin/grep -q '^exit=0' $Q/logs/G_refs.log || { mv $Q/logs/G_refs.log $Q/logs/G_refs_first.log; lsr; }
st "(G) refs: $(tr '\n' ' ' < $Q/logs/G_refs.log)"
MG=$(/usr/bin/sed -n 's#[[:space:]]refs/heads/main$##p' $Q/logs/G_refs.log); ANG=$(/usr/bin/sed -n 's#[[:space:]]refs/heads/audit-notes$##p' $Q/logs/G_refs.log)
{ date '+%F %T %Z'; /usr/bin/python3 -B $Q/prog/G.py A $MG; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_A.log 2>&1
st "(G) tree A: $(/usr/bin/grep -e '^exit' -e conflicted -e 'result lines' $Q/logs/G_A.log | tr '\n' ' ')"
if /usr/bin/grep -q '^exit=0' $Q/logs/G_A.log; then
  slot GA_build || exit; cg GA_build $Q/ga $Q/tga test "-p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-run"
  slot GA_suite || exit; cg GA_suite $Q/ga $Q/tga test "-p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-fail-fast"
fi
slot M_yp || exit; cg M_yp $Q/yp $Q/typ test "-p coagent-roster --locked --offline --no-fail-fast -- --nocapture"
if [ -d $Q/ga ]; then
  slot GA_bins || exit; cg GA_bins $Q/ga $Q/tga build "--workspace --bins --locked --offline"
  slot GA_daemon || exit; cg GA_daemon $Q/ga $Q/tga test "-p coagent-daemon --locked --offline --no-fail-fast"
fi
{ date '+%F %T %Z'; /usr/bin/python3 -B $Q/prog/G.py B $ANG; echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/G_B.log 2>&1
st "(G) tree B: $(/usr/bin/grep -e '^exit' -e conflicted -e 'result lines' $Q/logs/G_B.log | tr '\n' ' ')"
if /usr/bin/grep -q '^exit=0' $Q/logs/G_B.log; then slot GB_tests || exit; cg GB_tests $Q/gj $Q/tgb test "-p coagent-roster -p coagent-audit --locked --offline --no-fail-fast"; fi
st "QUEUE3 DONE"
