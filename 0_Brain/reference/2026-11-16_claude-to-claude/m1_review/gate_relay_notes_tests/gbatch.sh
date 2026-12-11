. /private/tmp/qrn-82c0fc5/slot.sh
Q=/private/tmp/qrn-82c0fc5
until grep -q SBATCH-DONE $Q/slot.log; do sleep 15; done
slot I
for p in d:td h:th; do t=${p%%:*}; g=${p#*:}; ( . $Q/env.sh $t $g tmpd; cargo build --manifest-path $Q/$t/Cargo.toml -p coagent-cli --bin coagent --locked --offline; echo "EXIT $?" ) > $Q/i_build_$t.log 2>&1; done
/usr/bin/python3 -B $Q/ifc.py > $Q/ifc.log 2>&1; leftovers I
slot G
( . $Q/env.sh mg tmg tmpd; date '+START %H:%M:%S'; cargo test --manifest-path $Q/mg/Cargo.toml -p coagent-relay -p coagent-cli --locked --offline --no-fail-fast; echo "EXIT $?"; date '+END %H:%M:%S' ) > $Q/g_test.log 2>&1; leftovers G
echo GBATCH-DONE >> $Q/slot.log
