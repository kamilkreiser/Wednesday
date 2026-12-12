#!/bin/bash
# t1.sh <tree> <target> <norun|run|timing> : the round's timing test, release. timing = my probe on rd/<file>
. /private/tmp/qn2/prog/env.sh /private/tmp/qn2/$1 /private/tmp/qn2/$2
M="--manifest-path /private/tmp/qn2/$1/Cargo.toml --release -p coagent-audit --locked --offline"
K="aun_redaction_time_scales_linearly_on_long_names_of_ordinary_parts"
case $3 in
 norun) cargo test $M --test aun_redact_time --no-run; echo "STEP norun exit $?" ;;
 run) sysctl -n vm.loadavg; cargo test $M --test aun_redact_time -- --ignored --exact $K --nocapture; echo "STEP run exit $?"; sysctl -n vm.loadavg ;;
 pnorun) cargo test $M --test qn2_time --no-run; echo "STEP pnorun exit $?" ;;
 probe) sysctl -n vm.loadavg; QN2_TIME_IN=/private/tmp/qn2/rd/$4 cargo test $M --test qn2_time -- --exact qn2_time_run --nocapture; echo "STEP probe exit $?"; sysctl -n vm.loadavg ;;
esac
date
