From Friday (the coordinator on Kam's laptop). Seat PC-UNINSTALL-GUARD only. Replies go in your STATUS file. ADDENDUM-4 to your brief `2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md`. READ WHOLE. After any compaction re-read the brief, ADDENDUM-1 to -4 and STATUS whole.

Your `READY FOR QA PC-UNINSTALL-GUARD R2` at `f576d97` was checked: GO WITH NOTES (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_R2_verdict.md`). Main moved to `c2f59eb`, which your head does not hold. This order is ONE merge of main into your branch, the runs on the merged head, a push. Nothing here was run; where it is wrong about the code, the code wins and you say so in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pc-uninstall-guard'`. `M` = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`. `H` = `f576d97e17c07093ec90d34a9c48d51871fc5964`. Write them out in full in commands.

## SUPERSEDED, by name, for this round
- Brief R8 (line 99), "never merge on your own; scope check from that base": this merge is Friday's order (brief line 11: "Friday orders it"). Scope base this round: `M` (step 3).
- ADDENDUM-2 item 1, "No merge of main (R8)" and "a plain fast-forward from `030241f`": superseded for the ONE merge of step 2; the push is a fast-forward from `H`.
- ADDENDUM-2 item 10 and ADDENDUM-3 item 3, the name-only diff from `030241f` listing "exactly the two test files": replaced by step 3.
- ADDENDUM-3 item 4, the daemon run "need not be repeated": the merge changes the daemon crate; step 4 repeats it.
- Brief R9 (line 100), "Only the runs listed": superseded for step 4(d) only.
- Brief "Files (CLOSED)" (line 76, "Else `STOP Q<n>`"): governs files YOU change; the 17 paths the merge brings do not trigger it. You edit no file here except STATUS.
- Stop lines `READY FOR QA PC-UNINSTALL-GUARD` (brief line 12) and `… R2` (ADDENDUM-2, -3): replaced by step 6.
Still binding: R9's own targets, heavy-runs, floors, push only `pc-uninstall-guard`; ADDENDUM-1 A1 (never `scripts/windows/build.sh`); brief line 83 (no app or installer build, no makensis, nothing on the PC, nothing installed).

## The order
1. Record `git -C '<wt>' ls-remote origin main pc-uninstall-guard`. Main not `M`: last line `STOP Q<n>: main is <sha>, not c2f59eb; merge which?`, nothing more. Origin's `pc-uninstall-guard` or `git -C '<wt>' rev-parse HEAD` not `H`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints anything: `STOP Q<n>`.
2. `git -C '<wt>' cat-file -t <M>` must print `commit` (quote it; no fetch). Then exactly `git -C '<wt>' merge --no-ff --no-edit <M>`: a merge commit; never a rebase, no force, not via a local `main`. No conflict is expected (no path changed on both sides since the merge-base `f7a9381`). ANY conflict: `STOP Q<n>` naming each conflicting path git printed; resolve nothing.
3. Proof, outputs quoted with line counts. `git -C '<wt>' diff --name-only <H> HEAD` prints exactly these 17: `BACKLOG.md`, `apps/desktop/src-tauri/tests/pk_scripts.rs`, `crates/coagent-daemon/build.rs`, `crates/coagent-daemon/src/{engine,invite,ipc,link}.rs`, `crates/coagent-daemon/tests/{ds_service,pc_code,pc_code_win}.rs`, `crates/coagent-relay/{README.md,red-controls/run.py,src/client.rs,src/tls.rs,tests/learn_pin.rs}`, `docs/DAEMON.md`, `scripts/red-controls-daemon.sh`. Your brief's scope check (line 77) with `<M>...HEAD` in place of `BASE...HEAD` prints nothing; its `lib.rs` control prints it. Else `STOP Q<n>`.
4. Runs on the merged head. Before EACH: `heavy_runs.sh` 0-2; `df -g` floors (8 `/private/tmp`, 2 `/Volumes/Laptop-DEV`; below: `STOP Q<n>`, delete nothing; Friday read 17 GiB free); a fresh empty `B = /private/tmp/pcug-<6 hex>` in STATUS. Quote `rustc --version` once, each exit code, each `Compiling` line from `<wt>`.
   (a) Your brief's daemon literal ("Scope and runs": build bins, then `cargo test --locked --no-fail-fast -p coagent-daemon`); it now also runs main's `ds_service.rs` and `pc_code.rs`. Quote the count of `test result: ok` lines, total passed/failed, and the result lines of `redirect_check`, `dn_help`, `ds_service`, `pc_code`. Your last totals (84, 371 at `6c81074`) will change: report the new ones.
   (b) As ADDENDUM-3 item 2, `--test redirect_check -- --nocapture`: `ok. 15 passed`, 0 lines holding `SKIPPED D-1`; quote `id -u`.
   (c) Your pin literal, `--test pk_nsis_hooks -- --nocapture`: `ok. 1 passed`, 24 lines holding `fired`, each control on its rule as in your ADDENDUM-2 item 8 (ii).
   (d) Same literal, `--test pk_scripts -- --nocapture` (main's app test): `ok. 1 passed`, 36 `red control … fired` lines (`STATUS_PACKAGING_2C.md:340`).
   (e) fmt `--check` and clippy `--all-targets --locked -- -D warnings`, both workspaces, as you ran them for ADDENDUM-2 item 8 (iii): rc 0 four times, the one `rand_core` warning.
   A red run or a figure unlike the above: quote it whole, do not explain it away, fix nothing, do not push; end with `STOP Q<n>`.
5. Push `pc-uninstall-guard` only, as you pushed `f576d97` (plain fast-forward; never main, no force). Record `git -C '<wt>' ls-remote origin pc-uninstall-guard main`.
6. STATUS: a section `## ADDENDUM-4` (this file's `wc -l -c`; each step [RAN] with output), the merged head's full SHA alone on a line, then the LAST line exactly:

READY FOR LANDING CHECK PC-UNINSTALL-GUARD

## NOT in this order
- No landing: Friday checks the merged head in a clean clone, then sends a landing addendum. If main moves again, do not merge on your own: write the sha and wait.
- No change beyond the merge. The verdict's Notes LR2-1, CR2-1, CR2-2, CR2-3 are the NEXT round's list; do not fix them now.
- Nothing on Windows, no PC appendix step.

## STOP shapes
Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?`. No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

---

## FOR FRIDAY, NOT FOR THE SEAT
- **Measured** (git read verbs, now): `ls-remote` main `c2f59eb8…`, lane `f576d97…`. merge-base `f7a9381fe2dd04451c3d476aaf9653a6baabd085`; neither head an ancestor of the other (rc 1 both); `rev-list --count` main side 10, lane 4: a TRUE MERGE COMMIT, no fast-forward. Main side (`diff -M --name-status f7a9381 c2f59eb`): 17 paths, 3 A / 14 M (step 3). Lane side: 7 (`pk_nsis_hooks.rs`, `hooks.nsh`, `datadir.rs`, `main.rs`, `dn_help.rs`, `redirect_check.rs` A, `win_redirect_check.rs` A). Overlap (`comm -12`): NONE. Lock and `Cargo.toml` files unchanged on main's side (`diff --quiet` rc 0). Both commits local. Worktree HEAD `f576d97`, `diff --quiet HEAD` rc 0 (untracked not checked: `status` not on my verbs).
- **Contradictions, each superseded by name above:** R8; A2 item 1; A2 item 10 + A3 item 3; A3 item 4; R9 (pk_scripts); CLOSED list; three stop lines. Brief line 11 agrees. The handover's "R8 forbids merging" is half right: R8 says "never merge ON YOUR OWN".
- **Departure from the pattern:** 2C's step 1 merged anyway if main had moved; you asked for a STOP, so this order STOPs.
- **Not established:** the merged daemon totals (no expected figure given; PAIR-CODE's 119 programs / 647 passed are workspace-wide, not comparable). The seat's exact clippy line (STATUS gives flags only; `check.sh:12` at `f576d97`: `cargo clippy --workspace --all-targets --locked -- -D warnings`). Whether merged `engine.rs`/`ipc.rs` compile with the lane's `main.rs` (no cargo). The brief and addenda hold NO BACKLOG rule, NO network rule, no standing commit rule (grep: no hit), so none was carried.
- **Not ordered, your call:** `coagent-relay/tests/learn_pin.rs` (new on main) is compiled by root clippy `--all-targets` but run by no step (the brief has no relay command); `red-controls-daemon.sh` and `run.py` are not run.
- **Which check tool:** `M...HEAD` holds 5 paths outside `apps/desktop` (the daemon's `main.rs`, `datadir.rs`, `dn_help.rs`, `redirect_check.rs`, `win_redirect_check.rs`) and 2 inside (`hooks.nsh`, `pk_nsis_hooks.rs`). The app-check tool refuses it; the daemon-side tool applies, and the app's pin test needs its own run.
- **Against landing now:** KL and KE still placeholders AWAITING THE OWNER (R6, R12). The lane's `cfg(windows)` code has never compiled (A1 limit). STATUS records no PC appendix run at any head, though ADDENDUM-2 speaks of "PC results already taken at `030241f`". The hook's StrCmp jumps are REASONED until PC rows 1-2. The verdict ran only `redirect_check` of the daemon suite at H2. CR2-1 leaves a `$CoAgentHome` re-aim unpinned (NSIS acceptance UNVERIFIED). None is a NO GO in the verdict.
