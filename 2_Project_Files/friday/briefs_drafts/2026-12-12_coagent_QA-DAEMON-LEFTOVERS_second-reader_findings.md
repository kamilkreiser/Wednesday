SEND WITH THESE CHANGES

# Second reader's findings: the QA-DAEMON-LEFTOVERS check pair (for Friday)
Read on 2026-12-12 with git read verbs at `H` = `cf0e2be…`, `D` = `d3f9f3f…`, `M` = `82617ae…`, plus `ls`, `du`, `df`, `od`, `grep` and `sed` on the briefs, the lane's STATUS and the counter script. No cargo, no build, no test, no fetch. Marks: READ = I read it at source; RAN = I ran a read-only command and quote its output. Every change is a REPLACE BLOCK at the end of this file. A script applied the blocks in order to the two candidates (each old text asserted to occur exactly once when applied) and wrote `DL_check_brief_final.md` and `DL_after_blind_final.md`, so the blocks and the finals match. No `[OPEN` or `[DRAFT` mark is left in either final (asserted by the same script). Both `<hh:mm>` placeholders are untouched, one in each file.

## Friday's rulings, applied
- O-1 (a): the OPEN mark is struck in RULED 1. The second series of the F-F row is added to the never-cut list (blocks 32, 33).
- O-2 (a): RULED 2 now carries the 16 rows (16 again by my own count: RAN `grep -c` over the script at `H`), the one-sentence verdict line, and a grade for older rows of the subset (blocks 34, 35). The verdict section also names the sentence (block 30).
- O-3 (a): RULED 4 is rewritten as an outcome table with four rows (block 37). Each outcome gets exactly one grade. The table splits first on whether `H` shows any green (none, or one or more). With greens at `H`, it splits on whether the rule calls `H` higher. If it does, it splits on whether the second series repeats it. "Higher" is one-sided, so the BASE going green and the head not falls in row 1 (a Note, with `D`'s greens kept for the owning lane). `D` higher with some green at `H` falls in row 2 (Major). The two pieces the table needs, the direction and what counts as a repeat, are now part of the rule the check fixes blind (blocks 3, 12).
- O-4 (a): already as drafted (blind part: `<a1>`, `<a2>`; after it: `<a3>` to `<a5>`). No change.
- O-5 (a): already as drafted, with the floor in cell (F). Blocks 3 and 12 widen what the blind list must fix.
- O-6 (a): already in (G) and RULED 5. No change.
- O-7 (a): (I) now says debug builds, beside the result and in the verdict (block 22).
- O-8 (a): in AFTER-BLIND RULED 3, completed with ADDENDUM-3's condition 2 and the c4 to c9 controls in the check's form (block 43).
- O-9 (a): written into RULED 3 (block 36). (P) gains the probe that can show it (block 20).
- O-10 (b): new check-brief RULED 8 (block 38's tail). It is excepted in N2 (block 26) and in (I) (block 23), and recorded in (P) (block 19). On the AFTER-BLIND side: §0 item 2, §5 Items 3/4, §8 (c), RULED 6 (blocks 39, 40, 42, 43). The drafter's sentence "so by its words yes" is gone.
- O-11, O-12, O-14 (a): already as drafted. No OPEN mark is left on them.
- O-13: the AFTER-BLIND's RULED section is completed from the rulings and from ADDENDA 1 to 5 themselves (block 43). The DRAFT line is struck.

## Findings (numbered as the blocks cite them)
1. **Major, check brief: the blind-part build and (T1) contradict each other.** Section 1 lets the check build `Q/h` in `Q/th` during the blind part. (T1) then says "`Q/th` made new and empty first", which cannot be done: nothing may be removed (section 7, "remove no file"). The two blind-part build commands were also given only in part ("the same with `cargo test -p coagent-daemon --no-run`" has no `--manifest-path`, `--locked` or `--offline`) and named no log, yet those logs are the only ones that will show `Compiling coagent-daemon` for later runs in `Q/th` and `Q/td`. Source: candidate `:40`, `:96`, `:150`. READ. Blocks 1, 11.
2. **Major, check brief: (R2) did not say that the red variable must be set for the TEST command too.** If `COAGENT_RED_DN` is set for the bins build only, the test command rebuilds the crate clean (`build.rs:370` `cargo::rerun-if-env-changed=COAGENT_RED_DN` at `H`, READ), and every row would read green for a false reason. (F) states this for its own runs; (R2) did not. READ. Block 15.
3. **Major, check brief: three mutant orders could not be carried out as written, and four edits were behaviours, not edits.** (a) The anchor rule "`grep -c -F` = 1" fails for X-8: its anchor `self.ensure_own_relay(false).await;` occurs twice at `H` (`engine.rs:3450`, `:3502`, READ). (b) "`diff -r` shows that hunk only" fails for X-1 (a move), X-5 (two places) and X-8 (two calls). (c) X-5, X-9 and X-10 named a behaviour. X-9 needed a new flag, which as a struct field would be several hunks. Each is now an exact edit against lines read at `H`: `relay_child.rs:433-446`; `engine.rs:2548-2549`, `:1515`, `:1092`, `:3096-3098`, `:3196`; `Engine::connected` `:1479-1481`. X-9 is now a one-hunk function-local static. READ. Blocks 16, 17.
4. **Major (ruling O-3), check brief: the F-F grade had gaps.** The drafted RULED 4 gave no grade when `D` shows more greens than `H` while `H` has some, left "repeats" undefined, and did not put the second series on the never-cut list. The second series is now also ordered in (F)'s report, before the bisect. READ. Blocks 13, 33, 37.
5. **Major, check brief: cell (F)'s rule left open four things the grade depends on.** These are the direction, the side equality falls on, whether the 5 `Q/tffh2` runs count in `H`'s rate, and what counts as a repeat. It also left open whether a run may be set aside for its load. The cell now makes the check fix all four in its blind list. Every run starts under the slot rule. No run made is ever set aside for its load, only for being void, and a void run is replaced in the same place of the order. READ. Blocks 3, 12.
6. **Major, check brief: (G)'s trial merge could not be carried out as written.** The three commits are made with `--work-tree=<Q/d|Q/h|Q/m>`, so `Q/mg`'s own working tree stays empty and its index holds the last branch's tree. "Then on `h`: … merge" never checks `h` out, and creating or switching branches the usual way fails on what git sees as deletions. The order of the commits is now stated (`branch`, `symbolic-ref HEAD`, `add -A`, commit), followed by `checkout -q -f h` before the merge. This is REASONED from git's behaviour, not run. The tree-id proof stays as the guard. Blocks 24, 25.
7. **Minor, check brief: (PL) gave no command, and PL-1 gave no exact edit.** The cell itself did not say why the narrowed pattern cannot reach another seat. It now does. The relay's argv is `<coagent path> relay --listen …` (the guard's `Command::new(&coagent)` with `"relay"` first, `relay_child.rs` at `H` just before `:669`, READ), and the harness hands the daemon `bin("coagent")`, which is `Q/tpl1/debug/coagent` (`tests/common/mod.rs` `Run::start` `:194-210`, READ). The sibling relay is started from the same file with `relay` as its first argument (`tests/dl_orphan.rs:41-42`, READ). So the pattern `/private/tmp/qdl-cf0e2be/tpl1/debug/coagent relay` matches only processes started from that file. It does not match the guard (`coagentd relay-guard`, where the `d` breaks the match), the cargo line, or anything without the `Q` path. The cell now says relays of parallel `dl_orphan` cases in the same binary can also be hit. READ. Block 18.
8. **Minor, check brief: two RULED points gave two answers or none.** RULED 3 gave a timing-only survivor two grades: "moves no outcome you can build: Minor" and "at most Major". RULED 7 gave no grade for a lane figure marked SHOWN that the check's own run does not confirm. RULED 3's parenthetical "(X-1's pid-reuse window, X-2's wait)" also told the blind check which mutants are expected to survive. It is now generic. READ. Blocks 36, 38.
9. **Minor, check brief: (R1) and RULED 2 left the subset's older rows ungraded.** The subset runs both `seal_without_place` rows (F-F `:145`, V12 `:131`), plus `relay_orphan` `:44`, `orphan_on_guard_kill` `:64`, `pin_mismatch_dropped` and `identity_field_never_set`, all of which exist at `D`. N3's "as RULED 4 grades it" covered only F-F. The F-F and V12 rows are now reported beside (F), never counted in its series. Any other older row gets a grade path: re-run alone, then by hand at `D`. The script's final clean run tests `-p coagent-daemon -p coagent-mcp` (script `:361`, READ), so it is counted apart from (T1). READ. Blocks 14, 34, 35.
10. **Minor, check brief: section 5 wording.** N3 pointed every older row at RULED 4. N4 listed "a named opposite red" while RULED 2 grades that as Minor (contradictory). N6 would have graded a panic or warning caused by machine load as NO GO without a repeat. READ. Blocks 27, 28, 29.
11. **Minor, check brief: the trees and targets lists** gain the conditional `Q/dr`/`Q/tdr` that finding 9 needs. Blocks 7, 8.
12. **Minor, check brief: a wrong pointer.** Blind-list item 3 cited "FROZEN 4, `src/views.rs:58`". The line is in `apps/desktop/src-tauri/src/views.rs:58` (READ at `H`: `invitation_waiting: r["pairing"]["state"].as_str() == Some("waiting")`). The daemon crate has no `views.rs` (RAN `ls-tree`: 0, control `engine`: 1). It is FROZEN 7 that names that line. Block 2.
13. **Ruling O-9, check brief: (P) had no input that could move X-8's outcome.** It now kills the relay child by its pid in a live hosted session while a listener of the check's holds the port, and times `status`, at `H` and on `Q/tx8/debug`. Block 20.
14. **Note, check brief: the version string is now READ, not UNRUN.** Root `Cargo.toml` `[workspace.package] version = "0.0.1"`, and `crates/coagent-daemon/Cargo.toml` `version.workspace = true` at `H`. Block 9.
15. **Note, check brief: build prerequisites (attack point 1).** The names any daemon test passes to `bin(` at `H` are exactly `coagentd` (30), `coagent` (28), `coagent-mcp` (5) and `coagent-hook` (1) (RAN `git grep -h -o`). `coagentd` comes from `CARGO_BIN_EXE_coagentd`. Two helpers fail "not built": `tests/common/mod.rs:46-54` and `tests/p1p_support/mod.rs:44` (READ). A third, `tests/win_support/mod.rs:74-83`, belongs to the Windows tests and names only `coagent`. `tests/redirect_check.rs:137` uses `CARGO_BIN_EXE_coagentd` directly. A bins build precedes every cell that runs a daemon test: (S) T1 (the bins step comes before the test step), the D side, (F) (every run), the bisect, V12, (B), (R1) (the script builds bins per row, `:349`), (R2), (M), (PL) (now explicit), (T) on (S)/(B) targets, and (G). (P) and (I) run on (S)'s binaries. The F-F test needs `coagent`: its 256 sends are `ctl` process starts (`recovery_repro.rs:839-855`). Block 6.
16. **Note, check brief: disk (attack point 8).** Every target and work file is under `/private/tmp` and the brief says so: section 3, "One folder, `Q`, for EVERYTHING". It orders up to 25 from-empty workspace targets: 22 always, and `Q/tb1`, `Q/tb2`, `Q/tdr` only if called for. Each is needed under the inherited "never reused across trees" rule. The lane's own target is 1.9 GiB (RAN `du -sh`). At that size the 25 come to about 48 GiB of the 214 GiB free on `/private/tmp` (RAN `df -g`). The project drive takes only STATUS, the verdict and copied logs. A projection line is added; the floor rule is unchanged. Block 10.
17. **Note, AFTER-BLIND: section C items settled as far as reading goes** (attack point 3). (a) Can `connected` read true before the latch? `status`'s `connected` is `Machine::connected` (`recovery.rs:706-714`), which asks `live` and the peer's position, not `live_since`. `channel_proven` asks `live` and `live_since` (`:724-731`). Whether the position can be set while `live_since` is `None` is NOT ESTABLISHED. (b) Does the daemon accept an invite while an ended session exists? The refusal gate does not refuse it: `session_active` at `engine.rs:1687-1693`, `convener_relays` at `:1735-1741`, and no `self.sess = None` anywhere in `engine.rs` (RAN `grep -c`: 0; control `self.sess = Some`: 3). Whether that invite reaches a waiting pairing is NOT ESTABLISHED. (c) The version string: finding 14. (d) The `bin()` helpers: finding 15. Blocks 41, 44.
18. **Note, check brief: socket paths (attack point 7).** No path in the brief points a daemon socket or data folder at a long path. The harness socket is `Q/tools/tmp/m1-daemon/<8 hex>/<name>/ipc/daemon.sock`, which is 70 bytes plus the name (`Run::new` `tests/common/mod.rs:125-150`, READ). Daemon names in the tests are 1 character (RAN `git grep -o`). The unit tests' scratch (`datadir.rs:1278-1279`, `store.rs:839-840`, READ) makes no socket. `Q` is 24 bytes (RAN `wc -c`). The probe data root is renamed from `Q/x/` to `Q/v/` so it cannot be read as a mutant tree `Q/x<n>`. Blocks 4, 5.
19. **Minor, check brief: blind hygiene.** The capitalised "the JOINER's own" in (P) Item 11 pointed at a gap the AFTER-BLIND names (dl11a reads only the convener). It now reads "each role's own". Block 21.
20. **Ruling O-7:** block 22.
21. **Ruling O-10:** blocks 19, 23, 26, 38 (RULED 8), 39, 40, 42, 43 (RULED 6).
22. **Ruling O-2 and O-10 in the verdict section:** block 30.
23. **The RULED header and OPEN marks struck:** blocks 31, 32, 34.
24. **Ruling O-13:** block 43.

Findings with no block:
25. **Note: heavy_runs.sh (READ whole, 74 lines).** Every invocation in the brief matches the script's header. `bash …/heavy_runs.sh` with no argument prints one integer. Its `PATTERN` (`^(/bin/)?bash (scripts/(…|red-controls-[a-z-]+\.sh|…)…`) matches the red script as started in section 3 and (R1). In `( cd Q/c && VAR=… bash scripts/red-controls-daemon.sh )` the variables are environment, not argv, and the parent subshell does not match, so the job counts once. It does not count `cargo test` (the suites, the F-F series), which section 3 already treats as record-only.
26. **Note: pointers checked at source (attack point 2).** These were all confirmed: every `<lb>` range in "What this check covers" and section 5 (`:9-21`, `:75-86`, `:88-96`, `:107-194`, `:196-197`, `:199-231`, `:202`, `:205-229` (25 lines), `:233-249`, `:251-253`, `:266-267`, `:270-274`, `:276-283`, `:281`, `:285-289`, `:291-296`, `:293`, `:298-329`, `:331-332`, `:353-358`, `:94`, `:121`, `:355`, `:154-158`, `:354`, `:140`); `<a2>` `:4`, `<a3>` `:31` and `<a4>` `:17` for O-4; `scripts/env.sh` (keeps a set `CARGO_TARGET_DIR`); `tools_dir()` and `Run::new`; the red script's `LOGDIR` `:16`, 0 lines with `git` and 4 with `cargo` (RAN `grep -o -i -w -c`); `rust-toolchain.toml` channel `1.100.0`; `build.rs` prints `RED CONTROL BUILD` (`:259` for `COAGENT_RED_DAEMON`, `:394` for `COAGENT_RED_DN`); the F-F row at `D` `:145` and at `H` `:145`, with the test `ff_a_…` a top-level fn (`recovery_repro.rs:812`), so `--exact` with the bare name selects it; `recovery_repro.rs`, `recovery.rs`, `recovery_model.rs`, `tests/common`, `tests/rr_support`, `tests/p1p_support` blob-equal at `D` and `H` (RAN `rev-parse`); the toolchain folder present; `Q`, the verdict, the evidence folder and the check STATUS all absent (RAN `ls`); line 1 of `gate_GATE_BIND_verdict.md` holds U+2014 (RAN `od -c`); `<ls>`'s last two non-empty lines are `H` and `READY FOR QA DAEMON-LEFTOVERS`. In the AFTER-BLIND these code pointers were confirmed: `relay_child.rs:415-416`, `:418`, `:438`, `:441-442`, `:445`, `:490-500`, `:363`; `engine.rs:215-219`, `:1054`, `:1058`, `:1071-1122`, `:1515`, `:1542-1563`, `:1636-1639`, `:2523-2567`, `:3079-3101`, `:3193-3199`, `:3450`, `:3502`; `recovery_repro.rs:140-145`, `:820-824`, `:836-858`, `:869`; `build.rs:212-222` (names at `:214-222`), `:243`; the red script `:318-334`, `:131`, `:145`; `tests/common/mod.rs:275-297`; `dl_reconnect.rs:97-99`; `gr4.rs:403-406`; `recovery.rs:1749`, `:1822`; `docs/DAEMON.md` new section `:571-613`, §5 at `:614`; `<ls>` lines `:5`, `:41`, `:44`, `:59`, `:90`, `:92`, `:119`, `:147`, `:166`, `:173`, `:213`, `:215`, `:216`, `:264`, `:265`, `:320`, `:332`, `:339`, `:359`, `:362`, `:372`, `:376` (spot read). Fisher's figures in AFTER-BLIND §0 and §3 were recomputed by hand: 0.0277 one-sided, 0.0496 two-sided. None was found wrong.
27. **Note to Friday: time.** By the lane's own logs the work that may never be cut is long. The daemon suite takes about 33 minutes, the red subset plus its final suite about 60, the F-F series and its second series about 60, ten mutants and three plants each a from-empty build plus test files, and (G) another suite. On that record it likely exceeds five hours of work even with waits not counted. RULED 1 already says "past it, write in STATUS what is left and go on". REASONED; no change.
28. **Note: file names.** The blind part must be able to name the forbidden addenda, and their file names (`…_answer-Q10`, `…_answer-Q12`, `…_answer-Q12-again`) tell the check that STOPs Q10 and Q12 happened. No content leaks. No change.
29. **Note: the drafter's section E reaches the check brief only as blind-list questions** (items 4, 5 and 6 ask about the saved-port scope, a second identity change, and a "done" read before the latch). The probes (2.5 s and 3.5 s holds, two changes) are tests, not answers. The one predictive phrase was RULED 3's parenthetical (finding 8). No lane figure, lane commit, or coordinator reading of the lane's record is in the check brief (RAN `grep -o -i -c -F` for `7aacc09`, `e009752`, `5f1b881`, `d874c4a`, `STILL GREEN`, `19 of 20`, `5 of 24`, `Fisher`, `bx1`, `ffcmp`, `class (v)`: 0 each; control `RULED 4`: 8).
30. **Note to Friday, not in the pair: likely mutant outcomes.** X-3 looks EQUIVALENT by construction. When the guard exits within its 5 s, `pid_alive` of a relay the guard reaped is false, so dropping `killed` changes nothing unless a pid is reused. X-1 and X-2 are timing-only. This is REASONED from `relay_child.rs:418-457`, `:680-704`, and kept out of the check brief.

## NOT ESTABLISHED (second reader)
- Whether cargo replays a build script's `cargo::warning` (the `RED CONTROL BUILD` line) when the script does not re-run. The brief already makes the check find it in the build that made the target.
- Whether `Machine`'s peer position can be set while `live_since` is `None` (bears on dl11b and X-10).
- Whether an `invite` made while an ended session exists reaches a waiting pairing (the gate does not refuse it).
- That finding 6's git sequence runs as written: REASONED; the brief marks the form UNRUN, with one correction allowed.
- Whether `rec.relay_port` is set for a session hosted in this daemon's life, which block 25's X-8 probe needs (the check writes its expected answer first).
- The other check's IPC timeout tonight (Friday's word): not read.

