# QA-OWNER-PIPE-D: drafter notes (in-session drafters for Friday (the laptop coordinator), 2026-12-12; replies and wraps go to friday-laptop-agent@agentmail.to)

## DONE / STILL TO WRITE (finisher, 15:13)
- DONE: check brief DRAFT judged whole and corrected (299 lines); AFTER-BLIND DRAFT written (154 lines); these notes.
- STILL TO DO (not mine): a second reader of the pair; Friday's rulings on Q-1 to Q-6 written into the AFTER-BLIND's section 9 and the brief's RULED 3 / 6; the issue tokens filled (`<HH:MM>` in both line 1s, `@@LSREMOTE-LINE@@` in the brief's Fixed line); the FINAL copies.
- NOTHING HEAVY RUN: no cargo build or test, no daemon, no project script, no clone, no write verb in the project repo. Every mutant, red, probe and timing in the pair is [DR], marked so.

## Facts re-read by the first drafter (date read 14:46:20 AEDT)
- `git -C '<repo>/2_Project_Files' ls-remote origin main owner-pipe-d`:
  `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac refs/heads/main`, `8d69cc56b508396fa2e39b3051f38b84a50726ca refs/heads/owner-pipe-d`. Matches Friday's 14:45 read. (STALE since 14:48:48: see below.)
- STATUS_OWNER_PIPE_D.md: 154 lines (wc -l), 19484 bytes.
- Worktree: `ls -d '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/owner-pipe-d'` exists; its `rev-parse HEAD` = 8d69cc56b508396fa2e39b3051f38b84a50726ca.
- `git worktree list` was REFUSED by Friday's hook (it classes `worktree` as a write verb outside FRIDAY). Not needed: the ls hit.
- merge-base(main, head) = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac (main is an ancestor; head is 3 commits on main).
- Commits main..head: 874ff0c, 5c4377c, 8d69cc5. 16 files, 2443 insertions, 0 deletions.

## What the finisher read whole
- The check brief DRAFT (289 lines as found, 74 584 bytes): whole. Every section its cross-references name exists (0, 1, 2, 3, 4, 4a, 5, 6, 7, RULED 1-7); no sentence cut; the last section is RULED 7, complete. The "(G) merge readiness" text the brief's last lines were feared to end in is RULED 7, whole.
- The lane brief `<lb>` (296 lines), `<a1>` (27), `<a2>` (9); the lane's STATUS `<ls>` (154); `owner.rs` at `H` (1004 lines); `op_hello.rs`, `op_frames.rs`, `op_watch.rs`, `op_stall.rs`, `op_off.rs`, `op_source_rules.rs`, `op_support/mod.rs` at `H`; the `main.rs`, `lib.rs`, `build.rs`, red-script, docs and BACKLOG hunks of `git diff B H`; the 8d69cc5 diff and the three messages; `scripts/env.sh`; the lane's `final.sh` and `athead.sh`.
- The form model QA-ROSTER-NOTES-3 AFTER-BLIND FINAL whole; its check brief FINAL lines 1-3 and 212-221 (verdict table), its slot rule line.
- NOT read: `op_windows_refusal.rs`; `engine.rs`; the lane's log bodies; `<lsw>/peer`, `draft`, `mut`, `reds`, `target*`.

## Finisher's runs (outputs beside each; scratch `/private/tmp/qod-7c3e`, unused before: `^qod-7c3e` 0, `^qo` 0, control `^q` 21 at 15:00:01)
- 14:59:08-14:59:10 `date; git -C R ls-remote origin refs/heads/main refs/heads/owner-pipe-d; date` -> `main` 7034b233cfd781eec5802c97550e67fd95d0bacb, `owner-pipe-d` 8d69cc56…
- `git log --format='%H %P %ad %cd' --date=iso B..H`: three commits, one parent each (12:06:24, 12:06:24, 12:27:25). `git log --merges --oneline B..H | wc -l`: 0. `git diff --numstat B H`: 16 paths (list in AFTER-BLIND section 0).
- `/usr/bin/grep -l -e '/private/tmp/qop' <bd>/*.md`: only this brief DRAFT; control `/private/tmp/qn2`: 3 files.
- 15:04:09 one command: `qop` 0; `^q` 22; `<rev>` OWNER_PIPE 0, control gate_AUDIT_NOTES 4; STATUS_QA_OWNER_PIPE 0, control STATUS_QA_AUDIT_NOTES 2; `<ls>` 154 lines, stat 11:14:44 | 14:45:06; `printf %s /private/tmp/qop/tl | wc -c` 19, `…/tl/x` 21; `df -g`: `/System/Volumes/Data` 83 GiB available (91%), `/Volumes/Laptop-DEV` 31 (99%); `sysctl -n hw.ncpu vm.loadavg`: 12, `{ 4.20 4.48 4.89 }`.
- 15:04:28 `facts.py` (git read verbs + Python): cat-file commit for B, H, M; `rev-list`: B..H 3, H..B 0, B..M 7, M..B 0, M..H 3; Cargo.toml `autotests` 0 / `tokio` 3; 24 protected pairs read from `<lb>`'s block, 0 unequal at H (control reported); apps tree equal c7c8b601…; BACKLOG 462 494 -> 464 769 bytes prefix True (2446 -> 2457 lines), M0-OUTCOMES 51 760 -> 52 416 prefix True (460 -> 468), flipped-byte controls reported; ROWS (count, open, close, file lines) B (217, 21, 318, 358), H (226, 21, 328, 368), M (226, 21, 329, 369); main.rs 391/403/391, build.rs 457/511/503, DAEMON.md 1226/1296/1277 lines at B/H/M.
- 15:04:42 `join.py`: B..M 9 paths; shared with B..H: BACKLOG.md, build.rs, docs/DAEMON.md, red script (control found); hunk heads (AFTER-BLIND section 10); trees changed by M: coagent-daemon, Cargo.lock; main.rs places at H lines 116, 148, 204, 283 (run at 284); DAEMON.md at H `## 7a.` 866, `## 8.` 935, row 962; build.rs at M names SW but not OP.
- 15:06:57 `pg.py`: 42 `op_*` run folders left under `<tools>/tmp/pg/` (of 302 with TEST); five `op_stall` born 14:43:33-14:44:06; nine red-script OP folders 14:05:59-14:07:05.
- `stat` of `<lsw>` logs (AFTER-BLIND section 5).
- 15:07:41 `head -n 1 <rev>/gate_SCANNER_WIRE_verdict.md | cut -c1-80 | od -c`: `VERDICT: NO GO ` then the three-byte dash. `fleet/heavy_runs.sh` exists.
- 15:09:03 `anchors.py`: AB-0..AB-4 anchors each count 1 (doubled control 2), new texts 0; after-edit counts as in the AFTER-BLIND table; rule (c)'s six words 0 after AB-4 (planted control 1).
- 15:09:18 `tests.py`: 2443 added lines; 23 `#[test]` (control 2); 23 `fn op_` names.
- 15:12 `grep -n` in unix.rs at H (lock lines 149, 179, 194, 247, 261) and p1p_support (13); a sample socket path 55 bytes.
- UNRUN, heavy (the machine carries two checks): every cargo literal of the brief (TP, (S), (P), (L), (M), (F), (R), (G) step 3). Each stays "UNRUN" or "[DR]" in the pair.

