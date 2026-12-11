VERDICT: NO GO @@DASH@@ head 82c0fc50eaa856ffae1d835ba94c738d100c7e54

Check seat QA-RELAY-NOTES, independent check of lane RELAY-NOTES. Brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_QA-RELAY-NOTES_check_brief.md` (with its AFTER-BLIND file; there is no addendum). Work ran 2026-12-11 23:48 to 2026-12-12 02:25 AEDT. Every figure below is a fresh run of mine, unless it is marked as a lane CLAIM. Evidence: `gate_relay_notes_tests/` (MANIFEST.sha256 is the last file written). Live log: `<proj>/5_Project_History/STATUS_QA_RELAY_NOTES.md`.

## BLUF
1. **Leftover files (the key file itself is never touched).** At `H`, a leftover beside the key file is never removed, kept or refused against the ruled rule. I probed every case on both kinds of disk and the code acts exactly as ruled. **But the lane's new tests are blind to two of the rule's three conditions, and to the public matcher.** Three mutants each break one of these and pass every lane test on both disks: X-3 (the device-and-inode comparison dropped), X-2 (the key file's own spelling followed through a link) and X-6 (`is_temp_name_of` made to accept a case variant). Each changes an outcome that my probes show. That is NO GO (N2) by the binding rulings (check brief RULED 3, AFTER-BLIND RULED 3 and 11 (a)). For the owner, none of the three touches a key file. What would move is the removal of a stale temporary copy, a refused start, or the answer of a helper that only a test calls.
2. **The new relay test does show the write timeout cutting a stalled reader.** It passed 40 of 40 runs for me (20 on each of two builds). The cut came 2007–2023 ms after the first send. With the timeout disabled the test goes red (Y-1). With the queue cut disabled it stays green, cut at 2011 ms (Y-2). So the cut comes from the timeout path and not the queue path.
3. **Each new test goes red on its own property under its named control.** I checked at the base (B), row by row by hand (R), and with `run.py` whole: 112 of 112 rows RED, all at the right lines. Each "opposite" named in a row text is green under that row's mutation.
4. **Nothing else that the app, the daemon or a user sees changed.** The relay's stdout prefixes, its exit code after SIGTERM and the repeated fingerprint are the same at D and H (0 differences). `is_temp_name_of` answers the same on 1,831,788 pairs. Exact-name cleanup is unchanged. No test that exists at D was removed. fmt, clippy and the suites are green: 26 binaries, 197 passed, 0 failed, 5 ignored.
5. **The fix list is closed: three tests plus a red row each** (listed under the NO GO fix list below). Scope is clean (no N1), there are no names (no N7), and the trial merge conflicts only in BACKLOG.md and its merged tree is green.

## Section 0 facts and the sleep line
- `git ls-remote origin relay-notes main` (23:48:54) gives relay-notes = `H` and main = `M` (`82617aee…`), so there is no M2. `cat-file -t` gives commit for H, D and M. `merge-base D H` and `merge-base M H` both give D. `rev-list --count` gives D..H = 3 and D..M = 5.
- The commits have one parent each: d6113dd 22:32:31, ab868f0 22:39:16, 82c0fc5 22:52:47 (+1100; author date = committer date). All are after 19:14:31 and after 22:13.
- The tail of `<ls>` is `Head SHA: 82c0fc50…` then `READY FOR QA RELAY-NOTES`.
- Free space: 237 GiB on /private/tmp and 22 GiB on Laptop-DEV at the start; 201 GiB and 16 GiB at the end. 12 CPUs.
- Kind probe (`set -C`):
  - CS = `<proj>/tools/tmp/qrn-cs-82c0fc5`: `a` and `A` are two files (inodes 237647566 and 237647567) holding 1 and 2. **CS tells letter case apart.**
  - Q/tmpd: the create of `A` fails ("cannot overwrite existing file") and `A` answers with `a`'s inode 186374724. **Q/tmpd does not tell letter case apart.**
  - `diskutil info`, for the record only: Laptop-DEV is `Case-sensitive APFS`; `/` is `APFS`.
- **Sleep line:** every lane commit (22:32–22:52) and every lane run in `<ls>` or its files (22:18:06–22:52:30) falls after the 18:27:18–19:14:31 hibernation. No lane run spans the sleep.

## Blind list, comparison lists, run-by-run table
- My BLIND LIST was written at 23:53:22 (`date` after it: 23:53:27). I opened the AFTER-BLIND at 23:53:27. The list is quoted whole in STATUS (BL-1 to BL-10).
- Before any run, the blind list predicted the three survivors (X-2 and X-3 in BL-1, X-6 in BL-1), the flush site not being exercised (BL-3, which became Y-3) and the RED rule not checking which line failed (BL-6).
- **Items the lane's tests hold that my list did not:** none of substance. I did not foresee the lane's `--test-threads=1` under `<a1>`.
- **Items of mine the lane did not test:** X-2 and X-3 on CS; X-6; B as a dangling link, as a folder, or as a CS hard link; non-ASCII-case and NFC/NFD variants; a 0644 case-variant leftover; the flush write site; the timing hazard of `buffered_bytes` / `Full`.
- **Which `<lsw>` entries are this lane's.** I worked this out three ways: from `<ls>` naming them, from birth times at or after 22:18:06 (`rn/env.sh`), and from the tree paths the logs name.
  - Not this lane's: `rn/logs/final_{fmt,clippy,test}.log` (they name `worktrees/roster-notes`), `rn/53b2a7`, `rn/logs/final/`, `rn/logs/rows/`, `*_roster*`, `prop_*`, `red_base.log` (born before this lane started).
  - So the folder is shared with lane ROSTER-NOTES.
- **Run-by-run table.** Each lane figure is marked SHOWN, LOOSE or UNSHOWN, with my fresh figure beside it.

| # | lane claim (`<ls>`) | files | mark | my fresh figure |
|---|---|---|---|---|
| 1 | cut from D | — | SHOWN | merge-base = D |
| 2 | Item 0 (2) at D, 193 listed / 188 / 0 / 5, "22:16–22:19" | `base_list`/`base_test` 22:18:17–22:19:32 | LOOSE (the counts are in the log; the start time is not) | D list 193 (`list_d.txt`): confirmed |
| 3 | Item 0 (3) stall, 5 runs, 2014–2018 ms | copy and target 22:20:14–22:20:58, no log | UNSHOWN | T1b: cut 2007–2023 ms over 40 runs: confirmed in kind |
| 4 | file-system kinds | `rn/tmp/_quarantine_*` | LOOSE | my own probe (section 0) |
| 6 | run.py at D, 107 RED | `base_red.out` 22:21:26–22:29:58 | SHOWN | not re-made (base rows not re-opened); 107 rows at D by program |
| 7 | neighbour (queue cut off) green, 2.05 s | `516972/BYHAND.log` | SHOWN (one run) | Y-2 green, 2011 ms |
| 8 | M122 red at `common/mod.rs:58` | `759d79/BYHAND.log` | SHOWN | R-122 red at `:58:5` |
| 9 | M122's opposite "same copy … ok" | 0 lines of `control_a_receiver` | UNSHOWN | R-122 unfiltered: control ok: confirmed |
| 10 | M126 on CS: T-a1, T-a2, T-a3 red | `ae2337/BYHAND.log` (:332, :287, :260) | SHOWN | R-126 CS: same three lines |
| 11 | Final (d) base unplanted all pass | `87fb85/BYHAND.log` | SHOWN | (B) Q/db CS 6 passed; tmpd T-a1 and T-a2 red as ruled |
| 12 | base + N07 / N26 / N33 planted red | `afeb1b` :32, `f64c37` :175, `f6305f` :222 | SHOWN | db1 :32:18, db2 :175:13, db3 :222:5 |
| 13 | "new tests at head", cut 2017 ms | no log | UNSHOWN | T1 and T1-CS green; T1b 2007–2023: confirmed |
| 14 | A1 twenty runs, 2006–2022 ms | no log | UNSHOWN | 40 of 40 green, 2007–2023 ms: confirmed in kind |
| 15 | run.py at head, 112 RED | `head_red.out` 22:39:27–22:48:26 | SHOWN | T2: 112 of 112 RED |
| 16 | frozen interface, 0 differences | `frozen_{base,head}.txt` | SHOWN as files | (I): 0 differences |
| 17 | fmt / clippy exit 0 | none of this lane's (the `final_*` logs are ROSTER-NOTES's) | UNSHOWN | T1: fmt 0, clippy 0: confirmed |
| 18 | Final (b) 26 binaries, 197 / 0 / 5 | `head_test.*`, warm target with no `Compiling` | LOOSE (provenance) | T1, from empty: 26 / 197 / 0 / 5: confirmed |
| 19 | `<a1>` runs | `ci_*.txt` 22:52:09–30 | SHOWN | — |
| 20 | `<ci>` left in place holding `kind/a` | `/private/tmp/rn-d7845f`, the only `rn-*` | SHOWN | — |

- Time line: the lane's heavy runs are disjoint by file times. ROSTER-NOTES's `final_*` runs (22:38:35–22:40:37) overlap lane row 15 in the shared folder, but in their own worktree and target. No target served two trees.
- The by-hand "from-empty" builds took 6.89–24.17 s. My own from-empty builds took 6.31–11.24 s (69 crates), so that speed is explained.

## (D) Scope: TESTED, no N1
- 9 paths, 727 lines added and 22 removed. The OWNED-pattern filter prints nothing (control D..M: 26 paths). Forbidden set: none. No test file that exists at D is changed except `identity_cli.rs`.
- All 16 protected sha256 lines are EQUAL (control `identity_file.rs`: differs). The blob-equal list (server.rs, state.rs, tls.rs, client.rs, relay_cmd.rs, identity_stdin.rs, both Cargo.toml, OUTPUT.txt) is EQUAL. The trees crates/coagent-relay/src, apps, scripts and crates/coagent-daemon are EQUAL; both controls differ.
- Part Z: `zeroiz` has no hit in either crate at H (control root Cargo.toml: 1).
- `run.py`:
  - The base lines are byte-identical and in order. One contiguous 16-line block follows M121 under `# lane RELAY-NOTES`, with M122–M126. The control (two base lines swapped) is reported.
  - 107 rows at D and 112 at H. All 112 anchors appear exactly once at H.
