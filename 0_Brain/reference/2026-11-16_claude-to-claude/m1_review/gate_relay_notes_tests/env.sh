# usage: . /private/tmp/qrn-82c0fc5/env.sh <tree> <target> <tmpd|cs>
export COAGENT_TOOLS=/private/tmp/qrn-82c0fc5/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qrn-82c0fc5/home
if [ "$3" = cs ]; then export TMPDIR='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qrn-cs-82c0fc5'; else export TMPDIR=/private/tmp/qrn-82c0fc5/tmpd; fi
export CARGO_TARGET_DIR=/private/tmp/qrn-82c0fc5/$2
. /private/tmp/qrn-82c0fc5/$1/scripts/env.sh
echo "TREE=$1 TARGET=$CARGO_TARGET_DIR TMPDIR=$TMPDIR"; command -v cargo; rustc -Vv | head -2