## What the finisher changed in the brief (nothing sound rewritten)
- Line 1: Friday (the laptop coordinator) and the reply address; `<HH:MM>` and `@@LSREMOTE-LINE@@` kept as the model's FINAL has them.
- Every clock re-made by a command that printed it (14:59:08-10, 15:00, 15:04:09, 15:04:28, 15:07:41); the main-moved clock 14:48:48 marked "the coordinator's read, copied, not re-made"; `merge-base` facts re-made by `rev-list` (the word "merge" is not sent in this shell).
- `df`: `/private/tmp` lives on `/System/Volumes/Data` (83 GiB at 15:04:09, not 86); load figure replaced.
- The slot rule's heavy list aligned with the model's (adds `--no-run` builds, by-hand rows, probes, merged-tree runs).
- Section 6's verdict rule made a TABLE (one sentence per state; N1 to N8).
- Names: the check may `ls`/`stat` the lane's leftover run folders under `<tools>/tmp/pg/` and read their `TEST` lines after its blind list (the AFTER-BLIND's (E) evidence for the clean-vs-red stall runs).

## Questions for Friday (each with the recommended answer)
- **Q-1. N8 against your 14:39 standing grade.** The brief's RULED 6 and section 5 make a READY run marked NOT RUN or CONTRADICTED a NO GO (N8); the QA-ROSTER-NOTES-3 pair carries your 14:39 answer 1 as a standing grade: "a run the READY rests on that is CONTRADICTED is a Major too, not a NO GO". This lane's (b) clippy/fmt at the head and (e) clean stall runs have NO log (terminal only). Recommended: align RULED 6 with the standing grade (NOT RUN / CONTRADICTED READY run = Major, the check's own run stands in its place) and add R-6's rule: LOOSE when a disk trace of the same window bears it out at `H`.
- **Q-2. AB-4 (the clock put on the runtime through the held `Handle`) dodges rule (c)'s word list, which is `<lb>` Item 8 (c)'s own.** Recommended: rule it into RULED 3 (d) by name (a Major against the test, plus a finding against the coordinator for the word list), not N2: the lane built the rule as worded. Alternative: (c) NO GO, since `<lb>`'s foot calls rule (c) "part of this lane's main property".
- **Q-3. RULED 3 (c)'s branch list says "the two source rules" (copied from `<lb>` "FOR THE CHECK BRIEF"); Item 8 has three.** Recommended: read it as "the three source rules" for every edit but AB-4's word-list gap (Q-2).
- **Q-4. AB-1 (the second look's call) is the lane's own surviving M2 at the call site; the 8d69cc5 test pins only the pure function.** Recommended: RULED 3 (d), a Major (tests owed: a seam between the first look and the connect); not N2, because the branch list names "the confirm step's peer pid check", and the second look sits inside the ruled known limit (OP-12).
- **Q-5. AB-2 (write bound kept for the `hello` only) is on "the write bound" and the lane's stall test stalls the first frame only.** Recommended: keep RULED 3 (c): NO GO (N2) if it survives and the probe moves the closed line. This is the pair's most likely NO GO [DR].
- **Q-6. Ruled readings of the reader (AFTER-BLIND R-1):** `v`/`type` absent = `unknown frame`; an early ack with `seq` ≠ 1 = `frame out of order`; `proto` 0 after the key set. Recommended: rule all three as readings (a Note, never N3), and record against the coordinator that `<lb>` Item 1 left their places open.
- **Q-7. AB-3 (grace never re-armed).** Recommended: RULED 3 (d), a Major ("the watch's comparison" is the (dev, ino, type) test, not the grace).
- **Q-8. Mutant load.** Five AFTER-BLIND mutants (AB-0 a kill control) plus the check's own 2-3 = up to 8 builds from empty targets. Recommended: keep all five mandatory; RULED 1's cut order already lets the check cut its own third.
