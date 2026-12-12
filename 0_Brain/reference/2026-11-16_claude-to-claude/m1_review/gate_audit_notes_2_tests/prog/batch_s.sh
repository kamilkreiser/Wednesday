#!/bin/bash
# after (R): light probes of N and H on items2; supplement timing at N and T; whole crate under Y-A and Y1
P=/private/tmp/qn2/prog; L=/private/tmp/qn2
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
until grep -q '^R done' $L/batch_t2.out; do sleep 5; done
for m in rn rh; do
  echo "- (W) light probe items2 in $m: start $(date +%T), load $(sysctl -n vm.loadavg)" >> "$S"
  RUSTUP_TOOLCHAIN=1.100.0 bash $P/light2.sh $m > $L/items2_$m.log 2>&1
  echo "- (W) light probe items2 in $m: end $(date +%T), log items2_$m.log" >> "$S"
done
bash $P/run1.sh "(T) supplement probe N" $L/t_pt4.log bash $P/t1.sh pt tpt probe times4.hex
bash $P/run1.sh "(T) supplement probe T" $L/t_ptt4.log bash $P/t1.sh ptt tptt probe times4.hex
echo "probes done $(date +%T)"
bash $P/run1.sh "(M) ya whole crate" $L/whole_ya.log bash $P/mut.sh ya whole
bash $P/run1.sh "(M) y1 whole crate" $L/whole_y1.log bash $P/mut.sh y1 whole
echo "S done $(date +%T)"
