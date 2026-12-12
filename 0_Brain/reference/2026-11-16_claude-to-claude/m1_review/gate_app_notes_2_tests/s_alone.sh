# The reds under AB-1 and AB-2 that their rows do not name, each run again alone (light: same tree, same target).
Q=/private/tmp/qa2n; S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md'
M=apps/desktop/Cargo.toml
for f in alone_trees alone_a1_refusals alone_a1_confined alone_a2_refusals alone_left; do [ -e "$Q/logs/$f.log" ] && { echo "log exists: $f"; exit 9; }; done
printf '\n**After the compaction: a slip.** The second seat wrote STATUS from the QO1 result on, and a first text of the verdict, before it read again what L202 names. It has now read all of it whole (brief, ADDENDUM-1, STATUS, AFTER-BLIND, a3, a4, the lane STATUS from 241). Found missing by that reading: the reds under AB-1 and AB-2 that their rows do not name were never run again alone, as the (M) table asks.\nIN PROGRESS: those reds again, alone; then the verdict corrected, %s\n' "$(date '+%F %T %Z')" >> "$S"
{ date '+%F %T %Z'; for k in a1 a2; do echo "$k against ref"; /usr/bin/python3 -B $Q/prog/trees.py $Q/ref $Q/$k; done; date '+%F %T %Z'; uptime; } > $Q/logs/alone_trees.log 2>&1
BIN_DIR_T=thr SCR_T=ia1 bash $Q/prog/cg.sh alone_a1_refusals a1 ta1 test $M --locked --offline --test pr_refusals -- --exact disk::pr_refusals --test-threads=1
BIN_DIR_T=thr SCR_T=ia1 bash $Q/prog/cg.sh alone_a1_confined a1 ta1 test $M --locked --offline --test pr_writes_confined -- --exact pr_writes_confined --test-threads=1
BIN_DIR_T=thr SCR_T=ia2 bash $Q/prog/cg.sh alone_a2_refusals a2 ta2 test $M --locked --offline --test pr_refusals -- --exact disk::pr_refusals --test-threads=1
{ date '+%F %T %Z'; pgrep -fl '/private/tmp/qa2[n]/t'; pgrep -fl '/private/tmp/qa2[n]/i'; echo end; } > $Q/logs/alone_left.log 2>&1
