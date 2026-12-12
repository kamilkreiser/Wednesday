# APP-NOTES ADDENDUM-3: drafter notes (FINAL; first `date` 2026-12-12 14:01:27 AEDT, last 14:19:32 AEDT)

Order drafted: `2026-12-12_coagent_APP-NOTES_ADDENDUM-3_fix-round-after-no-go_DRAFT.md` (this folder). `<HH:MM>` occurs once (line 1) [RAN 14:19:32, Python count]. The other `<…>` tokens are the order's own named variables (`<an3>`, `<wt>`, `<m>`, `<L_w>`, `<L_e>`, …), defined in it, as the model does.

## What I read whole
- The verdict `REV/gate_APP_NOTES_verdict.md` (628 lines, 78 064 bytes, sha256 b5a55240…).
- The lane's brief, ADDENDUM-1, ADDENDUM-2 and the ADDENDUM-2 Q1 decision note; STATUS_APP_NOTES.md (239 lines); the model ROSTER-NOTES ADDENDUM-3 (435 lines).
- At `H` (`git show`, read verbs only): `service/workfolder.rs`, `tests/sv_work_folder.rs`, `tests/sv_end_restart.rs`, `tests/sv_support/mod.rs` (1-540), `service/uninstall.rs`, `README.md`; and the ranges cited in the order of `service/mod.rs` (575-694, 740-775, 912-930, 1420-1534, 1815-1840), `plan.rs` (196-290), `plugin/checks.rs` (212-299), `service/daemon.rs` (15-69), `client.rs` (316-334), `plugin/mod.rs` (179-191), `as_client_has_six_commands.rs` (50-200 and its consts), `as_short_code_is_inert.rs` (230-325), `as_daemon_names_used.rs` (20-70), `as_scan/mod.rs` (81-95), `ln_mac_names.rs` (600-654), `ln_no_skip_option.rs` (1-80), `ln_mac_start_standin.rs` (240-262), `pk_identifier_one_place.rs` (40-110), `crates/coagent-ipc/src/endpoint.rs` (130-146), `scripts/env.sh`, `sv_uninstall_data.rs` (195-254), BACKLOG's last 26 lines.
- Evidence `<ev>`: `mut_diffs.txt` whole, `s_zz_qa_end.rs` whole (a QA file: the order copies nothing of it; its `stranger`/`move_owner_off` are copies of the lane's own helpers), `m_pe.log`, `m_y3p.log`, `m_y3.log`, `m_y2.log` by grep (`^QA`, `test result`, `panicked`).

## What I ran (read verbs and Python over `git show` output in /private/tmp/apn3-drafter; nothing in the repository)
- 14:01:56 STOP labels in the lane's orders: highest numbered Q4 (brief), plus Q-DISK and `Q<n>`; none raised in STATUS. New labels Q5-Q8.
- 14:02:07-14:02:10 `ls-remote`: `main` = `M`, `app-notes` = `H`; `H` is a commit in the clone; `<wt>` HEAD = `H`.
- 14:10:28 and 14:14:00: disk 32 GiB (Laptop-DEV) and 89 GiB (/private/tmp); load 6.23, then 5.21; `heavy_runs.sh` printed 2; `an3-` folders 0, control `an-` 1.
- 14:11:43 / 14:12:02 `measure.py`: H's blobs re-made by `sha1("blob n\0"+bytes)` (control: two equal git's ids); every anchor count (old 1, new 0, doubled control 2); the after-edit line counts, bytes and blobs of the seven files; `L_w` = 102, `L_e` = 454 (pre-fmt); BM-1 at line 172 (173 after the words), BM-3 at 1505; `if !self.found(st, s) {` alone counts 3 (so the three-line block is the anchor); no added line over 100 characters but `uninstall.rs:86` (a string, 321; it was 223 at `H` and rustfmt leaves it [DR]); the four words 0 in all added text (control fires); the product scans' tokens 0 in the new src words (control: the back-quoted `cd` counts 1).
- 14:13:31 `opcodes.py` (difflib, control fires): each file's change is the replace or insert the order names, nothing else.
- 14:18:58 and 14:19:32 `roundtrip.py`: all 20 blocks of the order, taken by the order's own block rule, equal the measured edit texts (the README lines equal `H`'s line 81/87 and the edited ones).
- Repository grep at `H` for every old sentence (between 14:02:10 and 14:10:28): each quoted only in its own place; `nothing would be removed` also in `docs/AUDIT.md:450` (another sentence). No test, pin or byte proof holds any of them.

## Things in the parts of the verdict Friday has not read that bear on the order
1. Section (D) graded the three test `remove_file` lines Minor by the check's ADDENDUM-1 row 3 [V:156-162]: the coordinator's word (a) answers it.
2. (T1): 75 lines / 185 passed at `H` by the README block [V:219], 84 / 194 / 269 red controls under `--nocapture`; counting rule [V:226]. The order's expected 75 / 186 rests on it.
3. The check's mutant texts are in `<ev>/mut_diffs.txt` (`y2` = BM-1 with `let _ = checks::forbidden;`, `y3` = BM-3 with `let _ = self.found(st, s);`); they compiled [V:390, V:399-400]. The order uses them verbatim.
4. The line of the new `e` test rests on the check's own probe runs: at `H` the line was `RunningOutsideUnchecked`, End Ok, nothing held, Quit `Exit` (`m_pe.log`); under BM-3 `SessionOff` (`m_y3p.log`). The probe started the stranger a second time on the same folder after `move_owner_off`; it answered.
5. Cell F row `named-claude` [V:379] measured `<ord>/.claude/w` = Claude at `H`; `lf2` the mutant accepted it [V:545].
6. C5 [V:581]: plain clippy never prints `Checking coagent-app`; the order makes `exit=0` the proof.
7. (W) #12 [V:481]: the `echo` case measured (exit 1, empty stderr); the `cd` case read only. #32 [V:501]: diag9.
8. (W) Notes 25, 29, 39 [V:494, :498, :508] are Notes too: put into the BACKLOG entry ((9), (4), (2)).
9. The check's own `STOP Q8` label [V:16] is unrelated to the lane's new Q8 (said in the order).
10. `Q` = `/private/tmp/qapn-6c2db79` holds 15 GiB [V:628] and is still there [RAN `ls -d`]: disk.

