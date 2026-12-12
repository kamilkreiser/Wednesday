# cg.sh <log-name> <tree> <target-name> <subcommand> <manifest-relative> [cargo args... [-- test args...]]
# The start form of section 3. Test variables BIN_DIR_T (target whose debug holds the root programs)
# and SCR_T (scratch folder name) are read from the environment; both optional.
set -u
Q=/private/tmp/qa2n
log="$Q/logs/$1.log"; tree="$Q/$2"; target="$Q/$3"; sub="$4"; man="$5"; shift 5
{
  date '+%F %T %Z'
  echo "cargo $sub --manifest-path $tree/$man $*"
  RUSTUP_TOOLCHAIN=1.100.0 CG_TREE="$tree" CG_SUB="$sub" CG_MAN="$man" CG_TARGET="$target" bash -c '
    export COAGENT_TOOLS=/private/tmp/qa2n/tools CARGO_NET_OFFLINE=true HOME=/private/tmp/qa2n/home TMPDIR=/private/tmp/qa2n/tmpd CARGO_TARGET_DIR="$CG_TARGET"
    if [ -n "${BIN_DIR_T:-}" ]; then export COAGENT_TEST_BIN_DIR="/private/tmp/qa2n/$BIN_DIR_T/debug" COAGENT_TEST_NODE=/opt/homebrew/bin/node; fi
    if [ -n "${SCR_T:-}" ]; then export COAGENT_TEST_SCRATCH="/private/tmp/qa2n/$SCR_T"; fi
    . "$CG_TREE/scripts/env.sh" && command -v cargo && rustc --version && cargo "$CG_SUB" --manifest-path "$CG_TREE/$CG_MAN" "$@"' cg "$@"
  echo "exit=$?"
  date '+%F %T %Z'
} > "$log" 2>&1