- `args.rs`: one hunk, inside USAGE.
- `identity_cli.rs`: one line, at `:769`. After folding, its new string equals USAGE and the README (True / True).
- `identity_file.rs`: hunks only at `+28`/`+33` (imports), `is_temp_name_of`'s body plus the one private `temp_name_base`, and `remove_leftovers` with its doc. No `pub` or `unsafe` added (controls: 10 `pub fn`; `lib.rs:5`).
- The README hunks sit under A3, the Bounds row and the Known limits. BACKLOG at D (426,922 B) is a byte prefix of BACKLOG at H (433,999 B); control reported.
- Section-3 confirmations:
  - No `COAGENT_TOOLS` or `tools/tmp` in either crate (control env.sh: 9).
  - run.py's one `git` is the message at `:374`.
  - Process starters as the brief lists them; no UnixListener.

## (P) The property: TESTED, no N2 or N3 from inputs
- Probe `qrn_probe.rs` is byte-identical in Q/p0 (D) and Q/p1 (H). Builds from empty took 7.64 s and 6.31 s (69 `Compiling` lines, naming the p0/p1 trees). CS runs compiled nothing.
- Kinds printed: Q/tmpd `case-INSENSITIVE`, CS `case-sensitive`. A non-UTF-8 name `a\xff` gets `Illegal byte sequence (os error 92)` on both kinds, so no file system here accepts one.
- **Matcher:** 1,831,788 pairs (12 names × 152,649 candidates: every string to length 5 over `. - 1 2 a A t é`, plus generated `.<name>.tmp-<x>-<y>` shapes). 1,616 are true at each side. D and H outputs have one sha256 (`b8f4aa7d…`). Control (one answer flipped) reported.
- **File cases**, each with `remove_leftovers` then `load_or_create`. The identity file's bytes and (dev, ino) are unchanged in every case.
  - Every H answer equals the answer I wrote beforehand. The exception is `exact+variant` on CI, where the two leftover names cannot both exist.
  - H differs from D only where A4 (a) rules it:
    - CI, where the two spellings are one file: a 0600 case-variant leftover is removed (count 1); at 0644 the start is refused (`SuspiciousLeftover`).
    - CS hard link: the same.
  - Every other case is equal to D: exact names; non-ASCII-case and NFD variants (kept, and not examined at 0644); NFC exact; B as a link, a dangling link or a folder; P as a link (refused as before, leftover kept).
  - Cannot exist on CI: a hard-linked B; B a link, a dangling link or a folder with P a file; P a link to B with B a file.

