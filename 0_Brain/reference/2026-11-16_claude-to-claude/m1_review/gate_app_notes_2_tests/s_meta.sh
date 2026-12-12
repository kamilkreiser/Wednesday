# meta.sh <log> <tree>: (G) step 5, cargo metadata --locked --offline on the app workspace; the JSON is dropped.
Q=/private/tmp/qa2n; tree=$Q/$2
[ -e "$Q/logs/$1.log" ] && { echo "log exists"; exit 9; }
{ date '+%F %T %Z'; uptime
  echo "cargo metadata --manifest-path $tree/apps/desktop/Cargo.toml --locked --offline --format-version 1 > /dev/null"
  RUSTUP_TOOLCHAIN=1.100.0 T=$tree bash -c 'export COAGENT_TOOLS=/private/tmp/qa2n/tools CARGO_NET_OFFLINE=true HOME=/private/tmp/qa2n/home TMPDIR=/private/tmp/qa2n/tmpd CARGO_TARGET_DIR=/private/tmp/qa2n/tmeta
    . "$T/scripts/env.sh" && command -v cargo && rustc --version && cargo metadata --manifest-path "$T/apps/desktop/Cargo.toml" --locked --offline --format-version 1 > /dev/null'
  echo "exit=$?"; date '+%F %T %Z'; } > $Q/logs/$1.log 2>&1
