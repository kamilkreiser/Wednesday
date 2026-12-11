AFTER-BLIND FILE for the QA-RELAY-NOTES check (from Friday, 2026-12-11, sent `23:47` AEDT). Its brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_QA-RELAY-NOTES_check_brief.md`. Do NOT read before your BLIND LIST is in your STATUS. Write in STATUS the clock time you first opened this file.

Everything below is a reading, a claim or a question; none is a finding until your check shows it. Marks: [RAN] = run by this file's drafter (read-only git, `ls`, `stat`, `grep`, `shasum`, `diskutil info`, `df`; no build, no test) on 2026-12-11 between 23:10 and 23:40 AEDT (`git ls-remote origin main relay-notes` at 23:10:41: `H` and `main` = `M`); [READ] = read at source by this drafter with git read verbs at `H` = `82c0fc50eaa856ffae1d835ba94c738d100c7e54` (or at `D` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, `M` = `82617aeec08413eade5180d3596ca2eebd44e22b`, named), or of a file in `<lsw>` by the Read tool or `grep`; [ST] = from `stat` of a file in `<lsw>`, `<ci>` or `<bd>` (birth and change times, `%T`, the drafter's own read); [DR] = this drafter's expectation, not run; [REASONED] = worked out from code read at `H`, not run; [S] = the lane's STATUS `<ls>`, a CLAIM; [LB] = the lane brief `<lb>`; [SR] = the lane brief's second reader. No writer of this file built or ran anything. `<bd>`, `<ls>`, `<lsw>`, `<ci>`, `<lb>`, `<a1>`, `<reg>`, `Q`, `CS` as the brief names them. All `path:line` below are at `H` unless named.

## 0. The three weakest places, plainly (this drafter's; each is detailed below and is yours to confirm or reject)
1. **The letter-case rule's tests do not hold two of its conditions.** No lane test has, at the moment the cleanup runs, both spellings present as two different regular files, or the file's own spelling as a symbolic link. So a mutant that drops the device-and-inode comparison (your X-3), or follows links at the file's own spelling (X-2), leaves every lane test green on BOTH kinds of file system [REASONED, section 4]. M126 drops all three conditions at once, so its red cannot show either. Also (second reader, REASONED from `crates/coagent-cli/tests/identity_file.rs:303-321`, read at `H`): no test feeds the public matcher a case variant, and `remove_leftovers` no longer calls `is_temp_name_of`, whose only caller at `H` is that test. So X-6 survives every test on both kinds and moves only `is_temp_name_of`'s answer on a case variant (section 4; RULED item 11). On top, the lane observed the case-insensitive half only in one 29-second set of three runs under `<a1>` (section 3).
2. **The lane's run evidence is thin in places.** Five STATUS figures have no log in `<lsw>`: the Item 0 (3) stall measurement, the twenty A1 runs, M122's opposite, Final (b)'s `fmt` and `clippy`, and "new tests at head". The scratch folder `tools/tmp/rn/` is shared with lane ROSTER-NOTES, and `rn/logs/final_*.log` are that lane's. `<a1>` on disk was born five minutes after the lane acted on it (section 3).
3. **"That path and not the queue path" rests on construction plus one by-hand run.** The test asserts nothing about which path cut (the lane says so, and an open BACKLOG entry records it). M122 covers one of the two write sites. Several committed sentences use "measured" or "stalled", and those sentences rest on unlogged runs. `run.py`'s new rows each name an "opposite", but none of those opposites is run by `run.py` (sections 4, 5).

## 1. The order, and what the lane had to deliver
`<lb>` (read in the blind part; it binds as the promise), in short:
- **Item 0:** base figures: counts, the stall figure, `run.py` whole at the base, the file-system kinds, the protected sha256.
- **A1:** a black-box slow-reader test, `rn_slow_reader.rs`. The queue path is made impossible by construction, and the proof is the pair M122 red plus the by-hand neighbour green.
- **A2:** tests that kill N07, N26 and N33 (`rn_identity_blob.rs`, `rn_identity_notes.rs`).
- **A3:** O-1's sentence in `USAGE`, the README and the one pinned string.
- **A4 (a)** (R-4 (a)): byte comparison, plus a case-variant leftover confirmed by its inode. Tests T-a1 to T-a3 and a non-UTF-8 test.
- **A4 (b), (c):** stated limits (R-2 (b), R-3 (a)), with one README bullet for (c).
- **A5:** rows M122 to M126.
- **A6:** the BACKLOG appends.
- **The cut:** the second-read ruling 1 (`<lb>` `:298`) has the lane cut from `D` itself, not from `origin/main`. The lane did so [S `:9-10`]; `git merge-base M H` = `D` [RAN].

**Part Z (G23)** (`<lb>` `:155-160`) would wipe the relay's TLS key, its exported blob and the CLI's read buffers on drop: `zeroize.workspace = true` in both crates' `Cargo.toml`, two `Cargo.lock` lines, the holders in `tls.rs`, `identity_file.rs:307-310` at `D`, `identity_stdin.rs` and `relay_cmd.rs`, a source-type test, a red row and words. It is "done ONLY when an addendum from the coordinator says so". **No such addendum exists, and `H` holds none of it:**
- `Cargo.toml`, `Cargo.lock`, both crates' `Cargo.toml`, `tls.rs`, `identity_stdin.rs` and `relay_cmd.rs` are blob-equal at `D` and `H` [RAN].
- `git grep -c -i zeroiz` over both crates at `H` gives no hit (control: 1 each in the root and the crypto `Cargo.toml`) [RAN].
- `identity_file.rs`'s hunks are at `D` `:27`, `:31` and `:340-366`, none in Z2's `:307-310` [RAN `diff -U0`].
- `<a1>` ends "Part Z still waits for its own addendum" [READ].

Part Z left unbuilt is not a finding.

**`<lb>` contradicts itself in small ways:**
- Its first paragraph says to cut from `origin/main`. Ruling 1 after the second read says to cut from `D` (the later ruling binds).
- Its frozen-list and protected-list paths are held by other lanes this round ([SR] F14).

**`<a1>` was not second-read** (its line 1). It allowed exactly:
- one folder `/private/tmp/rn-<6 hex>/`, mode 0700, as `TMPDIR`;
- shown case-insensitive first (else `STOP Q6`);
- three runs: `rn_identity_notes` at head and at the base copy `rn/87fb85`, and M126 by hand at head;
- `ls -la` of the folder before and after, the folder left in place;
- one appended BACKLOG line.

What the lane built on it: section 3, row 17.

## 2. The second reader's findings on the lane brief (by path)
`<bd>/2026-12-11_coagent_RELAY-NOTES_second-reader_findings.md` (read it whole if you wish; its 26 replace blocks were folded into `<lb>` before issue). The findings that bear on this check, two lines each:
- **F1:** a channel has 8 slots, so A1 has six senders, a receiver and a bystander.
  As built: `rn_slow_reader.rs:28-29`.
- **F2:** as first drafted, the N26 test stayed green under its own row M124; an existing identity file makes it red.
  As built: `rn_identity_notes.rs:160-166`. The lane's by-hand base-plus-M124 copy is red at `:175` [READ `rn/f64c37/BYHAND.log`].
- **F3:** the cleanup runs before the load or create (`identity_file.rs:522` before `:523`), so a leftover with no file to confirm it is KEPT.
  F3 also notes that a "different existing file" under the other spelling cannot exist on a case-insensitive file system. That is why M126's red test is T-a2.
- **F4:** `is_temp_name_of` keeps its `&str` signature (a forbidden test pins it), the new matcher is private, and no run.py anchor may appear twice.
  As built: `identity_file.rs:341-358`. Anchor counts are in your (D).
- **F5 (asked: can the fix remove a key file?):** reasoned NO, provided `symlink_metadata` and "both regular files" are required.
  This is the safety argument for X-1, X-2, X-4 and X-5. The tests do not hold all of it (section 4).
- **F6:** the receiver in A1 should be a raw TLS stream that never reads, with no blind acknowledgements first. The queue is then bounded by 6 × P under `validate`.
  F6 also says the bound "queue ≤ buffered" was not compared in bytes (NOT ESTABLISHED there).
- **F7:** the relay exposes no per-connection queue figure, so A1 (c) can assert nothing.
- **F8:** the flake and hang sources: `write_timeout` 2 s, only the 10 s ceiling asserted, senders drain, tests serialised.
- **F9:** the FROZEN list was widened (url and fingerprint parses, the guard's line, the app's SIGKILL and reap).
  These are the items of your (I).
- **F14:** STOP Q1 and the protected list name paths that other lanes hold. This led to the ruling "cut from `D`".
- **F17:** Part Z inert until the coordinator's word. Confirmed above.

## 3. The lane's runs, against the clock (from `<ls>` [S], with this drafter's [ST] times)
**The sleep:**
- Every lane time below is after 22:13 on 2026-12-11.
- The first file of this lane in `<lsw>`, `rn/env.sh`, was born 22:18:06 [ST].
- The commits: `d6113dd` 22:32:31, `ab868f0` 22:39:16 (`BACKLOG.md` only), `82c0fc5` 22:52:47 (`BACKLOG.md` only); author date = committer date, one parent each [RAN].
- No run spans 18:27:18 to 19:14:31.
- `<ls>` `:3` says "Started 22:16".

**The shared folder:** `<lsw>` = `tools/tmp/rn/` is also lane ROSTER-NOTES's scratch folder [READ `STATUS_ROSTER_NOTES.md` `:30`, `:36-37`, `:40`, `:52`, `:57`, `:63`, `:66-70`].
- That lane's line `:67` says `rn/logs/` "also holds files I did not write … another seat appears to write there".
- Entries that are ROSTER-NOTES's, not this lane's: `rn/53b2a7/`, `rn/logs/final/`, `rn/logs/rows/`, `logs/red_base.log` (born 22:11:35, before this lane started), `logs/head_{A,B,C}_roster.log`, `logs/list_base_roster.txt`, `logs/list_base_deps*.txt`, `logs/list_head_coagent-*.txt`, `logs/prop_*`, `logs/props_preC.log`, `logs/reach_base.json`, and `logs/final_fmt.log`, `final_clippy.log`, `final_test.log` (they name `worktrees/roster-notes`: 3 and 34 hits; 0 hits for `relay-notes`, `coagent-relay` or `coagent-cli` in `final_clippy.log`) [RAN].
- `<ls>` never mentions the sharing.
- Both lane briefs gave the prefix `rn` (`<lb>` `:208`, `:284`; ROSTER-NOTES's brief not read): **a finding against the coordinator** (the coordinator's own ruling, for the record). You establish which files in the shared folder are this lane's (from `<ls>`, from the file times against `<ls>`'s times, and from the tree paths the logs name; the list above is this drafter's, yours to confirm) before you rest anything on one.

| # | lane run [S] | `<ls>` lines | times [S] / [ST] | tree, target | what the files show |
|---|---|---|---|---|---|
| 1 | cut from `D` | `:5-14` | — | worktree | consistent with `git merge-base` [RAN] |
| 2 | Item 0 (2) `--list` and tests at `D` | `:34-60` | [S] 22:16–22:19; `logs/base_list.*` 22:18:17–22:18:39, `logs/base_test.*` 22:18:39–22:19:32 | worktree, `rn/target-wt` (born 22:18:17) | logs exist. `:14` says the first cargo runs went through a subshell `cd` before `--manifest-path`; any such run left no log. The start time is LOOSE |
| 3 | Item 0 (3) stall, five runs at P = 2 MiB | `:62-73` | no times but "load ~9.7 at 22:19". Copy `rn/d38572` born 22:20:14; its `tests/rn_stall_measure.rs` born 22:20:45; `rn/target-stall` born 22:20:45, last changed 22:20:58 | `rn/d38572`, `rn/target-stall` | **no log of the five runs anywhere in this lane's entries** [RAN `ls`, `grep`]. The window from the file's birth to row 6's start is 41 s, for a from-empty build and five runs. UNSHOWN |
| 4 | Item 0 (5) file-system kinds | `:75-79` | — | — | `rn/tmp/_quarantine_case_T_44263` etc. [RAN `ls`]. `:307` discloses one folder made in the system `$TMPDIR` (outside `coagent/`, before `<a1>`) and then moved in |
| 5 | Item 0 (6) protected sha256 | `:81-82` | `rn/protected.txt` 22:21:47 | — | — |
| 6 | Item 0 (4) `run.py` at `D` | `:84-197` | `logs/base_red.out` 22:21:26–22:29:58; `base_red.time` holds both clocks and the lock sha256 `cd92a00c…` [READ] | `rn/e319bf` (born 22:21:21), `rn/target-red` (born 22:21:27) | 107 `[RED` lines [RAN `grep -c`]. No other heavy run of this lane falls inside it |
| 7 | Part A drafted | — | `rn/drafts/` (four files plus `backlog_append.md`) born 22:25:59, changed 22:29:35 | scratch | written while row 6 ran, before Item 0's last line `:197`. `<lb>` `:3` forbids only worktree edits then |
| 8 | "CLI tests at head", "new tests at head" | `:207-208` | none | worktree, `TMPDIR=rn/tmp` (case-sensitive) | **no log** (Final (b) `head_test.*` is 22:49, row 15). UNSHOWN |
| 9 | by hand: neighbour, M122, base unplanted, N07/N26/N33 planted at base, M126 | `:210-220` | copies born, in this order: `516972` 22:33:08, `759d79` 22:33:18, `87fb85` 22:33:55, `afeb1b` 22:34:24, `f64c37` 22:34:39, `f6305f` 22:34:48, `ae2337` 22:35:03; each `BYHAND.log` written 9–29 s after its copy | each copy, its own `target`; `byhand.py` runs `cargo +1.100.0-aarch64-apple-darwin test --locked`, cwd the copy [READ] | sequential, no overlap. Each log shows the full dependency list compiled and `Compiling coagent-relay v0.0.1 (<copy>/…)`, with `Finished … in` 6.89, 7.67, 24.17, 13.47, 7.34, 7.04, 8.19 s [READ]. That is fast for from-empty builds of these two crates; your own from-empty figures give the comparison. **M122's opposite "same copy" (`:215`): `759d79/BYHAND.log` holds only the (a) test ("1 filtered out"; 0 hits for `control_a_receiver`) [RAN]: UNSHOWN.** M126 on the case-sensitive volume: T-a1, T-a2 and T-a3 red at `:260`, `:287`, `:332` [READ] |
| 10 | A1 twenty runs | `:230-231` | [S] 22:36–22:38 | worktree | **no log found** (`first send` 0 hits in `head_test.out` and `head_red.out`; no other file) [RAN]. UNSHOWN |
| 11 | `run.py` at head | `:255-271` | `logs/head_red.out` 22:39:27–22:48:26 | `rn/be3c43` (copy of `ab868f0`, `REDHEADHEX` 22:39:22), `rn/target-redhead` (born 22:39:27) | 112 `[RED` lines; `ALL RED`, `exit 0` [RAN]. Overlapped only by rows 12 and 13 (light) |
| 12 | frozen interface | `:243` | `logs/frozen_{base,head}.txt` 22:40:16–22:40:34 | base binary `rn/87fb85/target/debug/coagent` (`D` plus two test files); head binary `rn/target-wt/debug/coagent` | — |
| 13 | names scan | `:246-247`, `:329` | `logs/scan.txt` 22:41:14; `scan2.txt` 22:53:00 (after `82c0fc5`) | — | — |
| 14 | Final (b) `fmt`, `clippy` | `:250-251` | none of this lane's | — | **no log of this lane's** (the `final_*` logs are ROSTER-NOTES's, above). UNSHOWN |
| 15 | Final (b) `--list` and tests | `:252` | `logs/head_list.*` 22:49:01–22:49:12; `logs/head_test.*` 22:49:12–22:50:09 | worktree, `rn/target-wt` | 26 `test result:` lines. `head_test.err`: `Finished … in 0.15s`, no `Compiling coagent-` line [RAN]: the binaries were built by an earlier run in that target. The crates are identical at `d6113dd` and `ab868f0` [RAN `diff --name-only`]. LOOSE as provenance |
| 16 | Q5 asked | `:312-316` | after row 15 | — | — |
| 17 | `<a1>` runs | `:318-331` | `rn/CIDIR` 22:52:01; `logs/ci_head.txt` 22:52:09–22:52:11, `ci_base.txt` 22:52:11–22:52:21, `ci_m126.txt` 22:52:21–22:52:30 | `<ci>` = `/private/tmp/rn-d7845f` (0700; holds only `kind/a`, 0 bytes, 22:52 [RAN `ls -la`]) | see the next paragraph |

**Row 17, `<a1>`'s file times:**
- **`<a1>` as it stands on disk was born 22:57:34** [ST], three seconds after Friday's commit `1bfbb5f` (22:57:31) that holds it. The on-disk blob equals the committed blob `325a142f…` [RAN `hash-object`, `rev-parse`].
- So the file as it now exists came into being after the lane's runs (22:52:01–22:52:30), after its commit `82c0fc5` (22:52:47) and after its STATUS was last written (22:53:26 [ST]).
- The lane's STATUS names `<a1>`'s terms exactly (`rn-<6 hex>`, 0700, `STOP Q6`). The text most likely existed earlier under another inode, but the files cannot show when the lane could first read it.
- A Note against the coordinator's record, not a finding against the lane.

**So:** nothing spans the sleep, and the lane's heavy runs did not overlap each other (rows 6, 9, 11, 15 are disjoint by file times). What the times put in question:
- (i) five UNSHOWN figures (rows 3, 8, 10, 14 and M122's opposite in row 9);
- (ii) the shared folder;
- (iii) the speed of the by-hand from-empty builds;
- (iv) `<a1>`'s birth after its use.

Your (P), (M), (B), (S), (R) and (I) replace every one of them.

## 4. This drafter's readings of the diff (git read verbs at `H`, `D`, `M`)
**Scope [RAN numstat].** Nine paths, all OWNED as ruled:

| path | added / removed |
|---|---|
| `BACKLOG.md` | 17/0 |
| `crates/coagent-cli/README.md` | 11/6 |
| `src/args.rs` | 4/3 |
| `src/identity_file.rs` | 43/12 |
| `tests/identity_cli.rs` | 1/1 |
| `tests/rn_identity_notes.rs` (new) | 362/0 |
| `crates/coagent-relay/red-controls/run.py` | 16/0 |
| `tests/rn_identity_blob.rs` (new) | 34/0 |
| `tests/rn_slow_reader.rs` (new) | 239/0 |

The three new files are mode 100644 [RAN `--summary`]. All 16 protected sha256 lines are EQUAL at `H`; the control on `identity_file.rs` reports a difference [RAN]. Part A's blob-equal list is equal [RAN]. The tree ids of `crates/coagent-relay/src`, `apps`, `scripts` and `crates/coagent-daemon` are equal at `D` and `H` [RAN].

Hunks:

| file | hunks [RAN `diff -U0`] |
|---|---|
| `args.rs` | `@@ -20,3 +20,4` (inside `USAGE`) |
| `identity_cli.rs` | `@@ -769 +769` |
| `run.py` | `@@ -285,0 +286,16` |
| `README.md` | `@@ -49,2 +49,3`, `@@ -80 +81`, `@@ -86,3 +87,7` |
| `BACKLOG.md` | `@@ -2267,0 +2268,17` |
| `identity_file.rs` | `@@ -27,0 +28` (`use std::ffi::OsStr;`), `@@ -31,0 +33` (`OsStrExt`), `@@ -340,9 +342,16`, `@@ -352,0 +362,6`, `@@ -360,2 +375`, `@@ -365 +379,2`, `@@ -366,0 +382,16` |

**The letter-case code [READ `identity_file.rs:341-397`].**
- `is_temp_name_of` (`:341-343`) is now `temp_name_base(candidate.as_bytes(), name.as_bytes()) == Some(name.as_bytes())`.
- `temp_name_base` (`:347-358`) strips `.`, splits at `name.len()`, strips `.tmp-`, and requires digits on both sides of the first `-`. It returns the base when `base.eq_ignore_ascii_case(name)`.
- The old body split at the first `-` the same way. The two are equal on every `&str` input [REASONED]; your (P) public-matcher probe settles it.
- `remove_leftovers` compares bytes (`:375-381`). For `base != name` it computes `confirmed` (`:384-394`): `symlink_metadata(dir.join(base))` and `symlink_metadata(path)` both `Ok`, both `is_file()`, and `(dev, ino)` equal; otherwise `continue` (`:395-397`). An exact name takes the old path. The checks `:400-417` and the removal `:420-445` are unchanged.
- `load_or_create` cleans up before it looks at `path` (`:522` before `:523`).

**What each lane test holds of the rule [REASONED from `rn_identity_notes.rs:229-337`]:**
- **On a case-insensitive file system**, `dir.join(base)` and `path` always name the same inode when the file exists. The inode comparison can never be false there, so the case-insensitive branches of T-a1 and T-a2 cannot see it.
- **On a case-sensitive file system:**
  - T-a1 (`:236-269`) starts with `RELAY.IDENTITY` while only `relay.identity` exists, so `symlink_metadata(path)` fails and the entry is skipped by the "both succeed" clause.
  - T-a2 (`:277-310`) has no file under any spelling at its first start.
  - T-a3 (`:316-337`) makes the OTHER spelling a symbolic link, so `a.is_file()` is false.
  - None has both spellings as two different regular files, and none makes the file's OWN spelling a link.
- Hence:
  - **X-3 (inode comparison dropped) survives every lane test.** An input that moves an outcome: on `CS`, `relay.identity` and `RELAY.IDENTITY` as two different regular files, `.relay.identity.tmp-1-2` at 0600, start with `RELAY.IDENTITY`. `H` keeps it (removed 0); X-3 removes it (removed 1, plus the stderr line). With the leftover at 0644, `H` goes on, while X-3 refuses the start (`SuspiciousLeftover`).
  - **X-2 (the file's own metadata follows links) survives.** An input: on `CS`, `RELAY.IDENTITY` a link to a regular `relay.identity`, the same leftover, start with `RELAY.IDENTITY`. `H` skips the leftover, then refuses the linked path at load. X-2 removes the leftover first, then refuses.
  - **X-4 and X-5 are EQUIVALENT given the inode comparison**: one inode cannot be both a regular file and a link or folder.
  - **X-1 is killed by T-a3 on `CS` only**: following the other spelling's link confirms, so the leftover is removed and `:332` fails.
  - **X-6 survives** (second reader, REASONED; the drafter had written "caught" [DR]). `the_leftover_pattern_is_exact` (`crates/coagent-cli/tests/identity_file.rs:303-321`, pre-existing, read at `H` by the second reader) has no case-variant input in its "no" list (`:308-318`); no lane test calls `is_temp_name_of`; its only caller at `H` is that test (`git grep -n is_temp_name_of` at `H`: the definition `identity_file.rs:341`, the test `:305`, two `BACKLOG.md` lines; at `D` also `remove_leftovers`, `:365`). An input that moves an outcome: `is_temp_name_of(".RELAY.IDENTITY.tmp-1-2", "relay.identity")` is false at `D` and `H` and true under X-6. No product path at `H` calls the matcher, so no file, refusal or count moves. RULED item 11 grades it.
  - **X-7 is killed** by the same test's "no" inputs `.relay.identity.tmp-1-` and `.relay.identity.tmp-1-2x` (`:310`, `:312`) [REASONED, second reader].
  - **X-1a** (a failed look-up of either spelling taken as a confirmation) should be killed by T-a2's first start on both kinds (`rn_identity_notes.rs:287`) and by T-a1's case-sensitive branch (`:260`) [REASONED, second reader].
- **Effect, for weighing:** the app always gives one spelling, `relay.id` (`<lb>` R-4 (b) record). No key FILE is touched by any of these mutants; what moves is the removal of a stale temporary key copy, or a start refused or let on. RULED item 3 grades it.
- On a case-insensitive disk, the lane's runs under `<a1>` are the only lane evidence for the confirmed branch (row 17). On a case-sensitive disk, rows 8 and 9.

**The new tests [READ whole].**
- **N07** (`rn_identity_blob.rs:15-34`): a control first (the exported blob loads), then the CR LF v3 line refused as `UnknownVersion` with its text. M123's mutation makes `:32` panic [READ `rn/afeb1b/BYHAND.log`].
- **N26** (`rn_identity_notes.rs:151-183`): `Created`, then the leftover planted, the folder made 0500, the start refused with "remove the leftover temporary file", the leftover still there, the file's bytes and inode unchanged. Uid 0 is skipped. The restore guard is `Mode0700` (`:75-81`).
- **N33** (`:210-227`): `ThenSilent` hands out 1000 bytes and then parks its thread forever (`:194-198`; a parked thread remains until the test process ends). The 2 s deadline sits inside a 10 s timeout.
- **Non-UTF-8** (`:343-362`): skips when the file system refuses the name. APFS refuses on both kinds [S `:208`, `:324`; your (P) confirms].
- **The scratch** (`:40-72`): under `std::env::temp_dir()`, 0700, removed on drop after giving folders 0700 back.

**A1 [READ `rn_slow_reader.rs` whole; `server.rs:539-542`, `:586-589`; `state.rs:132-135`].**
- **`Limits`** (`:31-61`): `write_timeout` 2 s; `out_queue_bytes` = `out_queue_total_bytes` = 7 × P with P the default `pair_max_bytes`; `out_queue` 7 × `pair_max_frames` + 64; every rate budget 2^40; idle 120 s and message deadline 60 s; `validate()` asserted, and 6 × P < `out_queue_bytes` asserted.
- **Test (a)** (`:117-180`):
  - the receiver is turned into its raw TLS stream and held (`:130`);
  - each of six senders sends `fit + 1` frames and must get `Full` (`:137-148`);
  - `buffered_bytes` = 6 × fit × `max_frame_bytes` asserted (`:149-153`);
  - `wait_until` (10 s, `tests/common/mod.rs:50-59`) for one more `slow_reader` cut;
  - the time printed;
  - the connections fall by one; the deltas are exactly `["slow_reader+1"]`;
  - the bystander and a sender exchange a frame; a second channel's two clients exchange a frame.
- **Test (b)** (`:184-239`): the same senders send `fit` frames each (not `fit + 1`) to a receiver that reads and acknowledges every frame, then sleep 5 s, then assert no cut and no lost connection.
- **The path.** Two write sites answer `SlowReader` on timeout, `ws.send` (`server.rs:539`) and `ws.flush` (`:586`); the queue cut is `state.rs:135`. M122 replaces only the `:539` timeout.
  - The lane's by-hand M122 copy goes red at `tests/common/mod.rs:58` after 10.08 s [READ `rn/759d79/BYHAND.log`], so the stall is at the `send` site.
  - Your Y-3 (flush only) should then stay green [DR]. Your Y-1 (both sites) is the "timeout disabled" control `<lb>` W-4 asks for.
  - The neighbour (queue cut off) is green once, 2.05 s, `rn/516972/BYHAND.log` [READ]: SHOWN for that one run under a load near 10 [S `:72`]. Your Y-2 makes it again alone.
- **What (a) shows only by construction:** that queued bytes stay under the cap ([SR] F6 marks "queued ≤ buffered" unmeasured in bytes). The test asserts nothing about the path. The file's module doc (`:4-10`) and the BACKLOG open entry say so: accurate.
- **"Every await on a client is bounded"** (module doc `:14-15`): `attach` and `make_channel` call `c.send(…)` and `c.close()` without a timeout (`tests/common/mod.rs:129-154`, `:159-168`). `connect` has 5 s (`:42-46`) and `expect_ok` uses `recv_timeout` [READ]. This is narrower than the doc says, and the risk is small, since those frames are sent before any stall.
- **The first-send-to-cut figure** is printed, not asserted (`:159-160`). On the timing, see section 5.

**`run.py` [READ `:299-381`].**
- RED = a non-zero exit, a `test … FAILED` line, and (when the row gives a filter) a failed test whose name contains the filter (`:327-346`). It does NOT check which line failed.
- It keeps no per-row log (it captures cargo's output and prints the status and "caught by").
- It rewrites the edited source and `Cargo.lock` in `finally` (`:348-350`) and compares digests at the end (`:357-377`). `--only` exists (`:353-355`). It calls no git.
- **Each new row's "opposite" is in its text only:**
  - M122's filter `a_receiver_that_stops_reading` leaves `control_a_…` out;
  - M126's filter `an_unconfirmed_leftover` leaves T-a1 out;
  - M124's and M125's opposites are pre-existing tests in other binaries;
  - only M123's control is inside its own test (`rn_identity_blob.rs:18`).
- The lane ran M126's opposite on a case-insensitive disk (`ci_m126.txt`: T-a1 ok [S], log present [ST]) and claims M122's (row 9: no log). Your (R) runs each opposite unfiltered.

**The words [READ].**
- **The BACKLOG A1 entry** (`BACKLOG.md:2268` at `H`): "measured on loopback (macOS, kernel buffers up to 4 MiB each way), 12 MiB toward a receiver that never reads stalled the relay's writes; the cut came between 2006 and 2022 ms (twenty runs in a row at the lane's head; machine shared with other builds)". "Stalled the relay's writes" is inferred from the cut, not observed. The range rests on row 10 (no log). Check brief RULED 10 grades it.
- **The A1 module doc** (`:12-14`) says the same in looser words ("about 2 s").
- **The BACKLOG A4 (a) entry** says the case-insensitive branches "did not run (see the open entry below)". The `[x]` line appended after `<a1>` says they ran. Append-only keeps both: read together they are true.
- **The README hard-link bullet** (`README.md:92-93`) says "the start is refused with "could not link the new identity file" and nothing is left behind". By the code it is true on the refusal path: `TempFile` is dropped on the error return at `identity_file.rs:491`, and the guard is `:473` [READ `:462-495`; the guard's `Drop` NOT read]. It was not run on such a file system. BACKLOG says "not run"; the README does not.
- **O-1's sentence** (README `:49-51`, `USAGE` `args.rs:20-23`, pinned string `identity_cli.rs:769`): "`ls -l` then shows `+` or `@` after the permissions". On macOS `@` marks extended attributes and `+` marks an access-control list. Which one `ls -l` shows when a file has both is what your (W) probe settles [DR]. These are the coordinator's words (`<lb>` `:261`).
- **The "Bounds" row** (`README.md:81`) and the "Known limits" bullet (`:87-91`) state the rule as the code has it [READ]. "(both regular files with the same device and inode, as on a case-insensitive file system such as macOS APFS by default)" is accurate.

**Merge [RAN].**
- `main` = `M`, five commits after `D`, lane WIZARD: 27 paths. The only path both sides touch is `BACKLOG.md` [RAN `comm`; control: the lane's own list against itself gives 9].
- Both append at the file's end, so expect a textual conflict in `BACKLOG.md` only [DR]. `M` also changes `apps/desktop/Cargo.lock` (in `<lb>`'s protected list): not the lane's, and not a conflict.

**What I would attack first:**
1. X-3 and X-2 on `CS`, with your (P) inputs above; X-6 with your public-matcher probe.
2. Y-1 and Y-2, each alone.
3. Your 40 A1 runs.
4. Each new row's opposite, unfiltered.
5. O-1's sentence against `ls`.
6. The five UNSHOWN figures, made again.

## 5. What in the lane's STATUS reads false or loose against the diff and the files (this drafter's; confirm or reject each)
- **"P = 2 MiB (the default) stalls … Five runs"** (`:64-71`): no log of the runs (row 3). The figures are plausible for the write-timeout path (cut ≈ `write_timeout` + the time to fill the kernel buffers). UNSHOWN.
- **"A1 twenty runs at head … 20 of 20 passed"** (`:230-231`) and the range quoted in BACKLOG: no log (row 10). UNSHOWN.
- **"M122's opposite, same copy … ok"** (`:215`): the copy's log holds no run of it (row 9). UNSHOWN.
- **Final (b) "`cargo fmt --all --check`: exit 0" and "clippy … exit 0"** (`:250-251`): no log of this lane's; the `final_*` logs in `rn/logs/` are ROSTER-NOTES's. UNSHOWN.
- **"New tests at head [RAN, TMPDIR=rn/tmp, case-sensitive]"** (`:208`): no log. UNSHOWN.
- **Item 0 (2) "RAN 22:16–22:19"** (`:34`): the logs start 22:18:17. LOOSE.
- **Final (b) test run** (`:252`): its log shows no compile (warm target). LOOSE as provenance; the counts are in the log.
- **Item 0 (5)** (`:307`): one folder made in the system `$TMPDIR` before `<a1>` existed (disclosed). The lane brief's "stay inside" rule is the project's: a Note.
- **"the tests make one 0700 folder each there and remove it themselves (also on panic)"** (`:314`) and "each test removed its own folder" (`:320`): consistent with `<ci>` holding only `kind/a` [RAN].
- **The two early `cd`s and one subshell `cd`** (`:12`, `:14`): disclosed. A Note.
- **Landing (iv)** (`:292`) "both kinds of file system run": true only of the lane's runs named in rows 8, 9 and 17; the inode clause is held by neither (section 4).

## 6. Weigh and report (each its own paragraph in the verdict)
- **(a) The rule.** Is there ANY input on which `H` removes, keeps, examines or refuses against `<lb>` A4 (a), on either disk? Name every condition no lane test holds, and what your X-2, X-3 and X-6 did on each `TMPDIR`.
- **(b) Nothing else changed:** exact names, `is_temp_name_of`, the frozen interface, every test that exists at `D`.
- **(c) A1:** your 40 runs, Y-1 to Y-4, and whether "that path, not the queue path" is shown or only argued.
- **(d) The reds:** each new row's own failing line and its opposite; the base re-makes of `<lb>` Final (d).
- **(e) The words:** every added sentence; O-1's sentence against `ls`; the landing sentences, struck and rewritten where wider.
- **(f) The lane's evidence:** your run-by-run table, with each lane run SHOWN, LOOSE or UNSHOWN and your fresh figure beside it; the shared folder.
- **(g) `<a1>`:** what it allowed, what the lane did under it, and its file times.
- **(h) Merge:** the trial merge and the merged tree's tests.

## RULED BY THE COORDINATOR (Friday, 2026-12-11; binding)
Items 1 to 11 bind as written. Items 4, 7 and 11 carried a second reader's change and were each written both ways; Friday ruled each at issue, having read this file, the check brief and the second reader's findings whole: item 4 = (b), item 7 = (b), item 11 = (a). In each, the option not chosen is marked STRUCK and is kept for the record only; it does not bind.
1. **NO GO grades** (as the check brief's section 5 and RULED; restated):
   - an input on which `H` acts against the ruled rule: NO GO;
   - a surviving, non-EQUIVALENT mutant on product code the lane changed that moves an outcome: NO GO (check brief RULED 3);
   - an outcome changed where `<lb>` promises none: NO GO;
   - anything outside OWNED: NO GO;
   - a lane test that does not go red on its own property under its named control: NO GO;
   - Y-2 turning A1 (a) red, and red again alone with the load read first: NO GO (A1 then measures the queue path; item 6);
   - a claim of protection beyond the code: NO GO; any other wider claim: Minor.
2. **No lane run is evidence:** as check brief RULED 9.
3. **The two letter-case survivors, if your runs confirm them** (X-3, X-2): NO GO (N2) per `<lb>` `:264` and check brief RULED 3: the lane's own new tests are blind to two clauses of the ruled rule. The fix is two tests on a case-sensitive disk (two different regular files; the file's own spelling a link) plus a red row each. The verdict states the effect plainly for the owner (no key file touched; the app uses one spelling).
4. **The rows' "opposite" texts not run by `run.py`.** RULED BY FRIDAY AT ISSUE: (b). `run.py` has no "must stay green" form (`<lb>` `:141`), and `<lb>` A5 asks each row to NAME its opposite (`:139`), not `run.py` to run it: a row text naming an opposite that `run.py` does not run is what the lane was told to write. (a) STRUCK, not binding (the drafter's: Minor against the lane (words about tests, not protection), unless your (R) shows an opposite red (then N4)). (b) **BINDS:** each row's opposite is judged by your (R) unfiltered run. Green under the row's mutation: no finding. Red under the row's mutation: the row's text is false, Minor against the lane (a row text is words about a test, not protection). The lane's STATUS claim of having run an opposite with no log behind it is RULED 9's Note. N4 only as check brief section 5 defines it (the row's own named test not red on its own line).
5. **The shared scratch folder `tools/tmp/rn/`.** A finding against the coordinator (two lanes given one prefix); a Note against the lane's STATUS for not saying so; no grade on the product. You establish which files are this lane's before resting anything on one (section 3).
6. **A1's "that path, not the queue path".** If Y-1 is red and Y-2 green (alone), the claim is shown by construction plus controls, as `<lb>` A1 (c) rules: no finding. If Y-2 is red, and red again alone with the load read first: NO GO (item 1). Y-3 and Y-4 are reported, not graded: say what each shows about which write site cut, beside the drafter's [DR] expectation for Y-3.
7. **The README hard-link sentence "nothing is left behind".** RULED BY FRIDAY AT ISSUE: (b). The bullet `README.md:92-93` is the sentence `<lb>` A4 (c) (`:138`) told the lane to write, word for word but for its capital letter, the added gloss `link(2)` in brackets and a colon for a semicolon: it is the coordinator's words. (a) STRUCK, not binding (the drafter's: true by your reading of the guard on every refusal path, a Note (not run, while BACKLOG says so and the README does not); false on a refusal path, N5 against the lane). (b) **BINDS:** judged as check brief RULED 7 judges the coordinator's words. False or wider on a refusal path: a finding against the coordinator, with the words you would sign. True by your reading: no finding, and "not run" goes in What was NOT checked. N5 against the lane only for words the lane added beyond `<lb>` A4 (c).
8. **O-1's sentence:** a wrong or wider sentence is a finding against the coordinator (check brief RULED 7), with the words you would sign; not against the lane.
9. **`<a1>`'s birth after its use:** a Note against the coordinator's record; not against the lane.
10. **Merge readiness:** a conflict only in `BACKLOG.md`, resolved `M`'s block first, is a Note for the merge-in addendum (check brief RULED 5).
11. **X-6, if your runs confirm that it survives** (the public matcher made to accept a case variant). RULED BY FRIDAY AT ISSUE: (a). (a) **BINDS:** NO GO (N2) by check brief RULED 3, whose outcomes include an answer of `is_temp_name_of`, which `<lb>` A4 (a) promises unchanged and which no lane test holds; the fix is a case-variant input in a test of the matcher, plus a red row. (b) STRUCK, not binding (Major: no product path at `H` calls the matcher (only a test does), so no file, refusal or count moves; the promise is unguarded by any test). Check brief RULED 3 stands as written, the matcher clause included. The verdict still states the effect plainly for the owner: no product path at `H` calls the matcher, so no file, refusal or count moves.

## NOT READ / NOT ESTABLISHED (this drafter)
NOT READ:
- `crates/coagent-cli/tests/identity_file.rs` beyond `the_leftover_pattern_is_exact` (`:303-321`, read by the second reader);
- `identity_cli.rs` beyond `:755-770` at `D`;
- `TempFile`'s `Drop`;
- `crates/coagent-relay/src/server.rs` beyond the timeout lines and `state.rs` beyond `:132-135`;
- `client.rs` (`into_raw_tls`);
- `tests/common/mod.rs` beyond `:25-59` and `:118-178`;
- the registry sources;
- every lane log in `<lsw>` but those quoted (`BYHAND.log` × 7 by `grep`, `head_test.*`, `head_red.out` tail, `base_red.time`, `head_red.time`, `final_clippy.log` head, `final_test.log` head);
- `rn/drafts/`, `rn/bin/*.py` but `byhand.py`;
- the lane worktree;
- ROSTER-NOTES's brief;
- `<lb>`'s `_DRAFT` and `_READ-ONCE` copies.

NOT ESTABLISHED:
- that X-2 and X-3 survive (REASONED only);
- that X-6 survives and that X-7 and X-1a are killed (REASONED by the second reader, section 4);
- what `ls -l` shows for a file with both an ACL and an extended attribute;
- whether a stall happens on this machine within the test's sizes when you run it;
- whether the by-hand from-empty builds were really from empty (their logs list every dependency compiled; their speed is unexplained);
- when the lane could first read `<a1>`;
- every [DR] line above.
