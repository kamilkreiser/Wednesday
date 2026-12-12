. /private/tmp/qrn2-7c16ef9/v.sh
while kill -0 82541 2>/dev/null; do sleep 3; done
/usr/bin/grep -q 'SEQ1 DONE' "$ST" || { echo "SEQ2: seq1 did not finish; stopped" >> "$ST"; exit 1; }
for PN in p1 p2 p3 p4; do export PN; bash $Q/run.sh "probe $PN" $Q/probe.sh $Q/P_$PN.log || exit; done
bash $Q/run.sh "T2 bins+audit" $Q/t2a.sh $Q/deps_audit_n.log || exit
bash $Q/run.sh "T2 daemon" $Q/t2d.sh $Q/deps_daemon_n.log || exit
echo "SEQ2 DONE $(date +%H:%M:%S)" >> "$ST"
