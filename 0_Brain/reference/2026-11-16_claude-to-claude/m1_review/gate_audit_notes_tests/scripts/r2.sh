#!/bin/bash
# (R2): by hand, one cargo command per lane red name, with --test for every file its rows name. Tree Q/h, target Q/thr.
Q=/private/tmp/qan-190b740
export COAGENT_TOOLS=$Q/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$Q/home TMPDIR=$Q/tmpd; . $Q/h/scripts/env.sh; command -v cargo; rustc -Vv | head -1
export CARGO_TARGET_DIR=$Q/thr
run(){ n=$1; shift; a=(); for t in "$@"; do a+=(--test "$t"); done
  echo "=== NAME $n $(date '+%T') files: $*"
  COAGENT_AUDIT_RED="$n" cargo test --manifest-path $Q/h/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast "${a[@]}" 2>&1
  echo "=== EXIT $n $?"; }
echo "=== NAME none (green control, same files) $(date '+%T')"; cargo test --manifest-path $Q/h/Cargo.toml -p coagent-audit --locked --offline --no-fail-fast --test aun_redact_table --test aun_flag_wrappers --test aun_chain --test aun_fork --test gate_r5 2>&1; echo "=== EXIT none $?"
run redact_strip_rewrites_output aun_redact_table
run redact_strip_set_narrow aun_redact_table
run name_pass_substring aun_redact_table
run mysql_spaced_p_masked aun_redact_table
run flag_after_space_only aun_redact_table aun_flag_wrappers
run assign_skips_eq_slash aun_redact_table
run no_docker_login_p aun_redact_table
run no_netrc_password aun_redact_table
run no_sql_password_literal aun_redact_table
run no_htpasswd_b aun_redact_table
run window_cuts_words aun_redact_table
run empty_chain_left aun_chain
run fork_store_error_answered aun_fork
run evidence_store_error_answered aun_fork gate_r5
echo "END $(date '+%T')"
