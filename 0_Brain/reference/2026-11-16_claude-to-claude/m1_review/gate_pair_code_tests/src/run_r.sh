set -u
Q=/private/tmp/qa-pc-6eef74
df -h /private/tmp /Volumes/Laptop-DEV | tail -2 > $Q/logs/r.df
t0=$(date +%s)
env COAGENT_TOOLS=$Q/tools TMPDIR=$Q/tools/tmp CARGO_TARGET_DIR=$Q/tred RED_ONLY='code_ctx_without_pin|code_words_logged|code_parsed_after_connect|no_key_confirm' bash $Q/h/scripts/red-controls-daemon.sh > $Q/logs/r_daemon.log 2>&1
echo "red-controls-daemon exit=$? seconds=$(( $(date +%s)-t0 ))"
shasum -a 256 $Q/h/crates/coagent-relay/src/client.rs $Q/h/crates/coagent-relay/src/tls.rs $Q/hr/crates/coagent-relay/src/client.rs $Q/hr/crates/coagent-relay/src/tls.rs > $Q/logs/r_sha_before.txt
t0=$(date +%s)
env COAGENT_TOOLS=$Q/tools TMPDIR=$Q/tools/tmp CARGO_TARGET_DIR=$Q/trelay bash -c '. '$Q'/hr/scripts/env.sh && exec python3 -B '$Q'/hr/crates/coagent-relay/red-controls/run.py --only M06 M07 M08 M09 M121' > $Q/logs/r_relay.log 2>&1
echo "relay run.py exit=$? seconds=$(( $(date +%s)-t0 ))"
shasum -a 256 $Q/h/crates/coagent-relay/src/client.rs $Q/h/crates/coagent-relay/src/tls.rs $Q/hr/crates/coagent-relay/src/client.rs $Q/hr/crates/coagent-relay/src/tls.rs > $Q/logs/r_sha_after.txt
diff -r $Q/h $Q/hr > $Q/logs/r_tree_diff.txt 2>&1; echo "hr vs h diff lines: $(wc -l < $Q/logs/r_tree_diff.txt)"
echo R_DONE
