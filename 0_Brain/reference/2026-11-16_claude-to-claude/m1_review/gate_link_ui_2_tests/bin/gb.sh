Q=/private/tmp/ql2-179f738
while true; do a=$(sysctl -n vm.loadavg); ta=$(date +%T); sleep 20; b=$(sysctl -n vm.loadavg); tb=$(date +%T); echo "GATE $ta $a | $tb $b" >> $Q/gb_times.txt
 la=$(echo $a|awk '{print $2}'); lb=$(echo $b|awk '{print $2}'); awk "BEGIN{exit !($la<8 && $lb<8)}" && break; echo "GATE WAIT $(date +%T)" >> $Q/gb_times.txt; sleep 300; done
echo "heavy_runs=$(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh)" >> $Q/gb_times.txt; df -g /private/tmp /Volumes/Laptop-DEV | tail -2 >> $Q/gb_times.txt
date '+START %T' >> $Q/gb_times.txt
bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true HOME=/private/tmp/ql2-179f738/hm/gb USERPROFILE=/private/tmp/ql2-179f738/hm/gb CLAUDE_CONFIG_DIR=/private/tmp/ql2-179f738/hm/gb/.claude TMPDIR=/private/tmp/ql2-179f738/tmpd; unset COAGENT_APP_DATA_DIR; . /private/tmp/ql2-179f738/gb/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version; command -v node; node --version
CARGO_TARGET_DIR=/private/tmp/ql2-179f738/tgbr cargo build --manifest-path /private/tmp/ql2-179f738/gb/Cargo.toml --locked --offline -p coagent-daemon -p coagent-cli --bins; echo "STEP root exit $?"
CARGO_TARGET_DIR=/private/tmp/ql2-179f738/tgb cargo build --manifest-path /private/tmp/ql2-179f738/gb/apps/desktop/Cargo.toml --locked --offline; echo "STEP build exit $?"
CARGO_TARGET_DIR=/private/tmp/ql2-179f738/tgb COAGENT_TEST_BIN_DIR=/private/tmp/ql2-179f738/tgbr/debug COAGENT_TEST_SCRATCH=/private/tmp/ql2-179f738/igb cargo test --manifest-path /private/tmp/ql2-179f738/gb/apps/desktop/Cargo.toml --locked --offline --no-fail-fast --test as_ipc_against_a_real_daemon --test as_join_blob_not_logged --test lk_invite_view --test lk_join_words --test lk_page -- --test-threads=1 --nocapture; echo "STEP test exit $?"' > $Q/gb.log 2>&1
date '+END %T' >> $Q/gb_times.txt