## (M) Mutants: TESTED; three survivors, N2
Each mutant: its own copy and target. TMPDIR Q/tmpd (builds), then CS (no `Compiling`). Slot reads and logs are in STATUS; the logs are `m_<x>_{tmpd,cs}.log` and `p_px<n>_*.log`.

| id | clause attacked | expected red | tmpd | CS | grade |
|---|---|---|---|---|---|
| X-1a | a failed look-up counted as a confirmation (`:393` `_ => true`) | T-a2 :287 both; T-a1 CS :260 | T-a2 `rn_identity_notes.rs:287:5` "nothing confirms the leftover" | T-a2 :287:5, T-a1 :260:9 | killed |
| X-1 | B's metadata follows links (`:385`) | CS T-a3 :332 | survives (T-a3 SKIPPED) | T-a3 `:332:5` | killed (CS) |
| X-2 | the file's own metadata follows links (`:386`) | survives | 6/8/34/12/6 passed, EXIT 0 | same, EXIT 0 | **SURVIVES; outcome moves (px2), N2** |
| X-3 | (dev, ino) comparison deleted (`:391`) | survives | all pass, EXIT 0 | all pass, EXIT 0 | **SURVIVES; outcome moves (px3), N2** |
| X-4 | B's regular-file test → `true` (`:389`) | equivalent | all pass | all pass | EQUIVALENT (px4: 0 DIFF, matcher equal): Note |
| X-5 | the file's regular-file test → `true` (`:390`) | equivalent | all pass | all pass | EQUIVALENT (px5: 0 DIFF, matcher equal): Note |
| X-6 | `is_temp_name_of` accepts a case variant (`:342` `.is_some()`) | survives | all pass | all pass | **SURVIVES; matcher answer moves on 756 pairs (px6), N2** |
| X-7 | second number not required to be digits (`:356`) | `the_leftover_pattern_is_exact` | `tests/identity_file.rs:319:9` (`.relay.identity.tmp-1-2x`) | same | killed |
| X-8 (mine) | matcher back to exact-only (`:357` `base == name`) | tmpd T-a1/T-a2; CS survives | T-a2 :301:9, T-a1 :251:9 | all pass | killed (CI) |
| X-9 (mine) | guard `:349-351` deleted | `the_leftover_pattern_is_exact` | `src/identity_file.rs:349:29` "mid > len" | same | killed |
| Y-1 | write timeout ignored at `server.rs:539` and `:586` | A1 (a) red `common/mod.rs:58` | (a) FAILED `:58:5` "timed out waiting for: the receiver is cut as a slow reader"; (b) ok | — | as expected |
| Y-2 | queue cut off (`state.rs:135` → `{}`) | A1 (a) green | (a) ok, 2011 ms; (b) ok | — | as expected (timeout path) |
| Y-3 | timeout ignored at the flush site `:586` only | survives (AFTER-BLIND [DR] too) | (a) ok, 2019 ms | — | reported: the flush site is not what cuts |
| Y-4 | `server.rs:542` timeout answer → `Protocol` | A1 (a) red | (a) FAILED `:58:5`; (b) ok | — | as expected: the cut is the send-site timeout |

