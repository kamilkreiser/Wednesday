#!/bin/bash
# (f) evidence matrix at 19e950f: each control x each of the 7 new rows, test alone (--exact); count of the row's
# evidence in `grep -A12 'panicked at' <log>` (the red runner's form). Usage: evid.sh <out tsv>
Q=/private/tmp/claude-501/qae4; OUT=$1; L=$Q/logs/evid; mkdir -p $L
ROWS=$(sed -n '/^  # The coordinator.s ruling: the email rule.s unguarded/,/^)/p' $Q/ph/scripts/red-controls-audit.sh | grep '^  "' | sed 's/^  "//; s/"$//; s/\\"/"/g')
CTRLS="${CTRLS:-cfg:email_unopened_token_reopens cfg:email_scheme_at_text_start cfg:email_scheme_letters_digits_only cfg:email_git_any_case cfg:email_git_before_dot_trim cfg:email_userinfo_no_rfc_end cfg:email_userinfo_no_dot_end cfg:email_url_whole_token cfg:email_userinfo_slash_only cfg:email_eats_scp_and_urls cfg:email_colon_any cfg:email_colon_later_slash cfg:email_tilde_not_kept pl:p7 pl:p7b pl:p7m pl:c_bslash pl:c_ctl pl:c_del pl:c_caret pl:ui_late pl:ui_early}"
for c in $CTRLS; do
  k=${c%%:*}; n=${c#*:}
  if [ $k = cfg ]; then D=ph; RED=$n; else D=pl/$n; RED=; fi
  T=$Q/${TPFX:-tm}_$n
  echo "== $n $(date +%T) tree $D redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-16) target $T (new: $( [ -e $T ] && echo no || echo yes))"
  while IFS='|' read -r name tgt test item ev; do
    log=$L/${TPFX:-tm}_${n}__$item.log
    { echo "control $n tree $D red=${RED:-none} redact.rs $(shasum -a 256 $Q/$D/crates/coagent-audit/src/redact.rs | cut -c1-64)"
      if [ -n "$RED" ]; then COAGENT_AUDIT_RED=$RED bash $Q/r.sh $Q/$D $T cargo test --locked -p coagent-audit --test ae4_email -- --exact $test 2>&1; else env -u COAGENT_AUDIT_RED bash $Q/r.sh $Q/$D $T cargo test --locked -p coagent-audit --test ae4_email -- --exact $test 2>&1; fi; echo "exit=$?"; } > $log
    cnt=$(grep -A12 'panicked at' $log | grep -cF -- "$ev")
    first=$(grep -A3 'panicked at' $log | grep -m1 -E '^AE4-[0-9]|^  *AE4-|assertion|control' | sed 's/^ *//' | cut -c1-230)
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "$item" "$cnt" "$(grep -o 'exit=[0-9]*' $log)" "$(grep -c 'RED CONTROL BUILD' $log)" "$(grep -c 'Compiling coagent-audit' $log)" "$first" >> $OUT
  done <<< "$ROWS"
done
echo "DONE $(date +%T)"