## What I read
- **Whole:** the three candidates; the lane brief (359 lines); ADDENDA 1 to 5; `heavy_runs.sh`; the red script at `H` (375 lines, the rows and the loop read; `:1-60`, `:125-150`, `:250-375` printed); the lane diff of `relay_child.rs` and `engine.rs`.
- **In part:** the model check brief (`:1-128`; `:129-164` not read, since the candidate copies its sections 5 to 7); the model AFTER-BLIND (headings, `:240-288`); `tests/common/mod.rs` (`:1-320`, `:669-720`, `grep`); `recovery_repro.rs` (`:138-150`, `:805-880`, `grep`); `engine.rs` at `H` (`:1479-1490`, `:1680-1800`, the end of `drive`, `end_session`, `apply_peer_end_first`, `grep`); `recovery.rs` `:700-735`, `:1749`, `:1822`; `relay_child.rs` at `H` (`:300-375`, `:480-530`, `:640-704`); `build.rs` `:210-224`, `:368-372`, `grep`; `dl_orphan.rs` `:39-55`; `dl_reconnect.rs` `:94-100`; `gr4.rs` `:401-407`; `datadir.rs` `:1272-1284`; `store.rs` `:834-845`; `scripts/env.sh`; both `Cargo.toml`s (heads); `rust-toolchain.toml`; `.gitattributes`, `.gitignore`; `docs/DAEMON.md` headings; `apps/…/views.rs:56-59`; the lane STATUS (22 lines spot read, plus its tail); the `<lsw>` listing; `du` of `<lt>`.
- **Not read:** the drafter's helper files; `tests/aw_off.rs`; the dl test files beyond the lines named; the `BACKLOG.md` and `docs/*` diffs; `dn_cert.rs`; the lane's logs, harness and comparer; `<red>`; the app sources beyond `views.rs:56-59`; the QA-KNOWN-TOOLS brief.

