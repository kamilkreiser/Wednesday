# m.sh <copy> <scratch no> <test names...>: the mutant's build and its tests
Q=/private/tmp/qapn-6c2db79; c=$1; n=$2; shift 2; a=()
for t in "$@"; do a+=(--test "$t"); done
RUSTUP_TOOLCHAIN=1.100.0 bash $Q/s/frame.sh $Q/$c $Q/t$c - $Q/thr/debug $Q/i$n buildapp > $Q/m_$c.log 2>&1
RUSTUP_TOOLCHAIN=1.100.0 bash $Q/s/frame.sh $Q/$c $Q/t$c - $Q/thr/debug $Q/i$n test --no-fail-fast "${a[@]}" -- --test-threads=1 >> $Q/m_$c.log 2>&1
