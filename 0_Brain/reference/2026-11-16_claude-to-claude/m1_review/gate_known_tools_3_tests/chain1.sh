#!/bin/bash
Q=/private/tmp/qk3n; G="bash $Q/bin/go.sh"
n="--manifest-path $Q/n/Cargo.toml"
$G t1_fmt $Q/n $Q/tn "cargo fmt $n --all --check"
$G t1_clippy $Q/n $Q/tn "cargo clippy $n --locked --offline -p coagent-policy --all-targets -- -D warnings"
$G t1_list $Q/n $Q/tn "cargo test $n --locked --offline -p coagent-policy -- --list"
$G w_t12 $Q/n $Q/tn "cargo test $n --locked --offline -p coagent-policy --test t12_docs"
$G w_t25 $Q/n $Q/tn "cargo test $n --locked --offline -p coagent-policy --test t25_owner_allow -- --exact docs_name_the_owner_origin"
$G w_t21 $Q/n $Q/tn "cargo test $n --locked --offline -p coagent-policy --test t21_bypass_refusals -- --exact the_word_list_and_the_steps_are_documented"
for m in yw yd yg y3 y2 sl z1 z2 z3; do
 c="cargo test --manifest-path $Q/$m/Cargo.toml --locked --offline -p coagent-policy --test t30_own_inbox_tools"
 $G m_${m}_build $Q/$m $Q/t$m "$c --no-run"
 $G m_${m}_t30 $Q/$m $Q/t$m "$c -- --exact a_grep_glob_naming_a_credential_file_asks_on_the_red_card --nocapture"
done
for m in yw yd yg y3 z1; do
 $G m_${m}_suite $Q/$m $Q/t$m "cargo test --manifest-path $Q/$m/Cargo.toml --locked --offline -p coagent-policy --no-fail-fast"
done
