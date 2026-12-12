# probes.sh: the built probe run light in bm1p, p1, p2, p3. One at a time.
Q=/private/tmp/qa2n; M=apps/desktop/Cargo.toml
export QA2_RULES=$Q/lf/rules.tsv
for k in "$@"; do
  [ -d "$Q/i$k" ] || mkdir "$Q/i$k"
  uptime
  t=zz_rules; [ $k = p3 ] && t=zz_end_
  BIN_DIR_T=thr SCR_T=i$k bash $Q/prog/cg.sh "${k}_run" $k t$k test $M --locked --offline --test zz_qa2 -- $t --test-threads=1 --nocapture
  { date '+%F %T %Z'; pgrep -fl '/private/tmp/qa2[n]/t'; pgrep -fl '/private/tmp/qa2[n]/i'; echo end; } > "$Q/logs/${k}_left.log" 2>&1
done