## REPLACE BLOCKS (applied in this order; each old text occurs exactly once at the moment it is applied)

### BLOCK 1 (check brief; finding 1)
OLD:
~~~
The ONE kind of heavy run you may start during the blind part is (S)'s build steps (`cargo build --manifest-path <tree>/Cargo.toml --workspace --bins --locked --offline`, then the same with `cargo test -p coagent-daemon --no-run`) for `Q/h` in `Q/th` and `Q/d` in `Q/td`, one after the other, each under section 3's slot rule.
~~~
NEW:
~~~
The ONE kind of heavy run you may start during the blind part is (S)'s build steps for `Q/h` in `Q/th` and `Q/d` in `Q/td` (each target made new and empty just before its first build), one after the other, each under section 3's slot rule and with section 3's toolchain lines: `cargo build --manifest-path <tree>/Cargo.toml --workspace --bins --locked --offline`, then `cargo test --manifest-path <tree>/Cargo.toml -p coagent-daemon --locked --offline --no-run`, both with `CARGO_TARGET_DIR` set to that tree's target and both written to `Q/blind_build_h.log` or `Q/blind_build_d.log` (keep both: they are the logs that show `Compiling coagent-daemon` for later runs in those two targets).
~~~

### BLOCK 2 (check brief; finding 12)
OLD:
~~~
the values the app reads (FROZEN 4, `src/views.rs:58`)
~~~
NEW:
~~~
the values the app reads (FROZEN 4 and 7; `pairing.state` at `apps/desktop/src-tauri/src/views.rs:58`)
~~~

