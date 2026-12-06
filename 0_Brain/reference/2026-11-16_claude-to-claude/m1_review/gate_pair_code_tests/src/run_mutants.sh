set -u
Q=/private/tmp/qa-pc-6eef74
export QA_FWD_BIN=$(ls $Q/thp/debug/build/coagent-daemon/*/out/qa_pc_fwd-* | head -1)
cg() { python3 -B $Q/src/cg.py "$@"; }
for m in m1 m2 m3 m4 m5 m6 m7 m8; do
  df -h /private/tmp /Volumes/Laptop-DEV | tail -2 >> $Q/logs/mutants.df
  cg $Q/$m $Q/t$m ${m}_build -- build --workspace --bins --locked
  cg $Q/$m $Q/t$m ${m}_pc_code -- test --locked --no-fail-fast -p coagent-daemon --test pc_code -- --test-threads=1
  case $m in
    m3) cg $Q/$m $Q/t$m ${m}_relay -- test --locked --no-fail-fast -p coagent-relay ;;
    m6) cg $Q/$m $Q/t$m ${m}_invites -- test --locked --no-fail-fast -p coagent-daemon --test invites -- --test-threads=1 ;;
  esac
  case $m in
    m1|m4|m8)
      cg $Q/$m $Q/t${m}r ${m}_release -- build --release --workspace --bins --locked
      case $m in m1) S=S7;; m4) S=S4;; m8) S=S7b;; esac
      QA_BIN=$Q/t${m}r/release python3 -B $Q/src/scen.py $S _$m > $Q/s/${S}_$m.stdout 2>&1; echo "$S against $m rc=$?";;
  esac
done
echo MUTANTS_DONE
