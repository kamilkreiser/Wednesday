VERDICT: GO WITH NOTES — head a02ebe771486410f5ae92ca9618909863bc4e232

# QA-SCANNER-WIRE-2 — second check of lane SCANNER-WIRE after its fix round

Check seat QA-SCANNER-WIRE-2, 2026-12-12 06:56–09:55 AEDT. Brief: `<bd>/2026-12-12_coagent_QA-SCANNER-WIRE-2_check_brief.md`; AFTER-BLIND read after the blind list. Working log with every load read, time and command: `<proj>/5_Project_History/STATUS_QA_SCANNER_WIRE_2.md`. Evidence: `gate_scanner_wire_2_tests/` (MANIFEST.sha256 written last). Nothing deployed, pushed or edited in the project; all runs in `/private/tmp/qsw2-a02ebe7` (Q).

## BLUF
1. **Both blind spots of the first check are now caught:** X-7 (a panic on one text dropping that text) goes red on the new unit test at gate.rs:798, and X-8 (scanning only the first 1 000 bytes) goes red on the new deep-text test at sw_scan.rs:87. Both are closed.
2. **Each new test goes red on its own property** (SW-8 at gate.rs:798, SW-9 at sw_scan.rs:87, past the fake's own panic). **My mutants:** the mandatory **Y-T** (scan only the LAST 1 000 bytes) **survives every lane test**, while the product at H is right (shown by probe). That is a **Major against the lane's tests, not a NO GO**. My Y2 (stop scanning one text after a flagged one) is equivalent at the gate: a Note.
3. **Suites and red script at H are green:**
   - fmt, clippy (daemon + mcp, `-D warnings`), bins and others: 34/0/0 over 16 binaries.
   - Red script: 226/226 rows `RED (as required)`.
   - Final clean run: 89 binaries, 417 passed, 0 failed, 2 ignored under rulings.
4. **`rr_refused_bytes_shard_1`: not reproduced in 10 samples** (H 4, H0 3, M 3; 0 reds). RULED 6 (e) makes this a Note, and the cause is not shown. The lane's kept log shows every relay and guard stopping in 0–4 ms, and the pid counter wrapping twice inside that shard. My reading points to pid reuse in the protected `finish()` wait, a hypothesis not shown by a run. The BACKLOG entry `H:BACKLOG.md:815-822` needs widening to shard 1.
5. **Scope, merge-in and merge readiness:**
   - Scope is exactly the five Scope paths; no N1.
   - X is exactly M plus the lane at H0's bytes, with a derived tree equal to X's.
   - A trial merge with today's `main` (MN `00afbf1e`) conflicts only in BACKLOG.md, resolves by program to the expected blob `03d7ebe1…` and tree `6c791f67…`, and changes only `apps/**` and BACKLOG.md: no finding.

## Section 0 facts
- `ls-remote` at 06:56:27: scanner-wire = H `a02ebe771486410f5ae92ca9618909863bc4e232`; main = MN `00afbf1ecdbfdbcc724b1d90017677d34e330bb3`. H0, H, D, M and MN are all commits, and `is-ancestor H0 H` = 0.
- First-parent H0..H holds two commits:
  - H (04:39:14), parent X;
  - X `380a4eb8601fb587c110b1346a418b6d40e2aca9` (04:37:48), parents H0 then M.
- The fix round is `git diff X H`: 5 paths, 130 added and 3 removed lines.
- `<ls>`'s last two lines are `Head: a02ebe77…` / `READY FOR QA SCANNER-WIRE`.
- Prefix check: 0 matches before `mkdir`, 1 after (control). ncpu 12. df 160 / 11 GiB. `~/.coagent-red` absent at start and at end.

## Blind list (STATUS § BLIND LIST)
Written from 07:01:58 and complete at **07:01:58**. The AFTER-BLIND was first opened at **07:02:01**. The comparison lists were written at 07:02:39, before any (M) run.
- BL-1 (panic test): named the gaps "panic on a clean text beside a flagged one" and "short-circuit after a flagged text"; my Y2 targets the second.
- BL-2 (deep test): named the suffix-only scan. It is the same as the AFTER-BLIND's Y-T, run once in its exact form.
- BL-3: red branches.
- BL-4: merge commit.
- BL-5: words.
- BL-6: the (R) plan; named `finish()` and pid reuse.
- BL-7: the lane as it will land.
- BL-8: my mutants.

**In the AFTER-BLIND, not in mine:**
- the failing wait pinned to `finish()`, and the lane's kept folder;
- the BACKLOG entry 815-822 (read during the blind part but not written into BL-6);
- the guest-side relay candidate;
- the weak alone re-run;
- weak points 2, 4, 5 and 6;
- `main` at MN and the expected merged ids;
- the seeded coordinator findings.

**In mine, not in the AFTER-BLIND:**
- the clean-beside-flagged and short-circuit corners (Y2);
- the offsets between 60 100 and the bound;
- windowed scans and the pure-ASCII prefix;
- the red script's "any failure counts as RED" rule (red_H.sh:342), which is why I read the SW-9 row log;
- pid wrap from `kill -0` polling, zombies, and a port taken between stop and restart.

## (D) Scope — TESTED 07:02:39–07:03:33 — no N1
- `git diff X H` has 5 paths, all inside `<a2>` Scope (filter control fired).
- gate.rs: hunks only inside `share_verdict` (555-632) and `mod tests` (706-851), no `-` line. Every added product line is inside `cfg!(coagent_red = "sw_panic_drops_text")` (581-593) or `cfg!(coagent_red = "sw_scans_prefix") && …` (602-611).
- build.rs: only adds 2 names to `SW_RED` (501-502). The cfg is emitted only when `COAGENT_RED_SW` is set (build.rs:449/:455/:478), so without it both branches are the literal `false`.
- Red script: appends SW-8 and SW-9 after the last row.
- DAEMON.md: exactly `<a2>` Items 4 and 5.
- BACKLOG.md: blob equal at X and H.
- M..H names equal D..H0 names (9); control fired. The 3 untouched paths are blob-equal at H0 and H.
- Protected sha256: 24/24 equal (control fired).
- Tree ids: scanner `05e1ed3b` and policy `46e6464b` equal `<lb>`; apps `621de82c` equals M's (`<a2>` departure 3).
- Cargo.lock and daemon Cargo.toml: one `+` each against M.
- No forbidden token among the 130 added lines (planted control fired).

## (X) The merge commit — TESTED 07:16–07:19 — no finding
- Parents: H0 then M.
- `M..X` = `D..H0` (9 paths) and `H0..X` = `D..M` (37 paths), by `cmp`; control fired.
- 8 lane blobs are equal at X and H0.
- X's BACKLOG.md (434 762 B) = M's file (431 842 B) + H0's bytes after D's file (2 920 B). Both `cmp` silent; a bit-flip control fired.
- 0 conflict-marker lines (planted control: 1).
- Independent derivation (M archive + H0's 8 lane paths + built BACKLOG, in a scratch repo) gives `write-tree` `cb12bd54ed88567a942e4607dff1b07112f84b90`, equal to X^{tree}. Control: M alone gives `73cbfea1…` = M^{tree}.

## (M) Mutants — TESTED 07:04–07:15 (anchors counted 1; doubled-anchor control 2; diffs in evidence `M/M_diffs.txt`)
| mutant | edit (gate.rs at H) | lib | sw_scan | first failing line (past the fake's panic) | time | verdict |
|---|---|---|---|---|---|---|
| X-7 re-applied | per-text catch + `filter_map(.ok())` | 48/1 | not run (cargo stops after lib fails; the brief's literal has no `--no-fail-fast`) | gate.rs:797:13 (= H:798) "a panic on the first text is not scanned … left: Some(false) right: None" | 07:04:41–07:05:00 (19 s) | **KILLED, closed** (RULED 1) |
| X-8 re-applied | :613 scan only first 1 000 B under the bound | 49/0 | 13/1 | sw_scan.rs:87:5 "PrivateKey after 1000 clean bytes: asked at T3 … (Share, T2)" | 07:05:34–07:05:52 (18 s) | **KILLED, closed** |
| Y-T (mandatory; = my blind Y1) | :613 scan only LAST 1 000 B under the bound | 49/0 | 14/0 | none | 07:06:21–07:06:39 (18 s) | **SURVIVES. Product at H right. Major against the lane's tests** (RULED 2) |
| Y2 (mine) | :624 `.scan()` after the lazy map: scanning stops one text after the first flagged | 49/0 | 14/0 | none | 07:07:10–07:07:29 (19 s) | **SURVIVES; EQUIVALENT at the gate: Note** |

**Probes** (scratch unit test `qsw2_probe.rs`, in evidence), 07:08:19 and 07:14:36:
- **Y-T:** a flagged shape at the START of texts of 2 031 / 30 020 / 6 021 / 2 720 bytes gives **H Some(true) ×4, Y-T Some(false) ×4**. Under Y-T those shares would be asked at T2 instead of T3. H's own code scans each text whole, so the product is right.
- **Y2:** texts {flagged `kind`, clean `re`, panicking `text`} give H None and Y2 Some(true). The policy reads the field only as `!= Some(false)` / `== Some(false)` (coagent-policy engine.rs:576, :1454), so the answer is equal at every gate path.

## (S) Suites and red script
**(T1) — 07:15:27–07:17:41 (134 s), Q/h:**
- `rustc 1.100.0 (0ef1bc386 2026-11-09)`; `Compiling coagent-daemon v0.0.1 (/private/tmp/qsw2-a02ebe7/h/crates/coagent-daemon)`.
- STEP fmt / clippy (`-p coagent-daemon -p coagent-mcp --all-targets -D warnings`) / bins / others / list: all exit 0.
- Others: 16 results (15 Running + 1 Doc-tests), **34 passed, 0 failed, 0 ignored**, 0 panics.
- Warnings: only the root Cargo.toml's `unused workspace dependency rand_core` (×4, one per cargo call; protected file, unchanged).
- `--list`: H 414 vs H0 412 (H0 07:18:20–07:19:11). Removed none; added exactly the two new tests.

**(T2) — 07:20:05–08:48:00 (88 min), Q/c, target Q/tc, exit 0:**
- Rows by program: H0 224, H 226. The only difference is `COAGENT_RED_SW` 7 → 9, the two rows (D) found appended.
- **226 `RED (as required)`, 0 STILL GREEN, 0 BUILD OR HARNESS.**
- SW-8 row log: past the fake's panic at gate.rs:750:13, `gate.rs:798:13 … a panic on the first text is not scanned … left: Some(false)`. This is a check of its property (R4).
- SW-9 row log: `sw_scan.rs:87:5 PrivateKey after 1000 clean bytes: asked at T3 with the line: … (Share, T2)`. This is a check of its property (R1).
- Final clean run: **89 results (88 Running + 1 Doc-tests), 417 passed, 0 failed, 2 ignored** (the two RULING lines). All 88 binary paths are under Q/tc; 0 panics.

**Beside the other figures:**
- T1 others: 34/0/0.
- The lane's run at H: 416/1/2, shard_1 red.
- The first check at H0: 415/0/2. Adding the two new tests gives 417.

**No N4, no N6 from (S).**

## (R) `rr_refused_bytes_shard_1` — TESTED 08:49–09:41, READ
| # | tree | start–end | load before (two reads) / after | result | finished in |
|---|---|---|---|---|---|
| 1 | H | 09:06:10–09:09:11 | 6.50, 5.64 / 6.78 | 12/0/0 | 179.87 s |
| 2 | H0 | 09:09:31–09:12:15 | 6.78, 5.74 / 4.63 | 12/0/0 | 163.32 s |
| 3 | M | 09:12:35–09:15:32 | 4.63, 4.08 / 4.73 | 12/0/0 | 175.08 s |
| 4 | H | 09:15:52–09:18:50 | 4.73, 4.22 / 3.58 | 12/0/0 | 176.64 s |
| 5 | H0 | 09:19:10–09:22:16 | 3.58, 3.77 / 6.63 | 12/0/0 | 185.09 s |
| 6 | M | 09:22:36–09:25:25 | 6.63, 5.54 / 5.04 | 12/0/0 | 168.25 s |
| 7 | H | 09:25:45–09:29:04 | 5.04, 4.64 / 15.07 | 12/0/0 | 198.76 s |
| 8 | H0 | 09:34:25–09:37:32 | 4.23, 4.35 / 3.70 | 12/0/0 | 169.35 s |
| 9 | M | 09:37:52–09:41:03 | 3.70, 3.07 / 4.16 | 12/0/0 | 172.92 s |
| T2 | H (whole suite beside) | inside 07:20–08:48 | — | 12/0/0 | 180.48 s |

**Runs:**
- Bins build for each tree first: m 08:49:55–08:50:06 (with its Compiling line); h0 and h were cached, with their Compiling lines in `list_h0.log` / `build_h.log`.
- pgrep after every run showed only my own launching shell; no relay, guard or daemon was left.
- **Samples: H 4, H0 3, M 3; reds 0 / 0 / 0.** Step 2 had no red to keep. Step 4 was not run (it applies only on a red of mine).

**Reading (step 3, with file:line at H):**
- The failing wait is `finish()`: `wait_until("relay and guard processes gone", 10 s, relay_pids.iter().all(|p| !alive(*p)))` (tests/common/mod.rs:447-451).
- `alive` is `/bin/kill -0 <pid>` (:67-74), i.e. "some process of this user holds this number".
- `relay_pids` holds every relay and guard pid that `status()` saw during the whole shard (common/mod.rs:261-272; rr_refused.rs:395 after each case, plus :441-442) — about 160 numbers in the lane's run — not only the last daemon start's.

**Beside the lane's kept folder** (`<lsw2>/tools/tmp/m1-daemon/90011002/`, `TEST` = `rrf1`, `a.stderr` 2 063 lines):
- 81 relay starts and 81 stops; every stop logged `relay guard stopped 1–4 ms after its end of input`.
- No "not confirmed within 8 s", no "killed after the 5 s wait".
- The guard pids run 4223 … 98775, then 1545 … 98799, then 1436 … 9687: **the pid counter wrapped twice within the ~2.6-minute shard.**

Any live process of the user (another shard's daemon, a cargo or rustc of another seat) holding one of the ~160 recorded numbers keeps the wait from ending.

**Judgement (RULED 6, in order):**
- (d) no: nothing of mine was alive past 60 s.
- (a) no: no red at H.
- (b) no.
- (c) no: no red at H0, and step 4 was not run.
- **(e): Note.** The cause is NOT shown, with 10 samples (H 4, H0 3, M 3) and 0 reds. My reading (pid reuse after wrap, in the protected test support) is the most likely cause but is not shown by a run.
- **BACKLOG `H:BACKLOG.md:815-822`** (shard 2, same `finish()` wait) does **not** cover this as it stands. It needs widening to shard 1 (the lane's T2 run at H, 2026-12-12 ≈06:08–06:11). Its "pid reuse ruled out" does not hold for this run, whose pid counter wrapped twice inside the shard.

## (F1) One differential seed — TESTED 09:42:36–09:51 — no N3
- Comparer rules were written in STATUS before I opened the lane's `compare.py`. Seed **20261212**, written before the runs.
- Harness copied (`cmp` silent ×6). `zz_sw_diff.rs` sha256 `10e623af…`, equal to the AFTER-BLIND's figure.
- Base M (Q/fb, release target Q/tfb): 09:42:36–09:43:18, 1 058 cases, 16.57 s. Head H (Q/fh, Q/tfh): 09:48:39–09:49:25, 1 058 cases, 17.24 s.
- Scanner helper: Q/scanhelp on `coagent-scanner` at H. Controls: clean → clean; private key → F.

**Plants** (one stdout changed in a copy of the head output):
- P-LOOSE: case 568 `S_send_m0_flag_text_f0` made T2 without the sentence.
- P-STRICT: case 72 `S_send_m0_clean_chat` left at T3.
- **Both fail in mine** (1 and 2 failures) **and in the lane's** (2 and 2).

| comparer | events | allowed (clean share) | flagged share | unscanned share | other | changed as ruled | activity lines | failures |
|---|---|---|---|---|---|---|---|---|
| mine | 1 058 | 263 | 298 | 97 | 400 | 261 | 1 053 | **0** |
| lane's | 1 058 | 261 | 298 | 97 | 402 | 261 | 1 053 | **0** |

The 2-case class difference is `U_missing0` / `U_missing2`, own sends lacking `session_id` / `cwd`. My R1 class is the wider of the two. Both are a `deny`, byte-equal at M and H, and both rules pass them.

## (W) Words — READ — no N5, no finding
| # | text | grade |
|---|---|---|
| W1 | "Measured" sentence: differential "run once between the base `d3f9f3f` and the lane's code commit `89d2e8b`, and not repeated at a later commit or after main was merged in" | true (`89d2e8b0` = the lane's code commit, parent D; a narrowing) |
| W2 | row `sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3`: "after 1 000 and after 60 000 clean bytes … asked at T3; … clean words … T2" | true as a description; it does not claim "anywhere in the text" (Y-T's gap is a test gap, not a word claim) |
| W3 | `sw_g` red cell "— (no red row names a `sw_g` test)" | true (0 rows; control 1) |
| W4 | unit row: panics on one of three texts → `None`; real → `Some(false)`/`Some(true)` | true (exactly the 4 rows) |

Words-rule counts in the 6 added DAEMON.md lines: never 0, every 0, always 0, only 1 (the carried measured clause).

## (G) Merge readiness — TESTED 07:20–07:24 — no finding (RULED 3)
- MG = `ls-remote` at 07:20:11 = `00afbf1e…` = MN. M is an ancestor of MG; H is not.
- `M..MG` has 22 paths and `M..H` has 9; the only shared path is BACKLOG.md.
- Scratch repo Q/mg (no remote): base, h and m trees proven equal to M^{tree}, H^{tree} and MG^{tree}.
- `checkout -q -f h`, then `merge --no-ff --no-edit m`: **CONFLICT only in BACKLOG.md.**
- Resolution: MG's file first, then H's 2 920 appended bytes (prefix and suffix `cmp` silent; 0 markers). Result: blob `03d7ebe1f7e27e2392e633871378b0fa8ec353e9` (451 468 B, 2 404 lines), merged tree `6c791f67b0e1a5fa2579c8a666e0fbef5d31d149`. Both equal the AFTER-BLIND's figures.
- Pre-merge h → merge changes 22 paths, all `apps/**` or BACKLOG.md. **The merged tree's root workspace equals H's, so (S)'s results stand for it**: root `Cargo.toml:20` `exclude = ["spikes", "apps/desktop"]`. Nothing built.

## (N) Names — TESTED — no N7
- Scanned: 32 needles (114 spellings, given on the command line) over the 130 added lines and the 2 first-parent messages.
- Added lines: 0 hits.
- Messages: one hit (hash `0615570f9ea1`), which is the model product name in the `Co-Authored-By` trailer — not a person, account or path.
- Id and credential shapes: 0 in added lines. In messages: only the git object id `fc59c31c…`.
- Both planted controls fired.

## VOID runs and STOPs
No VOID run and no STOP. **Literals corrected once each** (all against the coordinator, below):
1. (G) step 4 `rev-parse 'base^{tree}'`: `base` is a commit message, not a ref; I tagged it, then re-ran.
2. (G) step 5 `diff --name-only h HEAD`: after the commit, `h` is the merge, giving 0 paths; re-done against `HEAD^1`.

## The AFTER-BLIND's weigh items
**(a) The two survivors.** X-7 and X-8 re-applied are each red on their named test, at the named line, at a check of the property: closed. Y-T (mandatory) survives every lane test. It would let a share whose secret sits more than 1 000 bytes before the end of a text (under 64 KiB) be asked at T2 instead of T3, and my probe shows exactly that on four texts. H's product scans whole, so this is a Major against the lane's tests. Y2 is equivalent at the gate (a Note). Weak point 2 (≠ 3 texts) was not made a mutant: it is contrived, and my Y2 used the slot.

**(b) The red rows.** SW-8's first failing line past the fake's panic is gate.rs:798 "a panic on the first text is not scanned … Some(false)", a check of R4. SW-9's is sw_scan.rs:87 "PrivateKey after 1000 clean bytes: asked at T3 … (Share, T2)", a check of R1. Both bite on their property.

**(c) The merge-in.** X holds M plus the lane's 9 paths at H0's bytes and nothing else (independently derived tree equal). The lane as it will land is the first check's 9 paths, unchanged where the round did not touch them.

**(d) The one red.** Not reproduced: 10 samples, 0 reds; RULED 6 (e), a Note. The lane's folder shows clean 0–4 ms stops and a twice-wrapped pid counter. The BACKLOG entry 815-822 needs widening to shard 1, and its "pid reuse ruled out" does not hold here.

**(e) The counts.** Every AFTER-BLIND figure was re-made and matches: 5 / 9 paths; X tree `cb12bd54`; BACKLOG 434 762 B = M + 2 920; 24 sha256 equal; rows 224 / 226; list 412 → 414; lib 49 / sw_scan 14; harness `10e623af`; merged blob `03d7ebe1` and tree `6c791f67`. The differences:
- (T1) others are 34/0/0 at H, the same as at H0: main's crypto/proto changes moved no figure here.
- The final clean run is 417/0/2 against the lane's 416/1/2. The difference is `rr_refused` shard 1, green here.

**(f) Merge readiness.** A conflict only in BACKLOG.md, resolved MG-first by program to the expected blob and tree; no finding. A merge-in after MN must re-run only the BACKLOG.md resolution: MN changes nothing in the root workspace.

## Findings against the lane
- **Major — tests miss a suffix-only scan (Y-T).**
  - Where: `crates/coagent-daemon/tests/sw_scan.rs:249-278` (deep test, `format!("{prefix}\n{shape}")`); no lane test puts a flagged shape more than 1 000 bytes before the end of a text under `MAX_SCAN_BYTES`.
  - Reproduction: apply the AFTER-BLIND's Y-T edit at gate.rs:613 in a copy, then `cargo test -p coagent-daemon --locked --offline --test sw_scan --lib`. It is green (49/0, 14/0).
  - Fix in words: add rows to the deep test with the shape at the START (and the middle) of a long clean text — shape + "\n" + 1 000 / 60 000 clean bytes — each asked at T3; a red row for a suffix scan if wanted.
- **Note — Y2 is equivalent at the gate.**
  - Where: gate.rs:624. No row puts a flagged text before a panicking one.
  - Effect: no answer changes (engine.rs:576/1454).
  - Fix in words (optional): one more row in `sw_scanner_panic_on_one_text_is_unscanned` with {flagged, clean, panicking}, expecting None.
- **Note — `rr_refused_bytes_shard_1` not reproduced (RULED 6 (e)).**
  - Reproduction: none.
  - Fix in words (for the protected support's owner, not the lane): widen `BACKLOG.md:815-822` to shard 1 and record the pid-wrap observation. Consider making `finish()` wait on the run's own children (or check that a pid is still the relay/guard it recorded) rather than `kill -0` by number.
- **Notes carried — the lane's record inconsistencies** (AFTER-BLIND weak point 4): `a02ebe74…` for `a02ebe77…` (git confirms `a02ebe77…`), "build under way", the 04:38/04:39 times vs X 04:37:48, and the missing 06:13 load read. Not re-made beyond the sha. RULED 5: Notes, not grounds.

## Findings against the coordinator
- **Confirmed: `<a2>` Item 3's test design puts every shape at the end of its text**, and the order named only X-8's prefix form. That leaves Y-T's gap (the Major above).
- **Confirmed: `<a2>` Closing (c) accepted one alone green run** of the failing shard. My 10 samples show that even nine whole-binary runs plus a whole-suite run do not reproduce it, so one alone run said nothing either way. Neither order gave a measurement plan.
- **Confirmed: the BACKLOG entry 815-822 on the same wait was not named in `<a2>`.**
- O-6's base side: resolved by the brief's ruling (M); no further finding.
- **Brief literal, (M):** the X-7/X-8 command lacks `--no-fail-fast`, so sw_scan did not run under X-7 (cargo stopped after lib failed). Harmless here (X-7 is a lib property), but the run did not cover what the cell implies.
- **Brief literal, (G) step 4:** `rev-parse 'base^{tree}'` names a commit message, not a ref (corrected by a tag).
- **Brief literal, (G) step 5:** `diff --name-only h HEAD` is empty after the merge commit moves `h` (corrected to `HEAD^1`).
- The lane's `run_diff.sh` hard-codes the project's toolchain path (CARGO_HOME on the drive). I ran its two cargo commands with this check's env instead; the harness file itself was unchanged.

## Merge readiness
Ready, as far as this check sees. Merging H into today's `main` (MN) conflicts only in BACKLOG.md, resolved by keeping both appended blocks (MN first). The result has blob `03d7ebe1…` and tree `6c791f67…`, and its root workspace equals H's, which is green here.

## For the owner, in plain words
- **The two blind spots the first check found are closed.** A scanner crash on one text is no longer read as clean, and a secret deep inside a long message is now tested; both have tests that fail when the fix is undone.
- **One gap remains in the tests, not the product.** A broken scanner that read only the end of each message would still pass every test. The code today reads the whole message, so nothing leaks now; a test should be added so it stays that way.
- **The one red test is most likely the test helper, not your code.** It did not fail in 10 tries here. The lane's failed run shows every process stopping in milliseconds, while the computer re-used process numbers twice during that test; the helper checks process numbers, so it can wait on an unrelated process. I can't sign "cause shown" for it.
- I would sign the merge. I would not sign that the scanner tests catch every way of scanning only part of a message (the Y-T gap).

## What was NOT checked
- A real Claude Code session, and W-4 (no model run, by the brief).
- Windows.
- The desktop app (`apps/desktop`, outside the root workspace).
- The scan's time: not re-run; the round changed no scan code outside red branches, and the brief gave no scan-time cell.
- Anything landing on `main` after 07:20:11 (MG).
- (R) step 4: not applicable, because no red occurred. No cell was cut under RULED 1.
- The R1 unit table's fixtures in full.
- How "pid reuse ruled out" was established in the 2026-11-20 BACKLOG note.

## Slips (mine)
- (D)'s times were first written as guesses ("07:08–07:12"); corrected to 07:02:39–07:03:33 from the `date` lines.
- The first probe run started at load 8.66 / 8.12 (≥ 8). It was a deterministic in-process unit call, so its results do not depend on load.
- My Y2 description ("stops after the first flagged text") was wrong by one text; it was corrected and re-probed with three texts.
- One bare `cd` into Q/tmpd at the end of a setup command; nothing ran after it in that shell.
- A stray `rm -f /dev/null` line ran in my close command (a removal command, against the brief). It failed (root-owned device) and `/dev/null` is intact; nothing was removed.
- Two redaction attempts on an evidence copy (one a false positive on awk's `BEGIN`, one incomplete) were set aside in `Q/_quarantine_2026-12-12/`.

## What Q holds
- `/private/tmp/qsw2-a02ebe7` holds **6.1 G** (`du -sh` at 09:55): trees, targets, the (F1) outputs (5.0 MB each, kept in Q, sha256 in evidence `F/kept_in_Q_sha256_size.txt`) and the scratch repos.
- `Q/tools/tmp/` holds key files the daemons made. It was not copied; only read logs were copied, with key-armour fixture text redacted where present.
- A restart that empties `/private/tmp` would void re-inspection of:
  - every run's targets and row logs not copied (the T2 row logs except SW-6/8/9 and `final_green.log`);
  - the (F1) JSONL outputs (only their hashes are kept);
  - the scratch repos Q/mg and Q/xd.

  Every result above is recorded in STATUS and the evidence; re-making any of them would need its run again.
