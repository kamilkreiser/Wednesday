#!/bin/bash
# second seat: cell (T) from step 1's "T run 2" on (order N T | T N N T), step 2, step 3; then cell (R)
P=/private/tmp/qn2/prog; L=/private/tmp/qn2
r(){ bash $P/run1.sh "(T) $1" $L/$2 bash $P/t1.sh $3 $4 $5 $6 || exit 9; }
r "T run 2" t_t_2.log t ttrl run
r "N run 2" t_n_2.log n tnrl run; r "N run 3" t_n_3.log n tnrl run; r "T run 3" t_t_3.log t ttrl run
r "probe N no-run" t_pt_norun.log pt tpt pnorun; r "probe T no-run" t_ptt_norun.log ptt tptt pnorun
r "probe N" t_pt.log pt tpt probe times.hex; r "probe T" t_ptt.log ptt tptt probe times.hex
r "Y-Q no-run" t_yq_norun.log yq tyqrl norun
for i in 1 2 3; do r "Y-Q run $i" t_yq_$i.log yq tyqrl run; done
r "Y-Q probe no-run" t_yqp_norun.log yq tyqrl pnorun; r "Y-Q probe" t_yqp.log yq tyqrl probe times3.hex
echo "T done $(date +%T)"
bash $P/batch_r.sh
echo "R done $(date +%T)"
