# Drafter's notes: the RN2 re-check brief pair (ROSTER-NOTES after its fix round), 2026-12-12

Written: `2026-12-12_coagent_RN2-recheck_brief_candidate_UNREAD-BY-FRIDAY.md` and `2026-12-12_coagent_RN2-recheck_AFTER-BLIND_candidate_UNREAD-BY-FRIDAY.md` (this folder). Both name their issued forms `2026-12-12_coagent_QA-ROSTER-NOTES-2_check_brief.md` and `…_QA-ROSTER-NOTES-2_AFTER-BLIND.md` (absent at drafting; Friday renames at issue). Both carry `<HH:MM>` for the sent time.
Read whole: the fix order (226 lines), its second reader's findings (330), the first verdict (250), the first check pair (212 + 112), the model pair QA-KNOWN-TOOLS-2 (205 + 141), the lane's STATUS `## ADDENDUM-2` section (`:181-294`).
Built, ran, wrote in the project: nothing. Read verbs only; `ls-remote origin` once, on the repository.

## What I measured (each re-done by a read verb or Python over `git show` blobs, with controls where named)
- `ls-remote origin` 09:57:32-09:57:35: main `1d4f136d…` (= M), roster-notes `7c16ef94…` (= N), audit-notes `190b740a…` (= AN).
- First-parent `H..N`: X `5a81469b…` (parents H, M) 09:39:33; T `54265779…` 09:41:43; N 09:44:05. `M` ancestor of `N` (rc 0). `merge-base N AN` = D.
- numstat `X N`: BACKLOG 21/0, `rn_removed_keys.rs` 112/0. X tree `82e561f0…`, X BACKLOG `21eaee4f…` (both as the order named). BACKLOG X 471 049 B / 2 492; N 475 090 / 2 513; X and M byte prefixes of N; appended 4 041 B / 21 lines (control fires). Test file: H's a prefix of N's; 573 lines, 8 `#[test]`.
- Anchors at N (Python, control 2 each): X-9 old side 1 (line 1000), new side 0; the `.any(…)` line 1; the `propose` call 1; the insert line 1; `rn_h_…` 1; `missed.is_empty()` 1 (assert at 569). Script blob `e6665a59…` equal at H and N; rows `:161-:164` as in the AFTER-BLIND.
- Crate tree table D/H/M/N/AN (AFTER-BLIND section 0). The daemon and audit-host build on the roster crate (`Cargo.toml` at N).
- The lane's Item 3 figures against its logs (`grep`): 10/12/28, 10/14; `^reach: ` 110/110/109/109/110 head, 109/109/108 base. `12 / 10 / 10` in `<ls>` only inside the ADDENDUM-2 quotations (`:217`, `:219`, `:223`).
- The lane's logs: `stat` birth/change of all seven, their `Compiling` counts and `Finished` figures (AFTER-BLIND section 4). Symlinks: `tests/gate/common -> ../common`, `tests/gate/gate/gate_hostile -> ../gate_hostile`.
- `df -g` 09:59:05: Laptop-DEV 27 GiB available; load 4.92. No `qrn2*` in /private/tmp.

## Weak or fast points in the lane's ADDENDUM-2 section (STATUS line numbers)
1. `:184` says the re-read of the brief, ADDENDUM-1, ADDENDUM-2, STATUS and the verdict happened "09:39-09:4x", but `<rn2>` was born 09:39:12, A1 at 09:39:15 (`:195`) and X was committed 09:39:33. The order says re-read FIRST (`<a2>:3`). Either it ran beside Item 1 or it was partial.
2. `:206` (p1): the log holds 56 `Compiling` lines and `Finished … 2.92s`, after only a check-only clippy build (26 lines, 15.33 s). This is the least credible figure. The (p2) build from an empty target was 67 crates in 7.86 s, close to the first check's 6-27 s row builds [V:66]. The re-check's own times decide.
3. `:248` Closing (b) is written "09:5x" and listed before (c). Its logs are born 09:44:46-09:45:07, before (c). A record slip.
4. `:215-236` Items 3 and 4 plus commit N in 77 s (09:42:48 to 09:44:05). `:238-246` Scope, S2, (p3) and Closing (a) have no time and no log. `:264` Closing (e) has no log. (p3) needed a second try (`:241`).
5. `:208` The lane did not raise the order's named `STOP Q6` on extra `diff` output. It explained the cause (committed symbolic links) and re-ran with `--no-dereference`. Friday's ruling is needed (item 3 below).
6. `<wt>` was not shown clean at T or N before (p1), (c) and (d) ran. Porcelain was read only at A1 and A4 (`:195`, `:198`).
7. Overall: 17 minutes. That fits the order's reduced scope (no differential, release property or dependants), a load of 3-5 and a fast machine. Every log is born after the commit it names, and its compile lines name the tree claimed. Nothing I read shows a fabricated run; the (p1) figure is the one to test.

## Items for Friday to rule (also in the AFTER-BLIND section 8 and the brief's RULED [PROPOSED] marks)
1. **Y-2 (`take(2)`)**: the new test removes exactly two devices, and `check_transition` sets no bound on removals, so a loop bounded at two should pass every test. If it survives with a probe that shows a third device's twins accepted, is that NO GO (N2) under the commission's rule? Or is it a Major against the lane's tests plus a finding against the fix order, which sketched exactly two and which the lane built word for word? I drafted N2 (brief RULED 2 (d)). This is the ruling most likely to move the verdict.
2. The time (about four hours; the daemon suite is about one hour) and the cut order: brief RULED 1.
3. The lane's departure from `STOP Q6` on `diff` output: drafted as a Note plus a finding against the order's literal.
4. The dependants' grades (brief RULED 5): a red at N that is green at M is N3, and a red at both is a Note against main. A daemon build failure is N6 or a Major by file.
5. The mutant cap: at most 5 besides X-9, with Y-2, Y-L and Y-P mandatory and at least 2 of the checker's own. That makes 5 if none overlap. Rule whether to lift the cap to 6.
6. Whether the order's four cross-effect readings (existing variants against the new test) should be run. Drafted as optional and cuttable.
7. The issued names, the sent time, and the removal of the "[PROPOSED]" line in RULED.
8. Floors as given: 6 GiB on Laptop-DEV (27 available now) and 8 GiB on /private/tmp.

## UNCHECKED
- That Y-P compiles (child-module access to the private `removed_keys` is reasoned).
- That Y-2 survives, and that a three-removal fixture builds as the AFTER-BLIND sketches. Both are reasoned from X-9's survival [V:102] and the new test's two removals.
- Every figure marked NOT measured in AFTER-BLIND section 5: suite 356, list 272, red 122/4/265, the dependants and the daemon, tree B.
- The lane's helpers and the bodies of its logs beyond the `grep` lines.
- Whether the daemon test socket paths under `/private/tmp/qrn2-7c16ef9/tools/tmp/` stay within 103 bytes. The prefix is 25 bytes, the same length as the KNOWN-TOOLS-2 `Q`, but this is not computed.
- No second reader has seen either candidate.