- **px2 (X-2), on CS:** `RELAY.IDENTITY` is a symbolic link to a regular `relay.identity`, with `.relay.identity.tmp-1-2` beside it.
  - At 0600: H keeps the leftover (removed 0), then refuses the link. X-2 **removes it (removed 1)**, then refuses.
  - At 0644: H refuses for the link only. X-2 **refuses with SuspiciousLeftover** after examining a leftover the rule says to skip.
  - CI: no difference.
- **px3 (X-3), on CS:** two different regular files, `relay.identity` and `RELAY.IDENTITY`.
  - At 0600: H keeps the leftover. X-3 **removes it**.
  - At 0644: H goes on (Loaded, 0). X-3 **refuses the start**.
  - `exact+variant.B-other`: H removes 1 and X-3 removes 2.
  - CI: no difference. On CI the inode comparison can never be false.
- **px6 (X-6):** the file cases show 0 DIFF, because `remove_leftovers` calls `temp_name_base`, not `is_temp_name_of`. The matcher table differs from H on **756 pairs, each false → true**, for example `.A.tmp-1-2` for `a` and `.RELAY.IDENTITY.tmp-…` for `relay.identity`. The diff is in `match_p1_vs_px6.diff`. `is_temp_name_of`'s only caller at H is `tests/identity_file.rs:305`.

## (B) The new tests at D: TESTED, Final (d) confirmed
Q/db = D plus the three rn_ files (`cmp` silent each). The build log in target Q/tdb shows `Compiling coagent-relay|cli v0.0.1 (/private/tmp/qrn-82c0fc5/db/…)`.

| tree | file | tmpd (CI) | CS |
|---|---|---|---|
| db | rn_identity_blob | 1 passed | 1 passed |
| db | rn_slow_reader | 2 passed (7.20 s) | — |
| db | rn_identity_notes | 4 passed, 2 FAILED: T-a1 `:251:9`, T-a2 `:301:9`; SKIPPED: non-UTF-8 and T-a3 | 6 passed (non-UTF-8 SKIPPED) |
| db1 (M123) | rn_identity_blob | FAILED `rn_identity_blob.rs:32:18` "a CR LF version-3 first line was accepted" | — |
| db2 (M124) | rn_identity_notes | N26 `:175:13` "the start went on past a leftover it could not remove (Loaded, 0 removed)", plus T-a1 and T-a2 as at the base | N26 `:175:13` only |
| db3 (M125) | rn_identity_notes | N33 `:222:5`, plus T-a1 and T-a2 as at the base | N33 `:222:5` only |

