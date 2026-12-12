#!/bin/bash
# cell (T): step 1 (N T T N N T), step 2 (probe N, T), step 3 (Y-Q)
P=/private/tmp/qn2/prog; L=/private/tmp/qn2; head -3 $L/rd/times.hex > $L/rd/times3.hex
r(){ bash $P/run1.sh "(T) $1" $L/$2 bash $P/t1.sh $3 $4 $5 $6; }
r "N no-run" t_n_norun.log n tnrl norun; r "T no-run" t_t_norun.log t ttrl norun
r "N run 1" t_n_1.log n tnrl run; r "T run 1" t_t_1.log t ttrl run; r "T run 2" t_t_2.log t ttrl run
r "N run 2" t_n_2.log n tnrl run; r "N run 3" t_n_3.log n tnrl run; r "T run 3" t_t_3.log t ttrl run
r "probe N no-run" t_pt_norun.log pt tpt pnorun; r "probe T no-run" t_ptt_norun.log ptt tptt pnorun
r "probe N" t_pt.log pt tpt probe times.hex; r "probe T" t_ptt.log ptt tptt probe times.hex
r "Y-Q no-run" t_yq_norun.log yq tyqrl norun
for i in 1 2 3; do r "Y-Q run $i" t_yq_$i.log yq tyqrl run; done
r "Y-Q probe no-run" t_yqp_norun.log yq tyqrl pnorun; r "Y-Q probe" t_yqp.log yq tyqrl probe times3.hex
echo done
