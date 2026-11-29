#!/bin/bash
# usage: diff_run.sh   (base and head release builds, the 4 seeds each, the noise control)
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qgb2/cbc897"; S=/private/tmp/qgb2-cbc897
SEEDS="985559099134 754224988631 675792765964 280339261629"
for side in base head; do
  T="$W/trees/$side"
  cp -p "$W/harness/qgb2_harness.rs" "$T/crates/coagent-daemon/tests/qgb_harness.rs"
  cmp "$W/harness/qgb2_harness.rs" "$T/crates/coagent-daemon/tests/qgb_harness.rs" && echo "$side harness cmp-silent"
  find "$T" -name '*.rs' -exec touch {} +
  echo "df $(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}') GiB project volume; $(df -g /private/tmp | awk 'NR==2{print $4}') GiB S; $(date +%T)"
  python3 -B "$W/run.py" "$T" $S/targets/r_$side "$W/logs/build_$side.log" -- cargo build --release --workspace --bins --locked
  echo "$side build rc=$(cat "$W/logs/build_$side.log.rc") own compiles: $(grep -c "Compiling coagent-daemon v0.0.1 (.*trees/$side" "$W/logs/build_$side.log")"
  for s in $SEEDS; do
    od="$W/out/$side/$s"; mkdir -p "$od"
    python3 -B "$W/run.py" "$T" $S/targets/r_$side "$od/run.log" QGB_SEED=$s QGB_SIDE=$side QGB_OUT="$od/out" QGB_LOGS="$od" -- cargo test --release --locked -p coagent-daemon --test qgb_harness -- --nocapture
    echo "$side $s rc=$(cat "$od/run.log.rc") $(grep -h 'qgb: seed' "$od/run.log") $(date +%T)"
  done
  if [ $side = base ]; then
    s=985559099134; od="$W/out/base2/$s"; mkdir -p "$od"
    python3 -B "$W/run.py" "$T" $S/targets/r_base "$od/run.log" QGB_SEED=$s QGB_SIDE=base QGB_OUT="$od/out" QGB_LOGS="$od" -- cargo test --release --locked -p coagent-daemon --test qgb_harness -- --nocapture
    echo "base2 $s rc=$(cat "$od/run.log.rc") $(grep -h 'qgb: seed' "$od/run.log")"
  fi
done
echo DIFF RUN DONE $(date +%T)
