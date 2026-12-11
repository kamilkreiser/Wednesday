# runs every scenario in Q/p through node; link.js from Q/h unless the case names a mutant file
Q=/private/tmp/ql2-179f738; U=$Q/h/apps/desktop/ui; H=$Q/h/apps/desktop/src-tauri/tests/lk_support/page.js
echo "node: $(command -v node) $(node --version)" > $Q/p/run.txt
run(){ name=$1; lj=$2; sc=$Q/p/$3.scenario.json
  ( cd $Q/p && node $H $U/app.js $U/claude.js $U/setup.js $lj "$(cat $sc)" > $Q/p/$name.out 2> $Q/p/$name.err ); echo "$name exit $? link.js=$lj" >> $Q/p/run.txt; }
date '+P START %H:%M:%S' >> $Q/p/run.txt
for f in $Q/p/*.scenario.json; do b=$(basename $f .scenario.json); run $b $U/link.js $b; done
run D1mut-odd7-N $Q/mu/D-1.link.js P-odd7-N
run D1mut-odd7-W $Q/mu/D-1.link.js P-odd7-W
run M2mut-null-allfail $Q/mu/M2.link.js P-null-allfail
run T1mut-T1 $Q/mu/T-1.link.js P-T1
run H0-order-race $Q/mu/R-race-2.link.js P-order-race
date '+P END %H:%M:%S' >> $Q/p/run.txt
