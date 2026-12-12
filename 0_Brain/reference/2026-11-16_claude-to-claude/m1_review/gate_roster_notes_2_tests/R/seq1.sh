. /private/tmp/qrn2-7c16ef9/v.sh
while kill -0 73036 2>/dev/null; do sleep 2; done
for MU in x9 y2 yl yp y4 y5 reach; do export MU; bash $Q/run.sh "mutant $MU" $Q/mut.sh $Q/M_$MU.log || exit; done
i=0; sed -n 161,164p $Q/n/scripts/red-controls-roster.sh | while IFS= read -r l; do :; done
rows="removed_keys_not_carried|rn_a removed_keys_not_carried|rn_f intake_removed_by_id_only|rn_a intake_removed_by_id_only|rn_b"
n=161; for r in $rows; do RN=${r%|*}; p=${r#*|}; RT=$(/usr/bin/grep -oE "^fn ${p}_\w+" $Q/n/crates/coagent-roster/tests/rn_removed_keys.rs | head -1 | sed 's/fn //'); TD=tr-$RN; [ -e $Q/$TD ] && TD=$TD-2; export RN RT TD; bash $Q/run.sh "row $n $RN $RT" $Q/hand.sh $Q/R_$n.log || exit; n=$((n+1)); done
bash $Q/run.sh "red script whole" $Q/red.sh $Q/red.log
echo "SEQ1 DONE $(date +%H:%M:%S)" >> "$ST"