### BLOCK 3 (check brief; finding 5)
OLD:
~~~
(state now the rule of section 4 cell (F): the counts, the order, the test and the threshold that would make you call `H`'s rate of the F-F row different from `D`'s; it is fixed here and not changed later)
~~~
NEW:
~~~
(state now the rule of section 4 cell (F), every part that cell's "Your rule" lists: the counts, the order, the test, its threshold and the side equality falls on, the direction, whether the `Q/tffh2` runs count, and what a repeat is in RULED 4's second series; it is fixed here and not changed later)
~~~

### BLOCK 4 (check brief; finding 18)
OLD:
~~~
the harness keeps each daemon's socket at `<run folder>/<name>/ipc/daemon.sock` and says so (`tests/common/mod.rs` `Run::new` comment [READ]).
~~~
NEW:
~~~
the harness keeps each daemon's socket at `<run folder>/<name>/ipc/daemon.sock` and says so (`tests/common/mod.rs` `Run::new` comment [READ]); under `Q/tools/tmp/m1-daemon/<8 hex>/` that is 70 bytes plus the daemon's name.
~~~

### BLOCK 5 (check brief; finding 18)
OLD:
~~~
keep each daemon's data folder SHORT (`Q/x/<2-4 chars>/<name>`, never a path with spaces or a long test name);
~~~
NEW:
~~~
keep each daemon's data folder SHORT (`Q/v/<2-4 chars>/<name>`, never a path with spaces or a long test name; `Q/v` is not a mutant tree);
~~~

### BLOCK 6 (check brief; finding 15)
OLD:
~~~
(`tests/common/mod.rs` `bin()`, `tests/p1p_support/mod.rs` `bin()` at `H` [READ]); `cargo test -p coagent-daemon` builds no other package's binary.
~~~
NEW:
~~~
(`tests/common/mod.rs:46-54` `bin()`, `tests/p1p_support/mod.rs:44` `bin()` at `H` [READ]; the names any daemon test passes to `bin(` at `H` are `coagentd`, `coagent`, `coagent-mcp` and `coagent-hook`, and `coagentd` itself comes from `CARGO_BIN_EXE_coagentd` [READ `git grep`]: confirm by your own search); `cargo test -p coagent-daemon` builds no other package's binary.
~~~

### BLOCK 7 (check brief; finding 11)
OLD:
~~~
`Q/mg` ((G)). Never a worktree;
~~~
NEW:
~~~
`Q/mg` ((G)); `Q/dr` (`D`, only if RULED 2 calls for it). Never a worktree;
~~~

### BLOCK 8 (check brief; finding 11)
OLD:
~~~
`Q/tx<n>`, `Q/tpl<n>`, `Q/tb<n>`, `Q/tmg`. **A run counts only
~~~
NEW:
~~~
`Q/tx<n>`, `Q/tpl<n>`, `Q/tb<n>`, `Q/tmg`, `Q/tdr` (only if RULED 2 calls for it). **A run counts only
~~~

