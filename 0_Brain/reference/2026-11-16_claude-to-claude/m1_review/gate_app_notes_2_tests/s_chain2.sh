# chain2.sh: the second seat's heavy runs, one at a time, each behind the slot rule (gate.py).
# o1 into the new target to1r (ADDENDUM-1 section 3), o2, o3, then the row probe copy bm1p and the survivors' probe copies p1 p2 p3 (built here, run light later).
Q=/private/tmp/qa2n; M=apps/desktop/Cargo.toml
gate() { /usr/bin/python3 -B $Q/prog/gate.py "$1" || exit 3; }
mutant() { # <copy> <target> <build log> <suite log>
  k=$1; t=$2
  [ -e "$Q/$t" ] && { echo "target exists: $t"; exit 9; }
  [ -e "$Q/logs/$3.log" ] && { echo "log exists: $3"; exit 9; }
  [ -d "$Q/i$k" ] || mkdir "$Q/i$k" || exit 9
  [ -z "$(ls -A "$Q/i$k")" ] || { echo "scratch not empty: i$k"; exit 9; }
  gate "the build of Q/$k into Q/$t"
  bash $Q/prog/cg.sh "$3" $k $t build $M --locked --offline
  gate "the suite of Q/$k"
  BIN_DIR_T=thr SCR_T=i$k bash $Q/prog/cg.sh "$4" $k $t test $M --locked --offline --no-fail-fast -- --test-threads=1
  { date '+%F %T %Z'; pgrep -fl '/private/tmp/qa2[n]/t'; pgrep -fl '/private/tmp/qa2[n]/i'; echo end; } > "$Q/logs/m_${k}_left.log" 2>&1
  /usr/bin/python3 -B -I $Q/prog/readlog.py "$Q/logs/$4.log" > "$Q/logs/m_${k}_read.txt" 2>&1
}
mutant o1 to1r m_o1_build-r2 m_o1_suite
mutant o2 to2 m_o2_build m_o2_suite
mutant o3 to3 m_o3_build m_o3_suite
for k in bm1p p1 p2 p3; do
  [ -e "$Q/t$k" ] && { echo "target exists: $k"; exit 9; }
  gate "the build of the probe in Q/$k"
  bash $Q/prog/cg.sh "${k}_build" $k t$k test $M --locked --offline --test zz_qa2 --no-run
done
date '+%F %T %Z'
