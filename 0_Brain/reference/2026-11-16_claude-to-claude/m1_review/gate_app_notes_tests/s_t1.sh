# t1.sh <h|b>: the README block on one tree, then --list, then --nocapture
Q=/private/tmp/qapn-6c2db79; k=$1
F="$Q/s/frame.sh $Q/$k $Q/t$k $Q/t${k}r $Q/t${k}r/debug $Q/i$2"
RUSTUP_TOOLCHAIN=1.100.0 bash $F "buildapp fmt clippy buildroot" > $Q/t1_${k}_1build.log 2>&1
RUSTUP_TOOLCHAIN=1.100.0 bash $F test -- --test-threads=1 > $Q/t1_${k}_2suite.log 2>&1
RUSTUP_TOOLCHAIN=1.100.0 bash $F test -- --list > $Q/list_$k.txt 2>&1
RUSTUP_TOOLCHAIN=1.100.0 bash $F test -- --test-threads=1 --nocapture > $Q/t1_${k}_3nocapture.log 2>&1
echo "T1 $k done $(date)"
