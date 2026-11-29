#!/bin/bash
# each control as the head against the base, on all 7 corpora; own empty target dir per control
Q=/private/tmp/claude-501/qae4; C=$Q/corp
run() { # name copy red orc
  N=$1; D=$2; RED=$3; ORC=${4:-new}; T=tp_$N
  for c in c1 c2 c3 cb ce cf cq; do
    if [ -n "$RED" ]; then COAGENT_AUDIT_RED=$RED bash $Q/h/probe.sh $D $T $c $N; else bash $Q/h/probe.sh $D $T $c $N; fi > $Q/logs/pl_probe_${N}_$c.log 2>&1
    grep -q 'Compiling coagent-audit' $Q/logs/pl_probe_${N}_$c.log && echo "[$N] $c log shows Compiling coagent-audit"
    grep -q 'RED CONTROL BUILD' $Q/logs/pl_probe_${N}_$c.log && echo "[$N] $c log shows RED CONTROL BUILD"
    python3 -I -B $Q/h/qa4_diff.py $C/$c $C/$c.base.out $C/$c.$N.out "$N/$c" --orc $ORC 2>&1 | grep -E '\(b0\)|\(e\) \{|UNATTRIB|\(vi\)|first OTHER|first em:' | cut -c1-420
  done
}
for p in m16 m17 m23 m24 m25 c_bslash c_ctl c_del c_caret p7 drop_comma; do run $p pl/$p ""; done
run cfg_no_rfc ph email_userinfo_no_rfc_end
run cfg_no_dot ph email_userinfo_no_dot_end
run cfg_no_url ph redact_no_url
run item_a_alone pl/item_a_alone "" old
echo DONE $(date +%T)
