. /private/tmp/r3qa/prog/env.zsh; . $Q/prog/slot.zsh
until /usr/bin/grep -q '^exit=' $Q/logs/blind_build_n.log 2>/dev/null; do sleep 5; done
sleep 2
st "env COAGENT_RED* count: $(env | /usr/bin/grep -c '^COAGENT_RED')"
[ -f $Q/logs/S_fmt.log ] || cg S_fmt $Q/n $Q/tn fmt "--all --check"
slot S_clippy || exit; cg S_clippy $Q/n $Q/tn clippy "-p coagent-roster -p coagent-proto --all-targets --locked --offline -- -D warnings"
slot S_suite || exit; cg S_suite $Q/n $Q/tn test "-p coagent-roster -p coagent-proto -p coagent-crypto --locked --offline --no-fail-fast -- --nocapture"
cg S_list $Q/n $Q/tn test "-p coagent-roster -p coagent-proto --locked --offline -- --list > $Q/list_n3.txt"
for m in qm1 qm3 y2 x9 yl a1 a2 a3 o1 o2 o3; do
  slot M_$m || exit; st "IN PROGRESS: (M) $m"
  cg M_$m $Q/$m $Q/t$m test "-p coagent-roster --locked --offline --no-fail-fast -- --nocapture"
done
st "QUEUE1 DONE"
