# QA-POLICY-B-R2: toolchain linked (as coagent_merge_check.sh), own cargo home
export COAGENT_TOOLS=/private/tmp/claude-501/qpb2/tools
export RUSTUP_HOME=$COAGENT_TOOLS/rustup CARGO_HOME=$COAGENT_TOOLS/cargo
export PATH="$CARGO_HOME/bin:$PATH"
