#!/bin/bash
Q=/private/tmp/qkt2-88fd7ba
echo "T2 START $(date)" > $Q/t2_times.txt
( cd /private/tmp/qkt2-88fd7ba/c && HOME=/private/tmp/qkt2-88fd7ba/home TMPDIR=/private/tmp/qkt2-88fd7ba/tmpd COAGENT_TOOLS=/private/tmp/qkt2-88fd7ba/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=/private/tmp/qkt2-88fd7ba/tc RED_CONTROLS_LOG=/private/tmp/qkt2-88fd7ba/red-normal.log COAGENT_TEST_TMP=/private/tmp/qkt2-88fd7ba/tt-c CARGO_HOME=/private/tmp/qkt2-88fd7ba/tools/cargo RUSTUP_HOME=/private/tmp/qkt2-88fd7ba/tools/rustup PATH="/private/tmp/qkt2-88fd7ba/tools/cargo/bin:$PATH" bash crates/coagent-policy/red-controls.sh ) > /private/tmp/qkt2-88fd7ba/red.log 2>&1; echo "exit $?" >> $Q/t2_times.txt
echo "T2 END $(date)" >> $Q/t2_times.txt
