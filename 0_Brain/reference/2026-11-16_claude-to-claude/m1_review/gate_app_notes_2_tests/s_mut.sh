# mut.sh <copy> [<copy>...]: for each, the slot rule, its app build (empty target), the slot rule, the WHOLE suite.
Q=/private/tmp/qa2n; M=apps/desktop/Cargo.toml
for k in "$@"; do
  [ -e "$Q/t$k" ] && { echo "target exists: $k"; exit 9; }
  mkdir "$Q/i$k" || exit 9
  /usr/bin/python3 -B $Q/prog/gate.py "build and suite of Q/$k" || exit 3
  bash $Q/prog/cg.sh "m_${k}_build" $k t$k build $M --locked --offline
  BIN_DIR_T=thr SCR_T=i$k bash $Q/prog/cg.sh "m_${k}_suite" $k t$k test $M --locked --offline --no-fail-fast -- --test-threads=1
  { date '+%F %T %Z'; pgrep -fl '/private/tmp/qa2[n]/t'; pgrep -fl '/private/tmp/qa2[n]/i'; echo end; } > "$Q/logs/m_${k}_left.log" 2>&1
  /usr/bin/python3 -B -I $Q/prog/readlog.py "$Q/logs/m_${k}_suite.log" > "$Q/logs/m_${k}_read.txt" 2>&1
done
date '+%F %T %Z'
