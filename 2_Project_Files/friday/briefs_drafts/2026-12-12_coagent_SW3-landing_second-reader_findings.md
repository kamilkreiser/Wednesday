# Second reader's findings: SCANNER-WIRE landing order (ADDENDUM-3), 2026-12-12

Candidate read whole: `2026-12-12_coagent_SW3-landing_candidate_UNREAD-BY-FRIDAY.md` (262 lines). FINAL: `2026-12-12_coagent_SW3-landing_FINAL_UNREAD-BY-FRIDAY.md` (266 lines, 47 235 B).
Also read: the drafter's notes (56 lines); the verdict (272 lines, whole); the AFTER-BLIND :1-12 and :70-94; the RN2 second-reader findings (whole); the lane brief :100-225; STATUS_SCANNER_WIRE.md :262-361 (sha256 `4eb2206f…`, 361 lines, unchanged since the drafter's read); STATUS_RELAY_NOTES.md :450-470; RELAY-NOTES ADDENDUM-3 :113-142; `<ev>/M/M_diffs.txt`, `<ev>/M/mrun.sh`, `<ev>/S/t1.sh`, `<ev>/M/M_y1.log` (grep), `<ev>/T2/red.log` (grep). ADDENDUM-1 and ADDENDUM-2 were counted for STOP labels only, not read whole.
Repository, read verbs only (`ls-remote origin`, `cat-file`, `show`, `merge-base`, `rev-list`, `rev-parse`, `ls-tree`, `diff` between commits, `log`, `grep` of a commit, `config --get`). Nothing built, run or written in the project.

**Heads read:** `git ls-remote origin refs/heads/main refs/heads/scanner-wire` at Sat 12 Dec 2026 10:10:02 AEDT: main = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= N), scanner-wire = `a02ebe771486410f5ae92ca9618909863bc4e232` (= H). Both as expected.

Severity counts: **Major 4, Minor 7, Note 6** (17 findings).

## Findings (numbered; candidate line; severity; what the FINAL changed)

