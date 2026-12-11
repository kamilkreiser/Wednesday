#!/bin/bash
# (T1) with RULED 6's record around it. Run from nowhere in particular (no cd).
Q=/private/tmp/qwz2-82617ae
rec() { # $1 = before|after
  /bin/test -d "$HOME/Library/Application Support/CoAgent"; e=$?; echo "exists $e"
  if [ $e -eq 0 ]; then /usr/bin/find "$HOME/Library/Application Support/CoAgent" -maxdepth 1 -exec /usr/bin/stat -f '%i %m %z %N' {} + > $Q/real_$1.txt; fi
  echo "pgrep coagentd:"; pgrep -fl coagentd; echo "pgrep coagent-app:"; pgrep -fl coagent-app
}
{ echo "== RULED 6 before $(date '+%H:%M:%S')"; rec before; } > $Q/real_rec_before.log 2>&1
mkdir $Q/troot $Q/th $Q/it
echo "T1 start $(date '+%Y-%m-%d %H:%M:%S')" > $Q/t1_times.txt
bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true; . /private/tmp/qwz2-82617ae/h/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version; command -v node; node --version
CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/troot cargo build --manifest-path /private/tmp/qwz2-82617ae/h/Cargo.toml --locked --offline -p coagent-daemon -p coagent-cli --bins; echo "STEP root exit $?"
CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/th cargo build --manifest-path /private/tmp/qwz2-82617ae/h/apps/desktop/Cargo.toml --locked --offline; echo "STEP build exit $?"
CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/th cargo fmt --manifest-path /private/tmp/qwz2-82617ae/h/apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/th cargo clippy --manifest-path /private/tmp/qwz2-82617ae/h/apps/desktop/Cargo.toml --all-targets --locked --offline -- -D warnings; echo "STEP clippy exit $?"
CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/th COAGENT_TEST_BIN_DIR=/private/tmp/qwz2-82617ae/troot/debug COAGENT_TEST_SCRATCH=/private/tmp/qwz2-82617ae/it cargo test --manifest-path /private/tmp/qwz2-82617ae/h/apps/desktop/Cargo.toml --locked --offline --no-fail-fast -- --test-threads=1 --nocapture; echo "STEP test exit $?"
for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do CARGO_TARGET_DIR=/private/tmp/qwz2-82617ae/th cargo deny --manifest-path /private/tmp/qwz2-82617ae/h/apps/desktop/Cargo.toml -t "$t" check licenses; echo "STEP deny $t exit $?"; done' > /private/tmp/qwz2-82617ae/suite.log 2>&1
echo "T1 end $(date '+%Y-%m-%d %H:%M:%S')" >> $Q/t1_times.txt
{ echo "== RULED 6 after $(date '+%H:%M:%S')"; rec after; } > $Q/real_rec_after.log 2>&1
echo "pgrep Q after T1:" >> $Q/t1_times.txt; pgrep -fl '/private/tmp/qwz2-82617ae' >> $Q/t1_times.txt