## (S) Suites and red script
- **T1** (Q/h, target Q/th, TMPDIR Q/tmpd; 01:47:52–01:49:09):
  - `command -v cargo` = `/private/tmp/qrn-82c0fc5/tools/cargo/bin/cargo`; `rustc 1.100.0 (0ef1bc386 2026-11-09)`.
  - `STEP fmt exit 0`, `STEP clippy exit 0`, `STEP relay-cli exit 0`, `STEP list exit 0`.
  - 80 `Compiling` lines, naming `/private/tmp/qrn-82c0fc5/h/…`. 24 `Running` + 2 `Doc-tests` = 26 binaries; 202 listed; **197 passed, 0 failed, 5 ignored** (the sum of the `test result:` lines).
  - 5 `panicked at` lines, all at `support/mod.rs:238`, inside `the_key_scan_finds_a_key_printed_on_purpose` (the scan's own control; the test passes; meant).
  - Warnings: `unused workspace dependency rand_core` ×3 (cargo manifest; present at D).
  - SKIPPED on CI: T-a3 and non-UTF-8.
  - Lists: **H − D = exactly the 9 new tests; D − H = ∅** (D 193, H 202).
  - T1-CS: rn_identity_notes 6 passed (T-a3 runs and passes; non-UTF-8 SKIPPED), no `Compiling`.
- **T1b:**

| build | runs | passed | ms per run | min / median / max |
|---|---|---|---|---|
| Q/h → Q/th | 20 | 20 | 2012 2010 2018 2016 2013 2013 2016 2012 2009 2011 2016 2014 2016 2013 2015 2013 2018 2016 2021 2023 | 2009 / 2014.5 / 2023 |
| Q/h2 → Q/th2 (fresh, 66 `Compiling` lines) | 20 | 20 | 2022 2013 2017 2015 2019 2013 2016 2007 2012 2023 2010 2021 2010 2010 2007 2011 2009 2014 2012 2013 | 2007 / 2013 / 2023 |

  No red, so there was nothing to repeat alone.
- **T2** (run.py whole in Q/c, target Q/tc; 02:10:54–02:19:33):
  - 112 rows, every one `[RED        ]`. M122–M126 are each caught by their own test.
  - Final lines: `sources restored byte-for-byte`, `red controls: ALL RED`, `exit 0`.
  - sha256 of Cargo.lock and the 20 `src/*.rs` files: EQUAL before and after.
  - The binaries ran under Q/tc: run.py's cargo inherited `CARGO_TARGET_DIR=Q/tc`, and `Q/tc/debug` holds them.
- **(R)** each row's mutation alone:

| row | row filter | file / opposite | verdict |
|---|---|---|---|
| M122 | (a) FAILED `common/mod.rs:58:5` | control ok | own check; opposite green |
| M123 | FAILED `rn_identity_blob.rs:32:18` | control assert `:18` passed before it | own check; opposite green |
| M124 | `:175:13` tmpd and CS | only N26 fails; `leftover_temporary_files_are_removed_at_the_next_start` ok | own check; opposite green |
| M125 | `:222:5` tmpd and CS | `stdin_with_nothing_written_exits_within_the_deadline` and `…_reader_gives_up_at_the_deadline` ok | own check; opposites green |
| M126 | T-a2 `:287:5` tmpd and CS | tmpd: only T-a2; CS: T-a2, T-a1 `:260:9`, T-a3 `:332:5`; T-a1 on CI ok | own check; opposite (CI) green |

## (I) Frozen interface: TESTED, 0 differences
- `coagent` built at D (Q/td) and at H (Q/th). Environment: `PATH=/usr/bin:/bin HOME=Q/home`, stdin `/dev/null`, working folder `Q/ifc/wd` (the app uses `/`). Each start got SIGTERM after 3 s.
- Default form and the app's form (twice, with an identity file in a 0700 folder):
  - every stdout prefix is EQUAL;
  - exit 0 after SIGTERM on both;
  - `url: wss://127.0.0.1:<port>/v1` on both;
  - `fingerprint: sha256:<hex>` ends at the value;
  - the second start prints `identity: saved, loaded …` with the same fingerprint (D `168e6148…`, H `9f8acd5f…`).
- Control (one prefix changed) reported. No key material in the banner.
- Note: the first run of `ifc.py` failed to parse (an f-string on this python3, which is older than 3.12) before any binary ran. I fixed my script and re-ran it.

## (W) Claims
The absolute words never / every / only / always / nothing / all in the added lines were found by program: 36 lines (`words.txt`). Each is judged below, or is a code identifier.

| # | sentence | evidence | verdict |
|---|---|---|---|
| W1 | README Bounds: "only names of the pattern … compared as bytes; … examined only when the file system confirms … (both regular files, same device and inode)" | code `:383-398`; (P) | TRUE as a statement of the code. Two of its clauses are held by no test (X-2, X-3) |
| W2 | README Known limits: removal "when the file system confirms that the two spellings are one file …"; "non-ASCII … or Unicode normalisation … still not matched … fails safe" | (P) | TRUE |
| W3 | README hard-link bullet: "refused with "could not link the new identity file" and nothing is left behind" | `TempFile::drop` `identity_file.rs:328-332` removes the temp file on the error return | TRUE by reading (the coordinator's words; not run, so listed in NOT checked). The removal is best-effort (`let _ =`) |
| W4 | O-1: "… is an access-control entry, and `ls -l` then shows `+` or `@` after the permissions" | `o1.log`: every file made here carries `com.apple.provenance`, which cannot be removed. `ls -l` shows `@` for an ACL file, for an xattr-only file and for a plain file; `+` never appears | first half TRUE; second half does not show an ACL: **finding against the coordinator** |
| W5 / W6 | `remove_leftovers` and `temp_name_base` docs | code, (P) | TRUE |
| W7 | module doc `identity_file.rs:18-21` "removes leftover files of exactly that pattern" (unedited line) | case variants are now also removed | NARROWER than the code: Note |
| W8 | BACKLOG R-4 [x] entries (rule; "case-insensitive branches did not run", then the [x] saying they ran; base red, M126 red) | (P), (B), (R) | TRUE (read together, append-only) |
| W9 | BACKLOG A1: "kernel buffers up to 4 MiB …, 12 MiB … stalled the relay's writes; the cut came between 2006 and 2022 ms (twenty runs …)"; "M122 turns (a) red, disabling the queue cut by hand leaves (a) green" | T1b 2007–2023 ms; Y-1 red; Y-2 green | confirmed in kind and size (RULED 10): no finding. The 4 MiB buffer figure was not measured by me (NOT checked) |
| W10 | `rn_slow_reader.rs:14-15` "Every await on a client is bounded, so a mutation can only fail a test, never hang it"; `:63` "Every await on a client goes through this" | `start`, `make_channel`, `attach`, `relay.shutdown()` and `SERIAL.lock()` are awaited unbounded (`:119-128`, `:170-179`, `:186-195`); `common/mod.rs` `attach`/`make_channel` send without a timeout | WIDER: Minor |
| W11 | `rn_slow_reader.rs:183` "… watched for longer than test (a) needs to cut, are never cut" | a 5 s watch | WIDER ("never" over 5 s): Minor |
| W12 | run.py row texts naming opposites | (R) all green | no finding (AFTER-BLIND RULED 4 (b)) |
| W13 | rn_identity_notes module doc "made 0700 … removed by it, also on panic" | CS after all runs holds only my `kindtest` | TRUE |
| W14–W16 | BACKLOG hard-link [x], N07/N26/N33 [x], help-text [x], commit bullets | as above | TRUE |

- **Landing sentences** (`<lb>` `:266-271`):
  - (i) "drops a computer that stops reading, after the set wait, without disturbing anyone else": TRUE by T1b, Y-1, Y-2 and test (a)'s bystander and second-channel asserts.
  - (ii) "Three small gaps … now covered by tests": TRUE (B, R).
  - (iii) "describes a Mac access-control entry exactly as the Mac prints it": the `ls -le` half is TRUE; the `ls -l` half is not (W4). I would sign: "The help text now shows what a Mac access-control entry looks like in `ls -le`."
  - (iv) "fixed (R-4 (a))": the code is TRUE, but two of the fix's three conditions are untested. I would sign: "The letter-case rule is in the code; two of its conditions still need a test."
  - Known limits: TRUE as stated.
  - Lane STATUS landing (iv), "both kinds of file system run": true of the runs, but neither kind holds the inode clause.

## AFTER-BLIND weighings
- **(a) The rule.** No input of mine makes H act against `<lb>` A4 (a), on either disk. No lane test holds the device-and-inode condition (X-3), the "file's own spelling not followed" condition (X-2) or the matcher's case answer (X-6).
  - X-2: survives on tmpd and CS; moves on CS.
  - X-3: survives on tmpd and CS; moves on CS.
  - X-6: survives on both; moves the matcher on 756 pairs.
  - X-4 and X-5 are EQUIVALENT. X-1a, X-1 (CS), X-7, X-8 (CI) and X-9 are killed.
- **(b) Nothing else changed.** Exact names are equal to D. `is_temp_name_of` is equal on 1,831,788 pairs. The frozen interface shows 0 differences. Every D test still exists and passes (T1).
- **(c) A1.**
  - 40 of 40 green, cut at 2007–2023 ms.
  - Y-1 red at its own wait; Y-2 green (2011 ms), so the queue path is not what cuts. Shown by construction plus controls, as `<lb>` A1 (c) rules: no finding.
  - Y-3 green and Y-4 red: the cut comes from the `ws.send` site (`server.rs:539`/`:542`), never from the flush site. This matches the AFTER-BLIND [DR].
- **(d) The reds.** The R table above; (B) confirms Final (d); T2 shows 112 of 112.
- **(e) The words.** The W table. O-1 (W4) is against the coordinator. W10 and W11 are Minors against the lane. Landing (iii) and (iv) are rewritten above.
- **(f) The lane's evidence.**
  - The run-by-run table: rows 3, 9, 13, 14 and 17 are UNSHOWN; rows 2, 4 and 18 are LOOSE. My fresh runs confirm each, so each is a Note (RULED 9).
  - The shared folder: a finding against the coordinator, and a Note against the lane's STATUS, which never says so.
- **(g) `<a1>`.**
  - It allowed one 0700 folder `/private/tmp/rn-<6 hex>` as TMPDIR for three runs.
  - The lane made `/private/tmp/rn-d7845f`. It is the only `rn-*` there, holds only `kind/a`, and its runs ran 22:52:09–30 (logs `ci_*.txt`, which print `case-INSENSITIVE`).
  - `<a1>` on disk was born 22:57:34, after those runs: a Note against the coordinator's record.
- **(h) Merge.**
  - Q/mg tree ids equal the real D, H and M trees (b60bc50a…, f812687e…, cd704273…).
  - The merge conflicts in `BACKLOG.md` only. Resolved M-first by program: M's file is a byte prefix of the result, plus H's 17 lines.
  - Merged tree, target Q/tmg (02:20:29–02:22:15): `Compiling … (/private/tmp/qrn-82c0fc5/mg/…)`, 26 binaries, 197 passed, 0 failed, 5 ignored, EXIT 0.
  - A Note for the merge-in addendum.

## Findings against the lane
1. **Blocker, N2: X-3 survives.**
   - Where: `crates/coagent-cli/src/identity_file.rs:391`. The `(dev, ino)` comparison is held by no test.
   - Repro: in a copy of H, delete line `:391` and run `cargo test -p coagent-cli --locked --offline` with `TMPDIR` on a case-sensitive disk. It is all green. My probe case `B-otherfile.P-file` (two different regular files `relay.identity` and `RELAY.IDENTITY`, `.relay.identity.tmp-1-2` at 0600, start with `RELAY.IDENTITY`) then removes the other file's leftover.
   - Fix: add a test in `rn_identity_notes.rs` (CS branch) with exactly that input. Assert removed 0 and the leftover kept; at 0644, assert the start goes on. Add a red row whose mutation deletes the comparison.
2. **Blocker, N2: X-2 survives.**
   - Where: `identity_file.rs:386`. `symlink_metadata(path)` not following links is held by no test.
   - Repro: change it to `fs::metadata(path)`. Every lane test passes on both kinds. Probe `P-symlink-to-B.B-file` on CS: the leftover is removed (0600), or the start is refused as suspicious (0644).
   - Fix: add a CS test where `RELAY.IDENTITY` is a link to a regular `relay.identity`, with a case-variant leftover. Assert the leftover is kept (removed 0) and the start refused for the link. Add a red row.
3. **Blocker, N2: X-6 survives** (AFTER-BLIND RULED 11 (a)).
   - Where: `identity_file.rs:342`. `is_temp_name_of`'s exact-name answer is held by no test.
   - Repro: change it to `temp_name_base(..).is_some()`. All tests pass. `is_temp_name_of(".RELAY.IDENTITY.tmp-1-2", "relay.identity")` becomes true (756 pairs move).
   - Fix: add a case-variant "no" input to a matcher test in a lane-owned `rn_` file, because `tests/identity_file.rs` exists at D and is not the lane's to edit. Add a red row.
4. **Minor:** `rn_slow_reader.rs:14-15` and `:63`. "Every await on a client is bounded … never hang it" claims more than the code does. Repro: `git show H:crates/coagent-relay/tests/rn_slow_reader.rs | grep -n '\.await'` lists `attach`, `make_channel`, `start`, `shutdown` and `SERIAL.lock` awaited unbounded. Fix: bound them, or say "every receive is bounded".
5. **Minor:** `rn_slow_reader.rs:183`. "are never cut" covers a 5 s watch. Fix: say "are not cut within 5 s".
6. **Note:** X-4 and X-5 are EQUIVALENT (the inode equality implies one file type).
7. **Note:** `identity_file.rs:18-21` (unedited module doc) says "exactly that pattern", which is now narrower than the code.
8. **Note (RULED 9):** the lane STATUS figures UNSHOWN or LOOSE (rows 2, 3, 4, 9, 13, 14, 17, 18) are each confirmed by my fresh runs.
9. **Note:** the lane STATUS never says its scratch folder `tools/tmp/rn/` is shared with ROSTER-NOTES.
10. **Note:** Y-3 survives. M122 and its tests cover only the send site; a stall at the flush site (`server.rs:586`) is untested. Reported, not graded.
11. **Note, pre-existing machinery:** run.py counts RED without checking which line failed. Every new row is shown on its own line here, by (R).

## Findings against the coordinator
- **O-1** (`<lb>` `:261`; USAGE, README, pinned string): "`ls -l` then shows `+` or `@`" does not let a user see an ACL. On this Mac every file carries `com.apple.provenance`, so `ls -l` prints `@` with or without an ACL, and `+` never appears. Words I would sign: "… is an access-control entry. `ls -l` alone cannot show it: it prints `+` only for a file with an ACL and no extended attribute, and `@` for any extended attribute, which most files here have."
- **The shared prefix `rn`:** both lane briefs gave it, so two lanes wrote in one scratch folder.
- **`<a1>`** was born 22:57:34, after the lane acted on it (a record Note).
- **The N2 bound "at most 2"** (check brief section 5) against AFTER-BLIND RULED 11 (a): that ruling makes a third survivor NO GO. I report all three. The cap does not change the verdict.
- **Literals I corrected:**
  - (G): the brief's form fails at the first `merge` ("local changes … BACKLOG.md") because the scratch repo's work tree is empty. Corrected once with `checkout -f h`.
  - (T1): I added `-- --nocapture` to the test step to capture SKIPPED lines. No counts change.
- **`<lb>` contradicts itself:** it says to cut from `origin/main` and also (ruling 1) to cut from `D`. The later ruling binds.
- **My own deviations:**
  - One read-only Bash call began with `cd /private/tmp/qrn-82c0fc5` in my own shell (23:57). Nothing was written.
  - I missed the "before first use" `ls -la CS` and took the first listing after (P), at 00:05.
  - After the compaction, I re-read the brief and AFTER-BLIND only at 02:23, after (M) to (G) had run. They had changed at 00:15. I re-checked every ruling then, and none changes a result above.

## Merge readiness
The merge is ready after the fix list. The only conflict is `BACKLOG.md` (append at the end on both sides), resolved M's block first. The merged tree passes 197 / 0 / 5. That is a Note for the merge-in addendum (RULED 5).

## For the owner, in plain words
- When your app hosts a relay with a saved key, nothing you see changes: the same startup lines, the same address and fingerprint, and the same saved key on every start.
- What changed: if a start was killed mid-save on a Mac disk, the stale temporary copy is now cleaned up even when its name differs only in capital letters. That happens only when the Mac confirms it really belongs to your key file.
- The relay now has a test, passed 40 times out of 40, showing that it drops a computer that stops reading after the set wait (about 2 s in the test) without disturbing anyone else.
- **Still not protected:** three parts of the new clean-up rule have no test that would catch them being broken later. Your key file itself is never at risk from them. A broken check could make a stale temporary copy be deleted, or a start be refused, in unusual cases on case-sensitive disks, and one helper's answer could change. The fix is three small tests.
- **Nobody has seen:** the relay on Windows, on FAT or exFAT or network disks, or across a real network. Nor has anyone seen the key wiped from memory, which is later work.

## NO GO: closed fix list
1. **X-3 / N2:** `crates/coagent-cli/src/identity_file.rs:391`.
   - Repro: delete the line; `TMPDIR=<case-sensitive dir> cargo test -p coagent-cli --locked --offline` is green.
   - Fix: a CS test with two different regular files under the two spellings and a 0600 case-variant leftover, start with the other spelling: assert the leftover kept and removed 0. Plus a run.py row deleting the comparison.
2. **X-2 / N2:** `identity_file.rs:386`.
   - Repro: `symlink_metadata(path)` → `metadata(path)`; the same command is green.
   - Fix: a CS test where the given spelling is a link to the regular file, with a case-variant leftover: assert it kept and the start refused for the link. Plus a red row.
3. **X-6 / N2:** `identity_file.rs:342`.
   - Repro: `== Some(name.as_bytes())` → `.is_some()`; all tests green.
   - Fix: assert `!is_temp_name_of(".RELAY.IDENTITY.tmp-1-2", "relay.identity")` in an `rn_` test. Plus a red row.

Nothing else blocks.

## What was NOT checked
- Part Z (absent at H, as allowed).
- FAT, exFAT and network file systems, including the README hard-link sentence: read, not run.
- Non-UTF-8 names: no file system here accepts one (os error 92 on both kinds), so the lane's test only SKIPs.
- Windows; the desktop app and the daemon running the relay; a relay across a real network.
- Any lane landing on `main` after 23:48:54.
- The "kernel buffers up to 4 MiB each way" figure.
- The second reader's findings file, read only as the AFTER-BLIND summarises it.
- `rn/tmp/_quarantine_*` contents.

## Space and re-runs
- `du -sh /private/tmp/qrn-82c0fc5`: @@DUQ@@
- `ls -la CS` at the end (02:23):
```
drwx------@   3 kamilkreiser  staff    96 12 Dec 01:49 .
drwxr-xr-x@ 298 kamilkreiser  staff  9536 11 Dec 23:49 ..
drwxr-xr-x@   4 kamilkreiser  staff   128 11 Dec 23:49 kindtest
```
- `du -sh CS`: 8.0K. It holds only section 0's `kindtest/a` and `kindtest/A` (2 bytes each); every test folder was removed by its own test. Left in place; I removed nothing.
- After a restart empties /private/tmp, every result above would need a re-run to be inspected again: the trees, targets and the large matcher tables (sha256 and sizes in `LARGE_OUTPUTS_sha256_size.txt`). The logs I read are already in the evidence folder. The verdict rests on them and needs no re-run unless H changes.