1. **Major. A re-run of `yt` would always be void, so its STOP would fire by construction** (candidate :191, :185, :200).
   - (p2) voids a log without the line `Compiling coagent-daemon … (/private/tmp/sw3-a02ebe/mut/yt/…)`. Void allows one more run, and Y4 orders a re-run of `run.sh yt` for a daemon-side panic.
   - `run.sh` hard-codes the target `mut/tyt`, so a second `yt` run reuses the built target and prints no `Compiling coagent-daemon` line. The re-run is void, and a second void is `STOP Q11`. The re-run rules for void and Y4 could therefore never pass.
   - FINAL 2c: the `Compiling` line is required on the FIRST `yt` run only. Every `yt` run must have all of its `Running` lines under `mut/tyt/` (the form the check's log shows, `M_y1.log:144,199`). `run.sh` is unchanged, so its hash is kept.

2. **Major. Step 5's two proofs contradict the step's own instructions** (candidate :225-:230).
   - (a) The step says "quote each line before and after" under the ADDENDUM-3 heading. That quote holds `a02ebe74`, so "`a02ebe74` then counts 0 in the file" is false once the quote is written.
   - (b) STATUS_before.md is copied at step 5, after the seat has already appended its ADDENDUM-3 section through steps 0 to 4. `diff` of STATUS_before.md "against STATUS's first 361 lines" therefore prints the whole appended section as removed lines, which is `STOP Q12` every time.
   - FINAL: the anchors are counted, and the edits made, in lines 1-361 only; the proof is a `diff` of `head -n 361` of both copies, giving exactly 5 hunks (`276c276`, `277c277`, `284c284`, `286c286`, `331c331`).

3. **Major (ruling 8). The date gate was a STOP, against Friday's ruling** (candidate :23 item (6)).
   - Friday ruled: no STOP on another date.
   - Re-read of the block: its three dates are the check's date ("Discovered: 2026-12-12" ×2, [V:5]) and the lane's run (2026-12-12 04:43-06:13, [S:326]). None is the date of the write. So the block, and `ecc02a56…`, hold on any day.
   - FINAL: (6) is removed as a STOP; another date is written in STATUS and the seat goes on. "What this order overtakes" names the departure from the brief's "dates … are the output of `date +%F`", for these three dates only.
   - 4b gains a proof of the block alone, `hash-object --no-filters block.bin` = `15de7de67767ef78089dbb752af2f498af3c2914` (computed), so the block's bytes are proven whatever the day. See question 1.

4. **Major. Some results had no row in the outcome tables** (candidate :192-:201, :236-:243).
   - (p1) not building (`bins exit` ≠ 0) had no row. FINAL: **G4**, `STOP Q11` with the first error.
   - (p2) had no catch-all. FINAL: **Y6**. The rows are reordered so that build (Y5), then survivor (Y3), are read before Y1.
   - Y2 is now "1 to 39 entries, all of Y1's form", so it does not overlap Y4.
   - Y4's single re-run is now read through the table again, and a second result other than Y1 is a STOP.
   - The K-table had no row for an exit ≠ 0 with no named failing test, a missing `exit=` line, a porcelain line after C1, or a failing doc-test or `bin`-target test that the `one` form cannot select. FINAL: K7, K6 extended, K4 extended (STOP, no re-run).
   - The K-table now says it is read after C1 AND after C2, and what "go on" means at each.
   - G3 now says "for each such test", with numbered logs.

5. **Minor. Wrong line** (candidate :47). `format!("{prefix}\n{shape}")` is at `tests/sw_scan.rs:263` at H, not :265 (read). FINAL corrected.

6. **Minor. The `12.69` search had no bound** (candidate :229).
   - "Every file of … `<822c69>`" names a folder that holds build targets (`t-head`, `t-diff-*`, `t-plant-*`). A recursive grep there is very long.
   - `<822c69>` was not defined in the candidate.
   - FINAL: `<822c69>` is defined, and the search covers only the top-level files of `<822c69>/out/` (41 files) plus `sw2-b0b047/logs/` (8 files).
   - My read at 10:2x: `12.69` 0 files, `19.45` 0 files; the control `27.59` is in `rr_wait.txt`. The outcome is the "in no kept file" form.

7. **Minor. (p2) did not say how to count the 40 entries.**
   - FINAL: count in the panic's message line only: occurrences of ` clean bytes: ` and of `(Share, T2)"`, plus a sorted list of the `<family> at the <form>, <at>` parts.
   - Each entry stops at the `;` because the T2 reason is `coagent asks: … (Share, T2); targets: …` (STATUS :218, read).

8. **Minor (ruling 4). The rows' sizes were not stated.**
   - `MAX_SCAN_BYTES` = 65 536 (`coagent-scanner/src/lib.rs:29` at H, read).
   - The largest row is 60 082 B ([DR]: `PrivateKey` is 80 B; 30 000 + 1 + 80 + 1 + 30 000). `start, 60000` is 60 081 B.
   - Every row is under the bound, so none tests the over-bound rule. FINAL step 2 says so.

9. **Minor (attack 2).** The FINAL now lists each name the rows use, with its line at H. I checked each one: the imports at :16, `SEND`/`LINE` :21/:23, `assert_t2` :72, `words` :94, `family_texts` :128, `call` :186, `clean_of_len` :283, `decide` → `(String, String)` :50, and `Kind` is Copy (`kind_f` is used after `names(kind_f)` at :229-230).

10. **Minor. The rule after `T` on `cargo fmt` was not written.** FINAL 2e: no `cargo fmt` that writes files runs after `T`; a layout report after `T` is K2, a STOP. The proofs therefore stay at `T`.

11. **Minor. The light/heavy status of `run.sh fmt` was not said** (the slot-rule list :19 omitted it; 2d applied the rule to it). FINAL: `fmt` is light, with no slot rule.

12. **Note.** Disk: 35 GiB Available at 10:16 (`df -g`), against the candidate's "10 … 33". Load 2.58 / 3.28 / 3.83. FINAL updated.

13. **Note.** The commit count: the candidate said "12 + 7"; I read `rev-list --count M..N` = 19. This agrees with AB:93 (12) plus RELAY-NOTES (7). FINAL says 19.

14. **Note.** Path breakdown: cli has 5 paths and relay has 3, written as "8 under cli and relay". FINAL splits it.

15. **Note.** Main also left `docs/` and `crates/coagent-daemon/` unchanged (tree-equal at M and N, read). This is why the merged tree is N's root with exactly 5 root entries replaced. FINAL names it.

16. **Note.** `sw3.py` opens files in the locale's encoding. `gate.rs` has 47 non-ASCII bytes and `sw_scan.rs` 7, and this shell's locale is `en_AU.UTF-8`. 2b's blob check and (p2)'s `diff -r -u` would catch a bad round trip. The helper is unchanged; the FINAL adds one sentence saying this.

17. **Note.** The block holds one non-ASCII character, `→`. The shard 2 entry uses the same one. The FINAL says so at 4a, so a seat that sees it is not surprised.

## What I re-derived (each matches the candidate unless said)
- Refs: H, M and N are commits; `merge-base H N` = M; `rev-list --count M..H` = 4 and `M..N` = 19.
- Paths: `M..H` 9, `M..N` 30, overlap `BACKLOG.md` alone. `scripts/`, root `Cargo.toml` and `Cargo.lock` have an empty diff over M..N. `docs`, `scripts` and `crates/coagent-daemon` are tree-equal at M and N.
- BACKLOG (Python over `cat-file`):
  - M: 431 842 B / 2 288 lines, `d23a9f03`. H: 434 762 / 2 304, `f28438ab`. N: 462 494 / 2 446, `21cb1bdd`. CR 0 in each.
  - M is a prefix of H and of N. The block is 2 920 B / 16 lines.
  - Merged file 465 414 B / 2 462 lines, `dc758d79bfe6ed1aa54e9e3e0aba7ff9d5d7b6cb`.
  - First differing byte against H's file: char 431 846.
  - Markers: 0 in the merged file and 0 in Z.
  - Lines 815-822 are equal at H and N, and the shard 2 entry begins "`rr_refused_bytes_shard_2` failed once", as the block quotes.
- Merged tree: rebuilt in Python from `ls-tree` (N's root; `BACKLOG.md`, `Cargo.lock`, `docs`, `scripts` and `crates/coagent-daemon` from H or the merged blob) = `4e67d759fba256d9c284547e5a5d5d5874242fa7`. Control: the same code on N's root listing gives N^{tree}.
- Heredocs (taken by program from the FINAL, run in `/bin/bash`, and the bodies hashed):
  - rows: 2094 B, 47 lines, `39ca8218…`.
  - sw3.py: 1889 B, `0bf123a0…`.
  - run.sh: 2114 B, `ab7020e4…`.
  - block: 3109 B, 11 lines, `15de7de6…`.
  - BACKLOG after the append: 468 523 B / 2 473 lines, `ecc02a5633838cd1418bf6163b4832db79206e88`.
  - No tabs. Non-ASCII only the `→`. Each body ends in exactly one newline.
- Helper runs on scratch copies:
  - `rows` on H's file: anchor 1, then `228c84982d8515e43ceb9ad0d4021ba39ead5e06`, 567 lines; a second apply gives NOT APPLIED.
  - `yt`: evidence equal True, old 1 → new 1, `diff` shows one line at 613; a second apply gives NOT APPLIED.
  - `s2`: 276 over `M..H -- crates`, and 0 over `380a4eb8..H -- crates/coagent-daemon/tests`.
- Block words: 0 hits for never/every/only/always/all (planted control 1); 2 entries.
- `Cargo.lock` N→H: exactly `+ "coagent-scanner",`. `apps` at N: `c7c8b601…`. Scanner and policy trees are `05e1ed3b` / `46e6464b` at H, N and M. Relay and cli trees at N: `254e78d0` / `d38a1254`.
- Crates:
  - daemon `Cargo.toml:26` names `coagent-relay` (the client).
  - cli `Cargo.toml:14-16` defines `[[bin]] coagent`, and cli depends on relay.
  - Spawn lines: `common/mod.rs:205`, `:685` and `p1p_support/mod.rs:192` pass `bin("coagent")`.
  - engine.rs at N, :576 `!= Some(false)` and :1454 `== Some(false)`.
  - `common/mod.rs:64-74`: `wait_until` panic and `alive` = `/bin/kill -0`. `:446-451`: the 10 s wait.
- Red script at H: 226 rows. Its final run is `cargo build --workspace --bins && cargo test --no-fail-fast -p coagent-daemon -p coagent-mcp` (:361). Its green line is `final clean run: green (N test binaries; …)` (:367). Logs go to `$COAGENT_TOOLS/tmp/m1-daemon-red` (:16). It does `cd`, then sources env.sh, which keeps `CARGO_TARGET_DIR`.
- The check's T1 and mutant runs used the same env form as run.sh (HOME and TMPDIR moved, `--offline`, bins built first).
- `<ev>/S/list_h.txt` has 414 `: test` lines. It was saved at H. N changed no daemon test and the rows add no function, so the list is not stale.
- RELAY-NOTES R1 at N (`STATUS_RELAY_NOTES.md:462`): 26 results, 200/0/5, 4 `SKIPPED`, run with the same `-p coagent-relay -p coagent-cli … -- --nocapture` form.
- File name: `2026-12-12_coagent_SCANNER-WIRE_ADDENDUM-3_landing.md` holds none of the nine words. Neither do this file's name and the FINAL's.

**The red count under Y-T, re-derived: 40.**
- There are 4 forms × 10 families. In each new text, the last 1 000 bytes lie inside a clean block of at least 1 000 bytes:
  - start form: shape + `\n` + clean(1 000 or 60 000);
  - middle form: clean + `\n` + shape + `\n` + clean(1 000 or 30 000).
- All of it is ASCII, so Y-T's cut is already on a char boundary.
- The clean words cannot be flagged when cut: they are lower-case words and spaces, with no `=`, no newline, no run of 24 or more, and no hex run, by reading the word list at :95-98.
- So each text reads `Some(false)`, the `kind` value `chat` is clean, and the gate asks at T2.
- The twins are T2 under both codes. The existing 22 calls pass under Y-T [V:82].
- **Every row is red under Y-T; none can be green**, because no shape falls inside the last 1 000 bytes.
- On the real code:
  - `sw_b` already asserts each shape alone (byte 0, :229) and between word lines (:236-237);
  - the families with a line rule (`PrivateKey`, `Base64Lines`, `AuthHeader`, `PasswordArgument`) see the shape on its own line in both forms.
  - So (p1) is green [DR].
- What the seat does for each count: 40 → Y1, go on. 1-39 → Y2, STOP. 0 entries with the test passing → Y3, survivor, STOP. Entries of another form → Y4.

## Standing rulings checked in the FINAL
- main N in first with `--no-ff`, no other branch: 1a.
- A conflict outside BACKLOG is a STOP: MC.
- Y-T closed test-only, red by text in a scratch copy with its own empty target, and green without it: (p1), (p2).
- No red variant and no red-script row: "overtakes".
- No `src/` or `build.rs` line changed: S2 with a control that fires (276).
- Y2 not built: entry 1.
- The flaky shard: one appended entry marked as a hypothesis.
- BACKLOG is only appended to.
- `B` = `/private/tmp/sw3-a02ebe` is new; toolchain by 2 links; the disk floor and slot rule.
- Existing test one re-run, red twice STOP: G3, K4. Shard_1: K3.
- Push `scanner-wire` alone, then ls-remote, then READY.
- The last section for Friday.
- Friday's rulings 1-8 are each written where the seat acts:
  - 1: step 6 says why;
  - 2: "overtakes" and the DAEMON.md clause;
  - 3: step 2;
  - 4: step 2 sizes;
  - 5: step 5;
  - 6: step 8;
  - 7: run.sh;
  - 8: 0b and "overtakes".
- STOP labels: Q10-Q14 and Q-DISK only (counted in the FINAL); the brief uses Q1-Q5 and ADDENDUM-2 Q6-Q9 (counted). SENT-TIME kept.

## Outcome walk (every result; the FINAL row)
- **0a:** B exists → Q10. `rustc` other → Q10.
- **0b:** in order:
  1. main ≠ N → Q10;
  2. branch, HEAD or origin ≠ H → Q10;
  3. porcelain → Q10;
  4. `cat-file` not commit → Q10;
  5. merge-base ≠ M → Q10;
  - another date → STATUS, go on.
- **1a:** MA (then 1c proofs, then 1d) / MB / MC Q10 / MD Q10; a git failure → Q10.
- **1b, 1c, 1d:** each figure as named → next; any unlike → Q10.
- **2a, 2c:** hash unlike twice → Q11.
- **2b:** NOT APPLIED or blob unlike → Q11.
- **2d:** clean → 2e. A report on the rows → fix, rerun 2d; a second time → Q11. Any other line, or a removed line → Q11. A disk floor not met → Q-DISK. Load → wait.
- **(p1):** void → once more, then Q11. Then G4 / G1 / G2 / G3 (each test one re-run: green → p2, red → Q11) / G0.
- **(p2) before the build:** helper NOT APPLIED → Q11. `diff` not the one line → Q11.
- **(p2) results:** void (first run without `Compiling`, or a `Running` path outside `tyt`) → once more, then Q11. Then:
  - Y5 → Q11;
  - Y3 → Q11;
  - Y1 → step 4;
  - Y2 → Q11;
  - Y4 → Q11, except a daemon-side panic: one re-run, read again (Y1 → go on; other → Q11);
  - Y6 → Q11.
- **4b:** first unlike → restore, rewrite; second → Q12. A hook refusing the heredoc → Q12.
- **4c:** unlike → Q12.
- **5:** anchor count ≠ 1, or `diff` ≠ the 5 hunks → Q12.
- **6 (each of C1, C2):**
  - K1 (disk Q-DISK; void → once more, then Q13);
  - K2 (Q13, or a Note for main's unchanged files);
  - K3 (one re-run: green → go on, red → Q13);
  - K4 (each test one re-run: green → go on, red → Q13; not selectable → Q13);
  - K5 → Q13; K6 → Q13; K7 → Q13;
  - K0 → C2 or step 7.
- **7:** any list, count, control or invariant unlike → Q14.
- **8:** branch ≠ H → Q14. Main moved → write it down and go on. Push refused → Q14. Read-back ≠ Z → Q14. Otherwise Head, then READY.

Re-arming rules followed to the next firing:
- A void allows one more run; a second is a STOP.
- Each one-re-run (G3, K3, K4, the Y4 panic) is spent once per failure; the next red is a STOP.
- A yt re-run is now not void by construction (finding 1).
- The 2d fix rule is bounded at two.
- 4b's rewrite happens once.
- The red script WHOLE runs once.
- The slot-rule wait has no bound (as in the model; RN2 question 5 stands).

## UNCHECKED (with why)
- Whether the rows compile, and their `cargo fmt` layout and clippy result. No builds were allowed. By reading: the rows use only names in the file; `String != &str` and `starts_with(&String)` are valid; the longest line is 96 columns. rustfmt will likely split the `assert_eq!(scan(&clean), …)` line, whose argument width is 63, over 60.
- The 40-entry red and (p1) green on the real code: reasoned (above), not run.
- C1's and C2's counts on `Z`'s tree: they are carried from runs on other trees (V:93, V:98-102, RELAY-NOTES R1).
- `Z`'s tree and `T`'s post-fmt blob: not computable ahead.
- Whether the worktree is clean now. `status` is not a permitted verb for me; the seat checks it at 0b (3).
- `merge-tree`'s 3 marker lines. Not re-run: `merge-tree --write-tree` writes objects into the repository. The drafter's [COMP] stands, and 1b checks it live.
- ADDENDUM-1 and ADDENDUM-2 were not read whole (counted only for STOP labels and `822c69`). Their slot rule and Names scan are cited, not re-read.
- "34 passed over 16 results" for mcp+scanner+hook is taken from [V:93] and not re-counted from `<ev>/S/suite.log`.

## Questions that are Friday's (the safest form is already in the FINAL)
1. **Ruling 8's premise.** You said the blob "no longer holds" on another date. The block's three dates are event dates (the check's, and the lane's run), not today's, so the FINAL keeps them on any day. The blob holds, and the departure from the brief's `date +%F` rule is named. If you want the seat's own date in the two `Discovered:` lines instead, the block needs a second form and its blob becomes unknown ahead.
2. **Y2 (1 to 39 entries).** The FINAL makes it a STOP: by reasoning every row must be red, so a shortfall is a fact against the reasoning. RN2's model wrote "fewer" down and went on. Rule if you want that here.
3. **Length.** The FINAL is 266 lines, against the candidate's 262. I cut step 9 and some repetition, but added rows G4, Y6 and K7, the names list and the date departure. Only the four heredocs (134 lines) and the K/G/Y rows are long; none of them can be cut without losing a rule.
4. **The slot-rule wait has no bound** (as in RN2 question 5).