### BLOCK 9 (check brief; finding 14)
OLD:
~~~
(the version string is the drafter's expectation, UNRUN: quote what cargo prints)
~~~
NEW:
~~~
(`0.0.1` is the workspace version: root `Cargo.toml` `[workspace.package]`, and `version.workspace = true` in `crates/coagent-daemon/Cargo.toml` at `H` [READ]; quote what cargo prints)
~~~

### BLOCK 10 (check brief; finding 16)
OLD:
~~~
(218 GiB and 17 GiB free at drafting [READ `df -g`]); under one: `STOP Q-DISK` with the `df` line, remove nothing.
~~~
NEW:
~~~
(218 GiB and 17 GiB free at drafting [READ `df -g`]); under one: `STOP Q-DISK` with the `df` line, remove nothing. **From-empty targets:** this brief orders up to 25, every one under `/private/tmp` (`Q/th`, `Q/td`, `Q/tc`, `Q/tdb`, `Q/thr`, `Q/tffh`, `Q/tffh2`, `Q/tffd`, `Q/tx1` to `Q/tx10`, `Q/tpl1` to `Q/tpl3`, `Q/tmg`; `Q/tb1`, `Q/tb2`, `Q/tdr` only if called for). After your first from-empty build, write in STATUS its `du -sh`, and that size times the targets still to come beside `df -g /private/tmp`; if the product would cross the floor, say so there and go on in section 4's order until the floor stops you.
~~~

### BLOCK 11 (check brief; finding 1)
OLD:
~~~
(`Q/th` made new and empty first; start and end times by `date` into `Q/t1_times.txt`.)
~~~
NEW:
~~~
(`Q/th` is the target your blind-part build made, kept as it is; only if you made no blind-part build is `Q/th` made new and empty first: a target you have built in is never emptied (section 7). Start and end times by `date` into `Q/t1_times.txt`.)
~~~

### BLOCK 12 (check brief; finding 5)
OLD:
~~~
the test you apply and its threshold, by your own program. It is not changed after the first run;
~~~
NEW:
~~~
the test you apply and its threshold, by your own program, with the side equality falls on (for example `p <= 0.05` or `p < 0.05`); that "different" means a HIGHER green rate at `H` than at `D` (a higher rate at `D` is never "different" for RULED 4); whether the 5 runs in `Q/tffh2` count in `H`'s rate (yes or no); and what counts as a REPEAT in RULED 4's second series of 10 a side (the test and threshold applied to it, and whether to it alone or pooled). Every run starts under the slot rule (load below 8 on two reads 20 s apart; the series pauses between runs for it); a run made is never set aside for its load, only for being void (its variant not shown, or `not built`), and a void run is replaced by one more run in the same place of the order. It is not changed after the first run;
~~~

### BLOCK 13 (check brief; finding 4)
OLD:
~~~
If `H` shows a rate your rule calls different: two bisect trees from `H`
~~~
NEW:
~~~
If your rule calls `H`'s rate higher: first RULED 4's second series (10 a side, in `Q/tffh` and `Q/tffd`, in the balanced pattern, judged by the repeat criterion of your blind list), then two bisect trees from `H`
~~~

### BLOCK 14 (check brief; finding 9)
OLD:
~~~
the script's final clean run line and its `final_green.log` (under `Q/tools/tmp/m1-daemon-red/`) counted by program, laid beside (T1)'s counts;
~~~
NEW:
~~~
the script's final clean run line and its `final_green.log` (under `Q/tools/tmp/m1-daemon-red/`) counted by program, laid beside (T1)'s counts (the final run tests `-p coagent-daemon -p coagent-mcp`: count the `coagent-mcp` part apart); the two `seal_without_place` rows (F-F, V12) are reported beside (F), never counted in its series, and graded only through (F) (RULED 4);
~~~

### BLOCK 15 (check brief; finding 2)
OLD:
~~~
with `COAGENT_RED_DN=<name>`: the bins build, then the row's test FILE whole and unfiltered (`--test <dl_ file>`),
~~~
NEW:
~~~
with `COAGENT_RED_DN=<name>` exported for BOTH commands (a test command without it makes cargo rebuild the crate clean, `build.rs:370` `rerun-if-env-changed`, and that run is void): the bins build, then the row's test FILE whole and unfiltered (`--test <dl_ file>`),
~~~

### BLOCK 16 (check brief; finding 3)
OLD:
~~~
the anchor asserted by program, `grep -c -F` = 1 in the one file you edit, as it stands in `Q/h`; `diff -r Q/h <copy>` shows that hunk only)
~~~
NEW:
~~~
the anchor asserted by program, `grep -c -F` = 1 in the one file you edit, as it stands in `Q/h` (X-8's anchor `self.ensure_own_relay(false).await;` counts 2 by design: its two calls are its edit); `diff -r Q/h <copy>` shows that hunk only (X-1, X-5 and X-8 are each named as two places: exactly those hunks))
~~~

### BLOCK 17 (check brief; finding 3)
OLD:
~~~
- **X-1** (`relay_child.rs`, Item 1's order): the relay signalled AFTER the guard is killed and waited for, not before. **X-2** the `wait_pid_gone(relay_pid, …)` after the guard's death removed. **X-3** the `killed` condition dropped from the relay kill (the reported relay signalled at every stop). **X-4** (`engine.rs` `cmd_end`) `pairing_ended` set whenever a pairing exists, whatever its state. **X-5** `already_ended` read after the session is ended by this call (true on every session). **X-6** `restored: true` in `new_sess`'s literal as well. **X-7** (`ensure_own_relay`) the retry window 3 s → 4.5 s (`SAVED_PORT_RETRY_FOR`). **X-8** the `on_tick` and `on_relay_exited` calls given `true` (the retry on every call). **X-9** (`LinkEvent::Down` arm) the per-attempt identity line logged once per process life instead of once per change (a flag set at the first change and never cleared; write the edit). **X-10** (`drive`'s latch) the latch set when the session reads `connected` as `status` prints it, instead of `channel_proven()` (write the edit from `H`'s code).
~~~
NEW:
~~~
- **X-1** (`relay_child.rs`, Item 1's order): the statement `let relay_stopped = …;` and the `if relay_stopped { kill_pid(relay_pid).await; }` after it moved, unchanged, to just after the `if killed { … }` block that kills and waits for the guard (the relay asked about and signalled AFTER the guard is reaped, as the banner path does). **X-2** the block `if relay_stopped { wait_pid_gone(relay_pid, Duration::from_secs(2)).await; }` after the guard's death taken out. **X-3** the term `killed &&` dropped from `relay_stopped` (the reported relay signalled at every stop). **X-4** (`engine.rs` `cmd_end`) `pairing_ended = true;` moved from inside the `if matches!(p.state, PendState::Waiting)` block to just after that block, still inside `if let Some(p) = self.pend.as_mut()` (set whenever a pairing exists, whatever its state). **X-5** `let already_ended = s.m.d.ended;` taken out and `if !already_ended {` made `if !s.m.d.ended {`; after that block's closing brace, `let already_ended = self.sess.as_ref().is_some_and(|s| s.m.d.ended);` (read after this call ended the session: true on every session). **X-6** `restored: false,` in `new_sess`'s literal made `restored: true,`. **X-7** (`ensure_own_relay`) `const SAVED_PORT_RETRY_FOR: Duration = Duration::from_secs(3);` made `Duration::from_millis(4500)`. **X-8** both `self.ensure_own_relay(false).await;` calls (`on_tick`, `on_relay_exited`) given `true` (the retry on every call). **X-9** (`LinkEvent::Down` arm) the per-attempt identity line logged once per process life instead of once per change: `let repeated_change = changed && !newly_changed && !cfg!(coagent_red = "identity_line_every_attempt");` replaced by a function-local `static SEEN_CHANGE: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);` and `let repeated_change = changed && SEEN_CHANGE.swap(true, std::sync::atomic::Ordering::Relaxed) && !cfg!(coagent_red = "identity_line_every_attempt");` (one hunk; say which tests run two daemons in one process, which share the static). **X-10** (`drive`'s latch) `if !s.proven_once && s.m.channel_proven() {` made `if !s.proven_once && s.m.connected() {` (`Machine::connected` is what `status` prints as `session.connected`, through `Engine::connected`). Each edit is written as a diff from `Q/h`; a named line not found as written is corrected once (section 7).
~~~

### BLOCK 18 (check brief; finding 7)
OLD:
~~~
**(PL) The planted loosenings of `<lb>` section 8 (`:273`) (TESTED; NO GO N4).** PL-1 (`relay_child.rs`: the reported relay killed by name in place of `kill_pid(relay_pid)`), PL-2 (`engine.rs`: the `pairing_ended` field added on the no-session no-pairing path too), PL-3 (`engine.rs`: `ended` false on an already ended session), each its own tree `Q/pl<n>` from `H` with one edit and its own empty target. **PL-1's pattern is narrowed to this plant's own target path** (`/usr/bin/pkill -f "/private/tmp/qdl-cf0e2be/tpl1/debug/coagent relay"`), never the brief's bare `"coagent relay"`, which would match other seats' relays on this machine (RULED 3); show before the run, by `pgrep -fl` with the same pattern, that it matches nothing outside `Q`.
~~~
NEW:
~~~
**(PL) The planted loosenings of `<lb>` section 8 (`:273`) (TESTED; NO GO N4).** PL-1 (`relay_child.rs`: the reported relay killed by name in place of `kill_pid(relay_pid)`), PL-2 (`engine.rs`: the `pairing_ended` field added on the no-session no-pairing path too), PL-3 (`engine.rs`: `ended` false on an already ended session), each its own tree `Q/pl<n>` from `H` with one edit and its own empty target; the bins build first (section 3), then `cargo test --manifest-path /private/tmp/qdl-cf0e2be/pl<n>/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test <file>` with `CARGO_TARGET_DIR=/private/tmp/qdl-cf0e2be/tpl<n>` (UNRUN; correct the form once), and for PL-2 your (I) harness against `Q/tpl2/debug` as well. **PL-1's pattern is narrowed to this plant's own target path:** in the stop arm, `kill_pid(relay_pid).await;` is replaced by `let _ = Command::new("/usr/bin/pkill").args(["-f", "/private/tmp/qdl-cf0e2be/tpl1/debug/coagent relay"]).status().await;` (the `Command` `kill_pid` itself uses), never the brief's bare `"coagent relay"`, which would match other seats' relays on this machine (RULED 3). **Why it can touch nothing outside `Q`:** `pkill -f` matches the whole command line, and this pattern holds `Q`'s own target path, so it matches only a process started from `/private/tmp/qdl-cf0e2be/tpl1/debug/coagent` with `relay` as its first argument: the plant's own relays and the test's sibling relays, which run from that file because the harness hands the daemon `bin("coagent")` and the test starts its sibling from it (`tests/common/mod.rs` `Run::start`, `tests/dl_orphan.rs` `sibling_relay` at `H` [READ]). Relays of the other `dl_orphan` cases running beside it in the same test binary can be hit too, so those cases may fail with it: say which. Show before the run, by `pgrep -fl` with the same pattern, that it matches nothing, and after it that nothing of it is left (section 3).
~~~

### BLOCK 19 (check brief; finding 21)
OLD:
~~~
an ended session WITH a new waiting `invite` (if the daemon accepts one then: say whether it does, at `D` and `H`);
~~~
NEW:
~~~
an ended session WITH a new waiting `invite`, and with a new waiting `invite_code` (if the daemon accepts one then: say whether it does, at `D` and `H`; RULED 8: recorded, not graded);
~~~

### BLOCK 20 (check brief; finding 13)
OLD:
~~~
a SIGTERM to the daemon 1 s into a held-port restart: what is left running afterwards (`pgrep` with your `Q` pattern).
~~~
NEW:
~~~
a SIGTERM to the daemon 1 s into a held-port restart: what is left running afterwards (`pgrep` with your `Q` pattern). For X-8's scope (RULED 3): in a live hosted session with its own relay child, the relay killed by you by its pid (`status.relay.relay_pid`) while a listener of yours takes its port as soon as it frees; how long each `status` takes to answer over the next 5 s, at `H` and on `Q/tx8/debug` (expected answers first).
~~~

### BLOCK 21 (check brief; finding 19)
OLD:
~~~
- **Item 11:** the JOINER's own `pairing.state` with a peer that never proves itself,
~~~
NEW:
~~~
- **Item 11:** each role's own `pairing.state` (convener and joiner) with a peer that never proves itself,
~~~

### BLOCK 22 (check brief; finding 20)
OLD:
~~~
(debug builds from (S); say so beside the result)
~~~
NEW:
~~~
(debug builds from (S), not the release builds `<lb>` section 8 names for the lane: the coordinator's ruling at issue; say so beside the result and in the verdict)
~~~

### BLOCK 23 (check brief; finding 21)
OLD:
~~~
Every other differing cell is a failure. Must-fire controls:
~~~
NEW:
~~~
A cell in RULED 8's combined state, if your harness reaches one, is listed apart for the coordinator, not graded. Every other differing cell is a failure. Must-fire controls:
~~~

### BLOCK 24 (check brief; finding 6)
OLD:
~~~
Then on `h`: `git -C Q/mg merge --no-ff --no-edit m`.
~~~
NEW:
~~~
Then `git -C Q/mg checkout -q -f h` (`Q/mg`'s own working tree, empty until now, takes `H`'s files: the three commits were made through other work trees), and on `h`: `git -C Q/mg merge --no-ff --no-edit m`; the merged tree is `Q/mg` itself, directly under `Q`, so the unit tests' scratch resolves to `Q/tools/tmp/m1-daemon/`.
~~~

### BLOCK 25 (check brief; finding 6)
OLD:
~~~
each by `git -C Q/mg --work-tree=<Q/d | Q/h | Q/m> add -A` (`Q/m` an archive of `M`, for this cell only)
~~~
NEW:
~~~
each by `git -C Q/mg --work-tree=<Q/d | Q/h | Q/m> add -A` (`Q/m` an archive of `M`, for this cell only; order: `Q/d` added and committed first; then `git -C Q/mg branch h` and `branch m` at that commit; then for `h` with `Q/h` and for `m` with `Q/m`: `git -C Q/mg symbolic-ref HEAD refs/heads/<branch>`, `add -A` with that work tree, commit)
~~~

### BLOCK 26 (check brief; finding 21)
OLD:
~~~
adds or drops an `end` or `status` field against Items 3 to 5,
~~~
NEW:
~~~
adds or drops an `end` or `status` field against Items 3 to 5 (RULED 8's combined state excepted),
~~~

### BLOCK 27 (check brief; finding 10)
OLD:
~~~
the result of a red row that exists at `D` as RULED 4 grades it.
~~~
NEW:
~~~
the result of a red row that exists at `D` (the F-F row as RULED 4 grades it; the other rows of RULED 2's subset as RULED 2 grades them).
~~~

### BLOCK 28 (check brief; finding 10)
OLD:
~~~
a named opposite that is red under its row's variant (as RULED 2 grades it);
~~~
NEW:
~~~
(a named opposite red under its row's variant is graded by RULED 2: Minor, unless the row's own named test is not red on its own line, which is this N4);
~~~

### BLOCK 29 (check brief; finding 10)
OLD:
~~~
a figure, panic or warning you cannot account for by the diff.
~~~
NEW:
~~~
a figure, panic or warning you cannot account for by the diff and that repeats when run alone under the slot rule (one that does not repeat is written, with both runs, as a Note).
~~~

### BLOCK 30 (check brief; finding 22)
OLD:
~~~
**merge readiness**, with one sentence on what the merge-in after `P` must re-run (RULED 5);
~~~
NEW:
~~~
**merge readiness**, with one sentence on what the merge-in after `P` must re-run (RULED 5); RULED 2's one sentence (the red script run on its subset, NOT whole); RULED 8's question;
~~~

### BLOCK 31 (check brief; finding 23)
OLD:
~~~
Points 1 to 7 are ruled as written below. **[DRAFT: points marked OPEN carry the drafter's recommendation, to be ruled by Friday before issue; see `DL_drafter_notes.md`.]**
~~~
NEW:
~~~
Points 1 to 8 are ruled as written below.
~~~

### BLOCK 32 (check brief; finding 23)
OLD:
~~~
1. **Time [OPEN O-1].**
~~~
NEW:
~~~
1. **Time.**
~~~

### BLOCK 33 (check brief; finding 4)
OLD:
~~~
Never cut: (D), (S) T1, (F)'s counted series,
~~~
NEW:
~~~
Never cut: (D), (S) T1, (F)'s counted series and, when RULED 4 calls for it, its second series,
~~~

### BLOCK 34 (check brief; finding 9)
OLD:
~~~
2. **The red script's scope [OPEN O-2].**
~~~
NEW:
~~~
2. **The red script's scope.**
~~~

### BLOCK 35 (check brief; finding 9)
OLD:
~~~
(the lane's nine names, the two neighbours `<lb>` Item 1 names, the two `dn_cert` rows Item 9's edit touches, and the F-F/V12 variant), once, in `Q/c`, with the script's own final clean run.
~~~
NEW:
~~~
(the lane's nine names, the two neighbours `<lb>` Item 1 names, the two `dn_cert` rows Item 9's edit touches, and the F-F/V12 variant), once, in `Q/c`, with the script's own final clean run: 16 rows by the drafter's count [READ], counted again by you by program. The verdict says in one sentence that the check ran the red script on this subset and NOT whole. A row of the subset that exists at `D` (not the two `seal_without_place` rows: RULED 4) and is not RED at `H`: run it again alone (slot rule); still not RED: run it by hand at `D` in a tree `Q/dr` from `D` with its own empty target `Q/tdr`, the row's own two commands; not RED at `H` and RED at `D`: N3; not RED at either: Major (a pre-existing weak row), not against the lane.
~~~

### BLOCK 36 (check brief; finding 8)
OLD:
~~~
One that moves no outcome you can build: Minor. EQUIVALENT: Note. Survivors on older code (the guard itself, `on_relay_exited`, the recovery machine): Notes for the next lane. A timing-only effect (X-1's pid-reuse window, X-2's wait) that no test can plant is judged by your reading, written as such, at most Major.
~~~
NEW:
~~~
For X-8, an outcome includes an IPC answer held 3 s or more on the `on_tick` or `on_relay_exited` path (`<lb>` Item 7 `:140` gives that hold as the reason for the scope). One that moves no outcome you can build, and is not timing-only: Minor. EQUIVALENT: Note. Survivors on older code (the guard itself, `on_relay_exited`, the recovery machine): Notes for the next lane. A timing-only effect that no test or probe of yours can plant (a pid-reuse window, a wait for a process to be gone) is judged by your reading, written as such: Minor or Major (say which and why), never NO GO. A killed mutant: no finding.
~~~

### BLOCK 37 (check brief; finding 4)
OLD:
~~~
4. **The F-F row [OPEN O-3].** If your own series, under the rule you fixed in your blind list, shows `H`'s rate of the F-F row different from `D`'s (more greens at `H`), and it repeats in a second series of 10 a side run alone under the slot rule: NO GO (N3: the lane changed the result of a red row that exists at `D`, so the red script no longer guards that property at the head), with the bisect result as the fix pointer. If it shows a difference that does not repeat, or greens at both trees alike: Major (a flaky pre-existing row), no NO GO, with your counts for the owning lane. If `H` shows no green: no finding against the lane; a Note on the lane's and the coordinator's record (AFTER-BLIND). In every case your counts are reported beside the lane's, each lane figure SHOWN / LOOSE / UNSHOWN.
~~~
NEW:
~~~
4. **The F-F row.** The grade follows from your own counts under the rule your blind list fixed (cell (F)), by exactly one row of this table. "Higher at `H`" is your rule's call that `H`'s green rate is higher than `D`'s; a higher rate at `D` is never that.

| your series at `H` | your rule | second series (10 a side, slot rule, your repeat criterion) | grade |
|---|---|---|---|
| no green at `H` (whatever `D` shows) | not applied | not run | no finding against the lane; a Note on the lane's and the coordinator's record (AFTER-BLIND), with `D`'s greens, if any, for the owning lane |
| one or more greens at `H` | not higher at `H` (both trees alike, `D` higher, or a difference your rule does not call) | not run | Major: a flaky pre-existing row, no NO GO, with your counts for the owning lane |
| one or more greens at `H` | higher at `H` | repeats | NO GO (N3: the lane changed the result of a red row that exists at `D`, so the red script no longer guards that property at the head), with the bisect result as the fix pointer |
| one or more greens at `H` | higher at `H` | does not repeat | Major, as in the second row |

In every case your counts are reported beside the lane's, each lane figure SHOWN / LOOSE / UNSHOWN; your counts are never pooled with the lane's.
~~~

### BLOCK 38 (check brief; finding 8)
OLD:
~~~
a lane figure you mark UNSHOWN or LOOSE is a Note against the lane's STATUS when your fresh run confirms it, and a Major when it does not (or the grade of points 3, 4 or 6 when the figure is about the property or a test's red).
~~~
NEW:
~~~
a lane figure you mark UNSHOWN or LOOSE is a Note against the lane's STATUS when your fresh run confirms it, and a Major when it does not; a lane figure you mark SHOWN that your fresh run does not confirm is a Major too, with both figures (in each case the grade of points 3, 4 or 6 instead, when the figure is about the property or a test's red).
8. **`end` with an already ended session and a new waiting pairing** (if the daemon accepts a pairing in that state) is unruled. Record, at `D` and `H`, whether the daemon accepts an `invite` and an `invite_code` while an ended session exists, and the raw `end` reply and the `status` after it; put it as a question for the coordinator among the findings against the coordinator. It is not graded (not N2, not N3, not a failure of (I)).
~~~

### BLOCK 39 (AFTER-BLIND; finding 21)
OLD:
~~~
`end` in a combined state (an ended session plus a new waiting pairing);
~~~
NEW:
~~~
`end` in a combined state (an ended session plus a new waiting pairing; unruled, recorded and not graded: RULED 6 below);
~~~

### BLOCK 40 (AFTER-BLIND; finding 21)
OLD:
~~~
**Not visited by any lane test [READ `dl_end_status.rs`]:** a session that is already ended AND a new waiting pairing (whether the daemon accepts an `invite` then: NOT ESTABLISHED by this drafter) would answer `{"ended":true,"already_ended":true,"pairing_ended":true}` at `H` against `{"ended":true}` at `D` [REASONED]. Whether that is the ruled answer: `<lb>` Item 3 says "when there is a session, the field is added to the existing reply in the same way", so by its words yes [REASONED]; your (P) shows it.
~~~
NEW:
~~~
**Not visited by any lane test [READ `dl_end_status.rs`]:** a session that is already ended AND a new waiting pairing. By a second reader's reading the refusal gate does not refuse an `invite` then: `convener_relays` refuses only when `session_active()` is true (`engine.rs:1735-1741`), which it is only for a session NOT ended or a WAITING pairing (`:1687-1693`), and no line of `engine.rs` sets `self.sess` to `None` (0 hits; control `self.sess = Some`: 3) [READ, second reader]; whether that invite then reaches a waiting pairing (mailbox open, relay start) is NOT ESTABLISHED. In that state `cmd_end` would answer `{"ended":true,"already_ended":true,"pairing_ended":true}` at `H` against `{"ended":true}` at `D` [REASONED]. **Whether that is the ruled answer is NOT RULED** (RULED 6 below; check brief RULED 8): `<lb>` Item 3's "when there is a session, the field is added to the existing reply in the same way" was not written with this state in view. Your (P) records what the daemon does; the verdict puts it as a question; it is not graded.
~~~

### BLOCK 41 (AFTER-BLIND; finding 17)
OLD:
~~~
if `connected` can be true one `drive` before `channel_proven()` latches, `dl11b` could flake, and X-10 (latch on `connected`) could survive [REASONED; NOT ESTABLISHED which is the case].
~~~
NEW:
~~~
if `connected` can be true one `drive` before `channel_proven()` latches, `dl11b` could flake, and X-10 (latch on `connected`) could survive [REASONED; NOT ESTABLISHED which is the case]. A second reader's reading: `status` prints `Engine::connected` = `Machine::connected` (`engine.rs:1479-1481`; `recovery.rs:706-714`: `live`, the peer's position, no hard stop, not ended), which does not ask `live_since`, while `channel_proven()` asks `live` and `live_since` (`recovery.rs:724-731`); the machine changes only inside `drive`, at whose end the latch is set, so a `status` read sees the latch as of the last `drive`. Whether the peer's position can be set while `live_since` is still `None` (a fresh session holds the pairing channel as `live`) is NOT ESTABLISHED by reading.
~~~

### BLOCK 42 (AFTER-BLIND; finding 21)
OLD:
~~~
- **(c) The fields and the word:** Items 3, 4, 5, 11 in every state your (P) reached, both roles; X-4 to X-6, X-10.
~~~
NEW:
~~~
- **(c) The fields and the word:** Items 3, 4, 5, 11 in every state your (P) reached, both roles (the combined `end` state recorded apart: RULED 6); X-4 to X-6, X-10.
~~~

### BLOCK 43 (AFTER-BLIND; finding 24)
OLD:
~~~
## RULED BY THE COORDINATOR (Friday, 2026-12-12; binding)
**[DRAFT: to be completed by Friday at issue; the drafter's recommendations are in `DL_drafter_notes.md`.]** The check brief's RULED 1 to 7 bind as written there. In addition:
1. **No lane run is evidence** (check brief RULED 7).
2. **Item 8's absence is not a finding** (ADDENDUM-2); a byte of it at `H` is N1.
3. **Class (v)** (ADDENDUM-3) is an allowed class of the differential for this check, and the check may attack it: a cell (v) passes that is NOT in the check's own printed same-tree set is a failure of the comparison (N3) unless the check shows by a same-tree run of its own that it differs between two runs of one tree.
4. **The F-F row:** check brief RULED 4. The lane's record (section 3) is a claim; ADDENDA 4 and 5 are the coordinator's procedure, open to findings (section 6).
5. **The PL-1 literal:** check brief RULED 3.
~~~
NEW:
~~~
## RULED BY THE COORDINATOR (Friday, 2026-12-12; binding)
The check brief's RULED 1 to 8 bind as written there; the drafter's open items were ruled by Friday at issue and are written into the check brief (five hours, waits not counted; the red script on its 16-row subset, not whole, said in the verdict; the F-F grade by RULED 4's table, under the check's own rule fixed in its blind list before this file was opened; `P` read only; the differential on debug builds; the opposites; PL-1; the timing tests). In addition:
1. **No lane run is evidence** (check brief RULED 7). A lane run that spanned 18:27:18-19:14:31 is VOID by ADDENDUM-1 point 1 whatever its log shows: its figure is UNSHOWN.
2. **Item 8's absence is not a finding** (ADDENDUM-2); a byte of it at `H` (`link.rs` or `dn_g28.rs` not blob-equal to `D`, `dl_join_open.rs`, its red name or row, a sentence of its words) is N1. The paragraph ADDENDUM-2 point 2 ordered appended to BACKLOG's open entry is allowed.
3. **Class (v)** (ADDENDUM-3) is an allowed class of the differential for this check, and the check may attack it: a cell (v) passes that is NOT in the check's own printed same-tree set is a failure of the comparison (N3) unless the check shows by a same-tree run of its own that it differs between two runs of one tree. ADDENDUM-3's "same path in the same state class" widening does NOT bind the check. Its condition 2 binds in the check's form (the `resyncs` names may differ only among names the check's own BASE runs show), and the check's comparer carries must-fire controls in the form of c4 to c9, c9 planted true → false on a reply that is connected (the check's (I) drives the restored state to `connected` first).
4. **The F-F row:** check brief RULED 4 and its table. The lane's record (section 3) is a claim; ADDENDA 4 and 5 are the coordinator's procedure, open to findings (section 6). The words of the lane's F-F BACKLOG entry that ADDENDA 4 and 5 dictated ("counted a timing effect …", "head was green 5 times on record against base 0 …") are the coordinator's words (check brief RULED 7); the counts in it are lane figures.
5. **The PL-1 literal:** check brief RULED 3.
6. **The combined `end` state** (an already ended session plus a new waiting pairing): unruled. The check records what the daemon does at `D` and `H` (whether it accepts an `invite` or an `invite_code` while an ended session exists, and the raw `end` reply) and puts it as a question for the coordinator; not graded (check brief RULED 8).
7. **Items 6 and 7 move WHEN the link re-attaches** after an outage or a restart (ADDENDUM-3 condition 3): that window is known and is not by itself a finding; a field read wrongly inside it is graded as any other.
8. **ADDENDUM-1 point 4 against `<lb>` section 7's scratch rule** (section 6 item 6): a finding against the coordinator, not against the lane, which kept the brief's rule.
~~~

### BLOCK 44 (AFTER-BLIND; finding 17)
OLD:
~~~
whether the daemon accepts an `invite` while an ended session exists;
~~~
NEW:
~~~
whether an `invite` made while an ended session exists reaches a waiting pairing (the refusal gate does not refuse it: section 5);
~~~

