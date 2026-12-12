. /private/tmp/qrn2-7c16ef9/v.sh
while kill -0 16692 2>/dev/null; do sleep 5; done
/usr/bin/grep -q 'SEQ2 DONE' "$ST" || { echo "SEQ3: seq2 did not finish; stopped" >> "$ST"; exit 1; }
bash $Q/run.sh "tree B tests" $Q/tb.sh $Q/treeB.log || exit
for RN in removed_keys_not_carried intake_removed_by_id_only deputy_intake_removed_by_id_only propose_removed_by_id_only; do export RN; bash $Q/run.sh "cross-effect $RN" $Q/tv.sh $Q/V_$RN.log || exit; done
echo "SEQ3 DONE $(date +%H:%M:%S)" >> "$ST"
