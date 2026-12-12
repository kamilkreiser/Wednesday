# sourced inside the start form: . env.sh <tree> <target>
export COAGENT_TOOLS=/private/tmp/qn2/tl CARGO_NET_OFFLINE=true HOME=/private/tmp/qn2/home TMPDIR=/private/tmp/qn2/tmpd
. "$1/scripts/env.sh"
export CARGO_TARGET_DIR="$2"
date; echo "TREE $1 TARGET $2"; command -v cargo; rustc --version; echo "TC $RUSTUP_TOOLCHAIN"; echo "RED VARS $(env | /usr/bin/grep -c -E '^COAGENT_[A-Z_]*RED')"
