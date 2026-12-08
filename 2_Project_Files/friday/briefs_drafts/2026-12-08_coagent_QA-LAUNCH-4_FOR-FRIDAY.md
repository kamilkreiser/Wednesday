QA-LAUNCH-4 drafter notes for Friday (drafts beside this file: `…_QA-LAUNCH-4_check_brief_DRAFT.md`, `…_QA-LAUNCH-4_AFTER-BLIND_DRAFT.md`).

READ whole: QA-LAUNCH-3 brief + AFTER-BLIND; gate_LAUNCH_3_verdict.md; ADDENDUM-6 order, its second-reader findings and drafter notes. QA-LAUNCH-2 brief: sections 3, 7, 8 and the cell headings only (lines 39-51, 149-160, grep of headings).
READ at H0 = 2f27833 (git show/ls-tree/grep only): words.rs whole; mod.rs 1-40, 100-240, 392-520, 690-783; plan.rs 1-30, 200-262, 300-345; service/state.rs 60-100; ln_mac_start_standin.rs 1-50; ls-tree of launch/ and the three test files; git grep for `words::`/`TRUST_TEXT`. `<ev3>`: scripts listing, line counts, cg.sh/T.sh/M.sh/setup1.sh/readme_run.sh/silent.py/fake-open whole, qa_ln_run.rs 1-40 + grep, rows listing, b1 result.json keys. `/private/tmp/ql3-2f27833` EXISTS today (ls -d only; not entered).
NOT read: ln_check_states.rs at H0 (the order's row placement taken from the second reader); gen_rows.py, drive.py, plcmp.py, acmp.py, mx.py, nscan3.py bodies; qa_ln_run.rs beyond line 40; find_mac.rs; plugin/launch.rs; QA-LAUNCH-2 brief cells (N), (W) in full (only their heading lines); the lane STATUS; the ADDENDUM-1..5 orders. Ran nothing; built nothing.

PLACEHOLDERS (brief): `{{HEAD}}`, `{{MAIN}}`, `{{READ_TIME}}` (used twice: the Fixed line and RULED's header), `{{CHECK_FOLDER}}`. AFTER-BLIND: `{{MAIN}}` once (section 2, third bullet). Final file names drop `_DRAFT`; the brief's line 1 already points at `…_QA-LAUNCH-4_AFTER-BLIND.md`.

KEPT FROM THE MODEL WITHOUT VERIFYING
- Every `<b2>` reference (section 3 bullets, cell (H)'s filter, cell (N), the nineteen words of (W), section 7 parts, section 8 Forbidden/STOP/When done) is carried as QA-LAUNCH-3 used it; I read only their headings and section 3/7/8 text.
- "57 / 86 / 0" at H: from [V3] at H0 and the order's "no #[test] added"; not checked against any H log (none exists).
- The count-compare command over `<ev3>/logs/T_test.log` vs the new log: shape from ADDENDUM-6 PART D, never run on these two logs (marked UNRUN).
- That `gen_rows.py` can make row `e1` under new names `ge1o`/`ge1n`, and that `qa_ln_run.rs` compiles at H0 and H unchanged: not read; the brief lets the seat change "what a row needs".
- That carried row `b2`'s Program line is `PROGRAM_NOT_RUNNING_TEXT` (the brief's (P) example of a line that already ends in `.`): NOT verified; b2 is "no daemon", whose line may come from main's `Line` instead. See Q4.
- "the old check saw `/bin/sh` = bash"; the 30-path figure for M..H; LaunchAgents record method: from [V3].

QUESTIONS (numbered, each with my recommendation)
Q1. README block: G4 (T) does not list it; I dropped it entirely (RULED 6) rather than run it minus the deny loop. Rec: keep dropped; [V3] stands for it.
Q2. G3's "ONE generated-file comparison": I chose ONE row, `e1` (E1 environment, exercises MAC_REMOVE). A refusal row (`x2`) would also prove the refusal path unchanged. Rec: keep e1 only (G3 says one); or allow "e1 and x2 in one comparison run" if you want the refusal path too.
Q3. (G) builds the harness a second time at H0 (`Q/ox`, `Q/tox`): about one extra cold build inside 60 min. Rec: accept; the alternative (comparing with [V3]'s H0 records) mixes two machines' runs and a different Q.
Q4. (P) "a line that has one is unchanged": no carried row is proven to show a Program line ending in `.`. Rec: let the seat name which row shows it after reading at H; if none, the lane's own second assertion (MS-3) is the proof, said in the verdict.
Q5. MS-4 left to the seat, with a warning that dropping `!`/`?` would survive (no source line ends in them). Rec: keep; or fix MS-4 as "`TRUST_TEXT`'s value restored to the H0 sentence" (sure red) if you want no seat choice.
Q6. G7 vs `cg.sh`: its child `bash -c 'cd "$0" …'` (cg.sh:7) is a cd in a child process. I ruled it allowed alongside the subshell form (RULED 7). Rec: confirm, else the seat must rewrite cg.sh.
Q7. `{{MAIN}}`: if main moved since 3266ab9, the 30-path figure and (P)'s use of main's `Line` texts change. Rec: re-read ls-remote; if main moved, tell me and I add one line.

IMPOSSIBLE OR STRAINED IN G1-G7: nothing impossible. G3's "renders at both heads" costs a second harness build (Q3). G4 (P)'s "one that has one is unchanged" has no proven carried row (Q4). Second reader's "three Line texts end in ." is two by my count (state.rs:93-94); corrected in the AFTER-BLIND.
