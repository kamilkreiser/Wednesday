IN PROGRESS

# QA-POLICY-C: the independent check of `policy-c` (head `827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3`, base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`)

Seat QA-POLICY-C (Opus), 2026-11-30. Brief `briefs_drafts/2026-11-30_coagent_QA-POLICY-C_check_brief.md`. STATUS `coagent/5_Project_History/STATUS_QA_POLICY_C.md`. Evidence `m1_review/gate_policy_c_tests/`. My folders: `W=coagent/tools/tmp/qpc/81eead` (sources), `B=/private/tmp/qpc-81eead` (everything a tool makes again). Every comparison is against `4aa9104` (main) and `5cab5e4`; later mains are not judged.

## Proofs (section 0, re-read by my own read verbs)
- `git ls-remote origin policy-c main`: `827cc937…` / `4aa91041…`. Four commits `a4afe30`, `163d426`, `4f8eb99`, `827cc93`, one parent each, first parent `4aa9104`. `827cc93^{tree}` `367d6722…`; `827cc93:crates/coagent-policy` `fd8c4119…`. The policy crate and `docs/POLICY.md` at `4aa9104` equal those at `4b1a942`. Numstat as the brief. The seat's STATUS: 294 lines, 56 286 bytes, last line `READY FOR QA POLICY-C`. No STOP Q1.
