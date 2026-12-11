#!/bin/bash
# heavy.sh <name> <tree> <target> <scratch> <home-name> <cargo test args...>
# ADDENDUM-1 load gate, floors, then cargo test in a cleared environment with HOME etc. inside Q/hm.
Q=/private/tmp/qlk-113217d; name=$1; tree=$2; tgt=$3; scr=$4; hm=$Q/hm/$5; shift 5
r1="$(date +%T) $(sysctl -n vm.loadavg)"; sleep 20; r2="$(date +%T) $(sysctl -n vm.loadavg)"
echo "LOAD READ 1: $r1"; echo "LOAD READ 2: $r2"
l1=$(echo "$r1" | awk '{print $3}'); l2=$(echo "$r2" | awk '{print $3}')
awk -v a="$l1" -v b="$l2" 'BEGIN{exit !(a<8 && b<8)}' || { echo "LOAD GATE: WAIT"; exit 3; }
ft=$(df -g /private/tmp | awk 'NR==2{print $4}'); fv=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
echo "FLOORS: /private/tmp ${ft}G, Laptop-DEV ${fv}G"; { [ "$ft" -lt 8 ] || [ "$fv" -lt 2 ]; } && { echo "STOP Q-DISK"; exit 4; }
mkdir -p "$hm/.claude"; [ -d "$tgt" ] || mkdir "$tgt"; [ -d "$scr" ] || mkdir "$scr"
echo "START $(date '+%F %T')"
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin HOME="$hm" USERPROFILE="$hm" CLAUDE_CONFIG_DIR="$hm/.claude" \
  TREE="$tree" TGT="$tgt" SCR="$scr" bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools" CARGO_NET_OFFLINE=true; . "$TREE/scripts/env.sh"; export RUSTUP_TOOLCHAIN=1.100.0; command -v cargo; rustc --version; command -v node; node --version; echo "HOME=$HOME COAGENT_APP_DATA_DIR=${COAGENT_APP_DATA_DIR-unset}"
CARGO_TARGET_DIR="$TGT" COAGENT_TEST_BIN_DIR=/private/tmp/qlk-113217d/troot/debug COAGENT_TEST_SCRATCH="$SCR" cargo test --manifest-path "$TREE/apps/desktop/Cargo.toml" --locked --offline --no-fail-fast "$@"; echo "STEP test exit $?"' _ "$@"
echo "END $(date '+%F %T')"
echo "pgrep Q:"; pgrep -fl '/private/tmp/qlk-113217d' | grep -v -E 'heavy\.sh|sc/heavy'
