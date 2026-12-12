# env: TREE TGT STEPS [FILTER]; started by hv.sh with RUSTUP_TOOLCHAIN=1.100.0 on the start line
date; . /private/tmp/qop/$TREE/scripts/env.sh; command -v cargo; rustc --version; echo "TC $RUSTUP_TOOLCHAIN"
export CARGO_TARGET_DIR=/private/tmp/qop/$TGT; Mf=/private/tmp/qop/$TREE/Cargo.toml
[ -e "$CARGO_TARGET_DIR" ] && echo "target exists before the run" || echo "target new"
fails=0
for s in $STEPS; do
  case $s in
    bins) cargo build --manifest-path $Mf --workspace --bins --locked --offline; r=$? ;;
    bins-release) cargo build --release --manifest-path $Mf --workspace --bins --locked --offline; r=$? ;;
    named) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --no-fail-fast --lib --test op_frames --test op_hello --test op_off --test op_stall --test op_watch --test op_source_rules --test op_windows_refusal; r=$? ;;
    whole) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --no-fail-fast; r=$? ;;
    probe) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --test qop_probe -- --nocapture --test-threads=1 $FILTER; r=$? ;;
    probe-build) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --test qop_probe --no-run; r=$? ;;
    list) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline -- --list > /private/tmp/qop/list_$TREE.txt; r=$? ;;
    diff) for sd in $SEEDS; do QOP_SEED=$sd QOP_OUT=/private/tmp/qop/out/$TREE-$sd$SUF.jsonl cargo test --release --manifest-path $Mf -p coagent-daemon --locked --offline --test qop_diff; r=$?; echo "seed $sd exit $r"; done ;;
    one) cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --test $T1 -- --exact $T2 --nocapture; r=$? ;;
    stall) for k in $(seq 1 $N); do echo "== stall run $k; $(date +%H:%M:%S); load $(sysctl -n vm.loadavg)"; cargo test --manifest-path $Mf -p coagent-daemon --locked --offline --test op_stall -- --exact op_a_stalled_reader_never_holds_a_gate_answer --nocapture; r=$?; echo "== run $k end $(date +%H:%M:%S) exit $r"; done ;;
  esac
  echo "STEP $s exit $r $(date +%H:%M:%S)"; [ $r -ne 0 ] && fails=1
done
exit $fails
