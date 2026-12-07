Q=/private/tmp/ql3-2f27833
export COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_MAKE_PLUGIN=1
for m in m1:ln_mac_script m1p:ln_mac_script m2:ln_mac_script m2p:ln_mac_script m3:ln_check_states m4:ln_check_states; do
  n=${m%%:*}; t=${m##*:}; mkdir -p $Q/i$n
  echo "heavy: $(bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh) df: $(df -g /private/tmp | tail -1 | awk '{print $4}')G"
  COAGENT_TEST_SCRATCH=$Q/i$n $Q/scripts/cg.sh $Q/$n $Q/t$n $Q/logs/M_$n.log test --manifest-path apps/desktop/Cargo.toml --locked --test $t -- --test-threads=1 --nocapture
  echo "MUTANT $n --test $t exit $?"
done
