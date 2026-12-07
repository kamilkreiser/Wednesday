FOR FRIDAY: the QA-PAIR-RESTART check pair, drafter's notes. 2026-12-07. Not for the check seat.

Files: `…/briefs_drafts/2026-12-07_coagent_QA-PAIR-RESTART_check_brief_DRAFT.md` (the brief), `…_QA-PAIR-RESTART_AFTER-BLIND_DRAFT.md` (opened after the blind list). The drafter read with git read verbs only; nothing built or run. The lane branch `pair-restart` was NOT on origin at drafting (`git ls-remote origin pair-restart main` printed main `c2f59eb8…` only, at both reads); the drafter read the LOCAL branch, at `992b574`, then at `7d5bd12` (ADDENDUM-1's wording fix).

## 1. Choices where two shapes were possible
1. **Network.** (a) as the 2B form: one `cargo fetch --locked` to crates.io; (b) 127.0.0.1 only, with `<proj>/tools/cargo/registry` copied into `Q` and every cargo run offline. PICK (b), because your order says 127.0.0.1 only. The one `ls-remote origin` of the facts step is kept as the only exception (the head must be read from origin). Risk: if the registry lacks a crate the Cargo.lock needs, the offline build fails: that is a STOP, not a fetch.
2. **Where the code comes from.** (a) `git fetch origin pair-restart` (network); (b) `git clone '<repo>'` (local; the worktree shares that repo's objects) then checkout `<HEAD>`. PICK (b): no network, and the ls-remote proves origin has the same sha.
3. **Suite runs.** (a) whole daemon suite twice, as the lane; (b) once at the head, mutants on the named binary only. PICK (b): the time limit; the lane's two runs are checked against its own log.
4. **Mutant cap.** (a) six, as the form; (b) ten. PICK (b): the lane has more new guards (D2's five refusals, D3's write and its failure path, D4, D5's clamp, D6's expiry, the clock-0 rule).
5. **Evidence folder.** (a) as the form, `<rev>/gate_pair_restart_tests/` with MANIFEST.sha256; (b) logs stay in `Q` only. PICK (b): your order lets the check write only `Q`, its STATUS and the verdict. Cost: `/private/tmp` can be cleared; the verdict must quote what it rests on. Rule (a) if you want the logs kept.
6. **Verdict words.** Your order gives a binary last line; the form gives `GO / GO WITH NOTES / NO GO`. PICK both: the verdict file's line 1 has three words; STATUS's last line maps GO WITH NOTES to `VERDICT GO PAIR-RESTART`.
7. **Time limit.** (a) as the form: one hour aim after the blind part, two hours hard; (b) longer, for ten mutants each a fresh build. PICK (a), as you ordered; what is left goes to NOT CHECKED.
8. **NO GO list.** Kept the form's shape; added A-6 (code material on disk or in a log) and A-7 (a frame after a failed write), the lane's own two promises. These name the lane's invariants, not where a fault is.
9. **The ORDER section.** (a) restate the lane's rows; (b) one-line index of D1-D8 and the rest, the check reading R2 whole. PICK (b) to fit 10 KB. The index says nothing about whether the lane did them.
10. **Blind-part reading list.** The check MAY read the lane brief R2 and every `PAIR-RESTART_ADDENDUM*` (orders; ADDENDUM-1 tells it Q-A is ruled), and NOT any other `*PAIR-RESTART*` file in `<bd>` (the two reads, the drafts, FOR-FRIDAY). The glob also bars the check's own AFTER-BLIND by name, and read literally its own `QA-PAIR-RESTART_ADDENDUM*` answers during the blind part; those are named at its prompt, so the bar can be read as overridden, but a ruling line in the brief's RULED section would close it.
11. **One fact in the brief that points near a reading.** Section 3 says copies sit one level below `Q` because unit tests write under their crate's `../../../tools` (BASE `store.rs:678`). It is a containment rule; it also sits close to AFTER-BLIND R-7. Cut it if you judge it a hint; then the store unit tests write outside `Q` if a copy is placed deeper.

## 2. Slots left
- `<HEAD>`: every occurrence in both files (brief sections 0, 1, 3, 4, 6; AFTER-BLIND line 3 and §1). Fill by program from `git ls-remote origin pair-restart` at the seat's READY line; at drafting the local head was `7d5bd12` and not on origin.
- File names: the brief points to `<bd>/2026-12-07_coagent_QA-PAIR-RESTART_AFTER-BLIND.md` (no `_DRAFT`): rename on ruling, and drop "DRAFT" from both first lines.
- `## RULED BY THE COORDINATOR` (brief, empty, process only) and `## RULED BY THE COORDINATOR ON SUBSTANCE` (AFTER-BLIND, empty): six numbered points in AFTER-BLIND "FOR FRIDAY TO RULE" await you.
- The check fills `<6 hex>` / `<hex>`, `<n>`, `<copy>`.

## 3. Claims in the drafts NOT read at source
- That `MbOut::Burn` puts nothing on the wire that the impostor logs as `got <kind>` (AFTER-BLIND R-1): not read.
- That `restore` leaves an ended session ended, so `session_active()` is false after the restart (AFTER-BLIND §3): not traced past `engine.rs:528`.
- That the copied registry covers the workspace's Cargo.lock offline; that the `rustup` symlink needs no write: not checked.
- 46 KB for the longest valid file: the drafter's arithmetic only.
- That the three lane mutants ran at once in one worktree: inferred from folder mtimes 17:27:35, 17:27:50, 17:28:13, not seen.
- That the card id in C-43's heading is the card's id: the seat's text, not checked against the board.
- Every command literal in the brief is UNRUN (clone, checkout, env -i line, cargo lines). The scope grep and its control, and the old-words grep, the drafter DID run on the local branch with read verbs: the filter printed nothing, the control printed `datadir.rs`, and the old-words grep printed BACKLOG.md:2070, :2073, :2117, :2137 and the two outside hits, as the order expects.
- What `heavy_runs.sh` prints: not read.

## 4. Faults to send to the seat NOW as an addendum (each unverified by Friday)
1. **Row 8's no-frame assertion was never shown red.** `pc_code.rs:1391-1396` sits after `:1387` (`st["error"] == NOT_SAVED`), and the STATUS's BASE red quotes `:1387`. Order: one mutant that turns `:1394` red while `:1387` passes (e.g. the abort at `engine.rs:2616` sent with a frame, or the write after `handle`), quoted in STATUS. Unverified by Friday.
2. **A false STATUS claim.** STATUS line 48: the file-naming refusal line is "asserted in … the row 8 test". The row 8 restart (`pc_code.rs:1405-1411`) asserts the exit code only. Order: correct the line, or add the stderr assertion there (pc_code.rs is in scope). Unverified by Friday.
3. **A Q-A site missing.** D8 names "row 8's restart"; the 13 sites at STATUS line 46 omit `pc_code.rs:1405-1411`, which carries no `Q-A` mark. Order: mark it and list it. Unverified by Friday.
4. **A sentence wider than the code.** `docs/DAEMON.md:321` "once the fault is gone and the daemon has been started again, that code is not on record and runs": `save_dead_codes` (`engine.rs:2508-2521`) writes every live entry, so any later successful write in that run of the daemon puts the code on record. Order: say so in that sentence. Unverified by Friday.
5. **STATUS times not from a clock.** STATUS labels 17:55, 18:15, 18:35, 18:40, 18:50; git commit times 17:27:24, 17:29:54, 17:37:52; your ADDENDUM-1 file 17:37:06. Order: every time from `date`; mark which past entries were not. Unverified by Friday.
6. **Mutants in one worktree.** If the three mutants ran at once in the worktree, re-run each alone, in its own copy, and say so. Unverified by Friday.
7. **Row 14's evidence.** CODE_REFUSED is the reply to ANY failed mailbox join (`engine.rs:2004-2010`). Order: quote in STATUS the PC's `mailbox join failed: …` line from the row-14 run after the restart. Unverified by Friday.

## 5. Faults in your own orders (not the seat's)
- ADDENDUM-1 item 2 keeps the `Q-A` marks in committed files; its line 12 says "Name no card or question id in anything you commit". `Q-A` is a question id. The seat followed item 2. Settle which binds, before the check grades it (AFTER-BLIND point 6).
- The lane brief's write list (line 63) names `<coagent>/tools/tmp/m1-daemon` but not `<coagent>/worktrees/tools/tmp/m1-daemon`, where the store unit tests write from a worktree (pattern already at BASE `store.rs:678`). A retroactive grant closes it; no `dc-` entry is left there (`ls`, count 0).
