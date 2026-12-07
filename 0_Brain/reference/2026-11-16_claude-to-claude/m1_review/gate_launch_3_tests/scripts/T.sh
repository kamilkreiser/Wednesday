Q=/private/tmp/ql3-2f27833
export COAGENT_TEST_BIN_DIR=$Q/tr/debug COAGENT_TEST_SCRATCH=$Q/it COAGENT_TEST_MAKE_PLUGIN=1
$Q/scripts/cg.sh $Q/h $Q/th $Q/logs/T_build.log build --manifest-path apps/desktop/Cargo.toml --locked; echo "STEP build exit $?"
$Q/scripts/cg.sh $Q/h $Q/th $Q/logs/T_fmt.log fmt --manifest-path apps/desktop/Cargo.toml --all --check; echo "STEP fmt exit $?"
$Q/scripts/cg.sh $Q/h $Q/th $Q/logs/T_clippy.log clippy --manifest-path apps/desktop/Cargo.toml --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
$Q/scripts/cg.sh $Q/h $Q/th $Q/logs/T_test.log test --manifest-path apps/desktop/Cargo.toml --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