## Where a ruling could not be built exactly as written (said, not improved)
- R2 (4): "a second sentence for condition (i)" was chosen (changes no signature; naming the folder would change `UninstallError`, a `Copy` enum compared by tests). As built, the first sentence stays byte for byte and still reads flat ("it is in Library/…") in mode (i); the second sentence says "instead". Question 1.
- R7: a new check red at `T` cannot be "a correction written in STATUS": mending it means changing an assertion, which the fix rule forbids. The order makes it `STOP Q7` after one re-run (and keeps the [DR*] print and the counts as corrections). Question 2.
- R6 "a tools folder path short enough for the daemon test sockets": the sockets of these tests live under `COAGENT_TEST_SCRATCH` (`<data>/ipc/daemon.sock`), not under the tools folder; the order states the README's 32-byte bound for the scratch and says the tools path does not matter.

## QUESTIONS FOR FRIDAY (each with my recommendation)
1. (w2) Keep the Data words as drafted (first sentence unchanged + "If COAGENT_APP_DATA_DIR names a data folder elsewhere, the folder kept is instead the one that holds that data folder"), or put the condition into the first sentence ("unless …")? Recommend: as drafted (literal to R2; the brief fixed the first sentence's words).
2. A new check red at `T` (the `clean` copy): `STOP Q7` after one re-run, as drafted, rather than a STATUS correction? Recommend: STOP Q7 (a fix would change an assertion).
3. The `e` test's assertion on what the stranger was sent (non-empty, each `status`) is unmeasured; keep it in? Recommend: keep (it is the verdict's "nothing sent to it but the status request" [V:550]); a red there is a real question for you.
4. Root programs built once (from the `clean` copy) and reused by the three copies, instead of one root build per copy? Recommend: yes (no root crate changes; Scope proves it).
5. Departure 5: no `--nocapture` whole run and no licence loop this round. Recommend: accept (no Cargo file changes; the README block is the check's own measure).
6. BACKLOG: ONE entry listing ten points (chosen) rather than one entry each. Recommend: one.
7. README:87's "(bash, the Mac's `/bin/sh`, takes functions from it)": ADDENDUM-1 2.0 says `/bin/sh` may point to dash or zsh through `/private/var/select/sh`. Keep, or drop the parenthesis? Recommend: keep (true for this Mac, measured [V:289, V:294]).
8. The reason-1 words inserted verbatim make one sentence with three semicolon parts in `workfolder.rs`. Recommend: accept (Friday ruled "exactly as its fix in words gives them").
9. Two STOP labels share a number with the check's file (Q8). Recommend: keep (each STATUS file is its own).

## NOT ESTABLISHED
- Nothing of the order compiled, formatted, linted or run: the new Rust (75 lines of helper and test in `sv_end_restart.rs`, 7 lines in `sv_work_folder.rs`), its layout after `cargo fmt`, clippy's view of it.
- Whether `e` is green at `T` as written (the front that keeps the later commands differs from the check's probe, which renamed the stranger's socket into the name); what the stranger is sent after `end` (count).
- The panic columns (9 and 5) and messages under the mutants beyond the `Debug` forms read in the code.
- `.CLAUDE` folding to `.claude` (read in `fold`, not run).
- That `cargo fmt -p coagent-app` touches no other file; that `cargo fmt --all` would format path dependencies.
- The lane's own Claude-settings checksum and names-scan commands (the order points at its STATUS for them).
- Whether `main` moves before the seat starts (it does not matter to this round).

## NOT READ
- The lane's earlier drafts, second-reader findings, READ-ONCE copy; the QA check brief, AFTER-BLIND, the check's drafter notes and second-reader findings; the check's ADDENDUM-1 (answer to Q8) itself (only the verdict's account of it).
- `<ev>` beyond the files named above (not `diag9.txt`, `celll.txt`, the probe scripts other than `s_zz_qa_end.rs`, the T1 logs).
- `launch/mod.rs`, `service/state.rs`, `service/session.rs` at `H` beyond the verdict's account; `ln_mac_names.rs` before line 600; `sv_uninstall_data.rs` outside 195-254; `sv_support/mod.rs` after 540.

## Slips of mine
- One Python step was fed by a shell heredoc (the edits' two line changes, 14:11-14:12), against the shell rules; its result was re-measured by `measure.py` and `roundtrip.py` afterwards.
- Two commands were refused by hooks and re-issued: one held a `cd`; one held `git worktree list` (a write verb by the hook's list); neither wrote anything.
- A `git show "$H:apps…"` lost its revision to zsh's `:a` modifier once (an empty file); every dump was then re-made with `${H}` and compared byte-equal with `git show` (`cmp`, all 10 "same").
