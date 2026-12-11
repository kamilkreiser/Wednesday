# Second reader: the QA-SCANNER-WIRE check pair (brief DRAFT + AFTER-BLIND DRAFT), 2026-12-11

Read at `H` = `d6ffb56deb8136016c224a365ad31d42b507e5bc` (branch `scanner-wire`), `D` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, `M` = `82617aeec08413eade5180d3596ca2eebd44e22b` (`git ls-remote origin main scanner-wire`, read by this reader: both SHAs as the drafter wrote). Git read verbs only. `ls` of `Q` (absent), `df -g` (`/private/tmp` 254 GiB free, `/Volumes/Laptop-DEV` 35 GiB), load 2.60. I built, ran and timed nothing. BRIEF = `..._check_brief_DRAFT.md`, AFTER = `..._AFTER-BLIND_DRAFT.md`; line numbers are theirs.

## Verdict of this read
Send after the blocks below. Two findings change what the check does: (F1) every daemon test run in the brief would fail "not built" because no step builds the hook and CLI binaries; (F2) the AFTER's first attack rests on a reading of the lane's comparer that is false. There is also one real safety gap (F3: the test binaries keep the real `HOME`), two blind-part leaks and a figure leak (F4), and the order of the heavy runs (F5).

## Findings, by weight

**F1. EXECUTABILITY: no step builds the binaries the tests start (would make the check void or create false kills).** `p1p_support::bin()` and `common::bin()` look for `coagent-hook`, `coagent` and `coagent-mcp` beside `CARGO_BIN_EXE_coagentd` and assert they exist ("not built: run `cargo build --workspace --bins` … first", `crates/coagent-daemon/tests/p1p_support/mod.rs:44-55`, `tests/common/mod.rs:39-52` at `H`). `cargo test -p coagent-daemon` builds only that package's own binary (`coagentd`, `crates/coagent-daemon/Cargo.toml:14-16`). Affected: (T1) (BRIEF:114-120: clippy builds no binaries, and the daemon step runs before the step that builds the hook package's binary), every (M) mutant (BRIEF:90; a "not built" panic in every gate test would look like a kill), (P), (T)'s round trip, (G). Only (T2) is safe, because the red script runs `cargo build --workspace --bins` before each row and before its final run. REPLACE 10, 12, 15.

**F2. AFTER reading FALSE (AFTER:64, carried into AFTER:73 (1) and RULED 5).** "A clean share that stays T3 at the head is NOT a failure: the comparer counts it as 'allowed class unchanged' and exits 0". At `<lsw>/harness/compare.py` (sha256 `eb577c2a…d2e2`, same as the lane's STATUS gives): for a cell it classes as a clean share it sets `exp = transform(bo)` and fails when `exp != ho` (`:135-138`). `transform` turns `(Share, T3)` into `(Share, T2)` and drops `; why: shares content that was flagged or not scanned` (`:80-84`). So a head that left a clean share at T3 differs from `exp` and **fails**. `unchanged_allowed` (`:141-142`) counts only cells where `transform` changes nothing in the base's answer (`exp == bo`) and the head equals the base. The activity reasons are checked the same way (`:169`). The ruled duty (2) still stands: the check's own comparer tests both directions with a planted case. It is now written in general words (REPLACE 19, item 8), and the AFTER is corrected (A-REPLACE 4, 5, 6). The lane comparer's real blind spot is that it reads R1 in Python (`share_strings`, `:47-77`), not in the daemon. That is what the check should probe.

**F3. SAFETY: the test binaries keep the real `HOME`; the "only `COAGENT_TOOLS`" model is incomplete.**
- (a) The daemons that tests start get the run folder's `HOME`/`TMPDIR` (`p1p_support/mod.rs:144-148`, `common/mod.rs:169-173`). The test binaries themselves, and any engine run in-process (`common/mod.rs:667-…`, `DaemonConfig::new` at `:685`), inherit the check's shell. The red script builds whole variants. Variant `write_home` writes `$HOME/.coagent-red` from inside the engine (`crates/coagent-daemon/src/engine.rs:483-487`). Its row runs only `test1_…` with `--exact`, which starts daemons as processes, so I did not establish a real path to the owner's home. Still, nothing in BRIEF stops one. Fix: `HOME` and `TMPDIR` inside `Q` for every cargo/test/script run, plus a before/after `ls` of that one file (REPLACE 8, 9, 11, 16). Cargo and rustup read `CARGO_HOME`/`RUSTUP_HOME`, which `scripts/env.sh` sets from `COAGENT_TOOLS` (`scripts/env.sh:19-21`). That moved `HOME` breaks no build is UNRUN.
- (b) Unit tests write by `CARGO_MANIFEST_DIR`, not `COAGENT_TOOLS`: `env!("CARGO_MANIFEST_DIR")/../../../tools/tmp/m1-daemon/` (`crates/coagent-daemon/src/datadir.rs:1278-1281`, `store.rs:839-841`, `:951`, `:1040`, `:1190`). Because every tree in BRIEF sits directly under `Q`, that is `Q/tools/tmp/m1-daemon/`, which is safe as long as the layout holds. BRIEF should say so (REPLACE 16).
- (c) Run folders: BRIEF:58 says `$COAGENT_TOOLS/tmp/m1-daemon/runs/`, but the code makes `tmp/m1-daemon/<8 hex>/` (`common/mod.rs:133-145`; only the doc comment `:3` says `runs/`). BRIEF also leaves out `tmp/la/`, `tmp/vn/` and `tmp/vx/` (`tests/la_support/mod.rs:24`, `:205`, `:267`). All of these are under `COAGENT_TOOLS`, so all are inside `Q` (REPLACE 7).
- (d) The red script, run from the archive copy `Q/c` with `COAGENT_TOOLS=Q/tools`: it does `cd "$(dirname "$0")/.."` into `Q/c` (`scripts/red-controls-daemon.sh:14`). `LOGDIR="${COAGENT_TOOLS}/tmp/m1-daemon-red"`, so logs go to `Q/tools/tmp/m1-daemon-red/` (`:16-17`). The target is the given `CARGO_TARGET_DIR`, because env.sh keeps a set value (`env.sh:21`). The script calls no `git` (`git grep -n -i 'git '` over both scripts finds only a comment line, `env.sh:5`). So the logs are the check's own. One trap: a `RED_ONLY` re-run writes the same row log name again AND re-runs the whole final clean run into the same `final_green.log` (the script's loop and its final block). The whole run's logs must be copied out first (REPLACE 17). The ruled re-make of the base red subset (RULED 9) would overwrite them too unless it gets its own tools folder (REPLACE 19, item 9).
- (e) Listening: relays bind `127.0.0.1` (`src/relay_child.rs:300-315`). The red `tcp_listen` binds `127.0.0.1:0` (`engine.rs:482`). The test doubles bind `127.0.0.1:0` (`tests/mitm.rs:245`, `tests/pc_code.rs:695`). `tests/ipc.rs:75`, `:84` run `/usr/sbin/lsof` (a program the tests start; BRIEF's program list covers that only as "the test binaries it builds").
- (f) Leftovers: the stop-by-pid rule exists only inside (T1) (BRIEF:122) and at "When done" (BRIEF:154). It must follow every run that starts processes. It also needs to say how the check tells its own processes from other seats'. Relays and guards are started from the daemon's own binary folder (`coagentd relay-guard --coagent <bin dir>/coagent`, `relay_child.rs:4-5`, `:310-315`, `:622-630`), so every process of the check carries a `Q` path. The pattern should be written `'/private/tmp/qsw-d6ffb5[6]'` so it cannot match a parent shell's own arguments. (I ran the plain form here: no self-match in this tool's shell. The bracket is the safe form for a `bash -c` wrapper or the status loop.) REPLACE 16.

**F4. LEAKS in BRIEF.** I searched BRIEF for the drafter's six readings (`sorted`, `btree`, `indexmap`, `smallest`, `best case`, `sw_g`, `conflict`, `binary`, `224`, `412`, `397`, `87 `, `89 `, `91 `, `14.5`) with `/usr/bin/grep -n -i -o`:
- **(a) real, BRIEF:101:** "quote the LARGEST and the median, not the smallest." Hands over the timing reading (the lane quoted a smallest-of-five). REPLACE 1.
- **(b) real, BRIEF:123:** "(the lane reports 224 rows at `H`: …)". A lane figure in the read-first brief; BRIEF:159 itself says this brief carries no figure of the lane's. REPLACE 2.
- **(c) real, BRIEF:123:** "laid beside (T1)'s binary count with the difference explained". Tells the check there is a difference (the unexplained binary counts). REPLACE 3, which also adds the duty that finds the missing red for the `sw_g` tests in general words: for each added test, the red row whose log shows that test failing.
- **(d) light, BRIEF:94 (X-4):** "in the iteration order of the map type `serde_json` uses at `H` … say which key is 'first'". It gives no answer but steers to the sorted-order point. REPLACE 4 keeps the duty.
- **Kept:** BRIEF:131's resolution rule for an append-only conflict is conditional and is what ruling (5) needs. BRIEF:123's "open the row's log" applies to every row. BRIEF:84's escape and nesting probes are general. The comparer's direction appears only in my REPLACE 19 item 8, as a duty on the check's own comparer drawn from the promise, not as a statement about the lane's comparer (which F2 shows would be false anyway).

**F5. ORDER: the decisive cells did not come first.** BRIEF:40 lets (T1) start right after section 0. (T1) is the long daemon suite: the lane's ran 19:24:49 to 19:55:09 at load about 10 (AFTER:37), and the coordinator puts it at 100 minutes with three seats running. With one heavy run at a time (BRIEF:65), (P) and (M) would queue behind it, and a NO GO from a mutant or probe would surface hours in. REPLACE 5 and 6 put (D) first, build (P)'s trees during the blind part, then run (P), (M), (T), (F), (T1), (T2), (G), with (W) and (N) done while heavy runs go.
- **Budget, my estimate, UNRUN:** heavy runs alone are (T1) 30 to 100 min; (T2) about 90 min plus its final run (lane: 19:58:15 to 21:29:09); (G) 30 to 100; (F) 6 release builds and 8 harness runs; (M) 6 to 9 debug builds; (P) 2; (T) 2 release; and RULED 9's base subset (lane: 34 min). That is about 6 to 8 hours of run time against a 6-hour budget, before any re-run. The cut order holds, but see the coordinator item on the (T1)/(T2) overlap.

**F6. EXECUTABILITY, smaller.**
- (a) (F), BRIEF:106: "Run the harness in release trees `Q/d` and `Q/h`". That contradicts BRIEF:59 ("`Q/h` … never edited by you"): the harness is a test file copied into `crates/coagent-daemon/tests/` (`<lsw>/harness/run_diff.sh:7-8`). Also, `run_diff.sh` hard-codes the project's tools folder (`:5-6`) and exports no `COAGENT_TOOLS`, so it must not be run as is. REPLACE 14.
- (b) Targets: BRIEF:61 has one `Q/trh` for "the differential and the timing", which are different trees. That breaks its own "never reused across trees". There is also no target for the scan helper. REPLACE 12, 13.
- (c) `Q/scanhelp` lies outside the workspace, so its first build has no lock and `--locked` refuses. The scanner has no dependencies (`crates/coagent-scanner/Cargo.toml:11`), so an offline first build is harmless (REPLACE 12).
- (d) Sockets: `Q` is 24 bytes. The longest daemon socket is `Q/tools/tmp/m1-daemon/<8 hex>/<name>/ipc/daemon.sock` = 70 + len(name) bytes. The longest literal daemon name I found in `start("…")` calls is 5 bytes, but that search is narrow and other call forms are NOT ESTABLISHED. `pg/`, `la/`, `vn/` and `vx/` paths are 8 bytes shorter. `Q/tools-d` (REPLACE 19) adds 2. Well under 103 at the names seen; the check computes it as BRIEF:58 says.
- (e) The verdict path and evidence folder are absent (`ls` of `m1_review` holds no `scanner_wire` name; control: `gate_LINK_UI_verdict.md` is listed). `/private/tmp/qsw-d6ffb56` is absent. BRIEF:1 and AFTER:1 name each other without `_DRAFT`: send both under the non-DRAFT names.

**F7. THE MUTANTS. None is equivalent; each is a real test of the promise.** By reading, UNRUN:
- **X-1** (`gate.rs:382-384` removed): every share keeps `classify`'s value. Must be noticed by `sw_a_clean_send_is_asked_at_t2` (`tests/sw_scan.rs:203`) and the other T2 tests. (`mut action` then draws an unused-`mut` warning, not an error.)
- **X-2** (`:597` inverted): `sw_a` (clean → T3) and `sw_b` (`:225`).
- **X-3** (`:605` → `Some(false)`): `gate::tests::sw_scanner_panic_is_unscanned`, the assertion at `gate.rs:717`. The first panic line it prints is the planted message at `:709`, so the kill must be read from the assertion line.
- **X-4** (first value only; `Value::Object` is a `BTreeMap`: no `indexmap` in `Cargo.lock` at `H`, count 0; control `serde_json` count 1): the first string of `{"kind","text"}` is `kind`. So `sw_b` (fixture `{"kind": kind, "text": text}`, `sw_scan.rs:187`) and `sw_e`'s flagged `re` (`:378`) and flagged `note` (`:387`) cases must go red. Its flagged `audience` and flagged `kind` cases stay T3 under X-4, which is correct.
- **X-5** (JSON form): `sw_f_base64_lines_are_asked_at_t3` (`:407`).
- **X-6** (scan below `decide`, `:398`): the policy gets `classify`'s value, so every share stays at T3 and `sw_a` goes red. This mutant moves answers only toward strict. It still attacks the "`Some(false)` when clean" half of the promise, so it is not equivalent.
- **Candidates for X-7 to X-9 (put in the AFTER, not the BRIEF; A-REPLACE 6):** `:576-578` returning `Some(false)` (input with no string read as clean), noticed by `sw_d`'s "only null values" (`sw_scan.rs:321`) and the unit row `{"text": null} → None` (`gate.rs:745`); `any` → `all` at `:602`, noticed by unit row `:731-734` and `sw_e`'s `re` case.

**F8. GRADES.**
- (a) **Contradiction:** BRIEF N3 (BRIEF:138) makes "a planted loosening that the comparison does not fail" a NO GO but does not say which comparer. AFTER RULED 1 (AFTER:99) does not list planted loosenings at all. For the coordinator to rule (item 2 below); block REPLACE 20.
- (b) **The coordinator's ADD on "Measured" sentences** (Minor if the check's re-run confirms the figure, NO GO if not) contradicts AFTER RULED 9 as drafted ("the sentence stands (a Note …)"). A-REPLACE 3 rewrites item 9; REPLACE 19 item 10 puts the rule in BRIEF.
- (c) **AFTER RULED 5's premise is F2.** A-REPLACE 2 rewrites it.
- (d) The rest is consistent: N1 to N7 against AFTER RULED 1 and 3 to 8; ruling (6) against AFTER 6; ruling (7) against BRIEF:165 and AFTER 8; the EQUIVALENT rule (BRIEF:98) against AFTER 3. The verdict path `<rev>/gate_SCANNER_WIRE_verdict.md` and the first-line form match the model (QA-LINK-UI brief :141). Line 1 of `gate_GATE_BIND_verdict.md` holds the long dash ("VERDICT: NO GO — head 32d42e0…").

**F9. AFTER readings checked at `H`.** True as cited: `gate.rs:38-39`, `:359`, `:378`, `:382-384`, `:398`, `:555-607` (signature at `:558`), `:560-562`, `:564-575`, `:576-578`, `:579`, `:708-710`, `:717`, `:740` (the keys row); `Cargo.lock:265`, `:1081-1091`, no `indexmap`; `build.rs` hunks `+448,32` and `+490,12` (AFTER says `:491-501`: off by one, harmless); red script `:318-326`, `:325`, `:341`; `BACKLOG.md:1482` (open) and `:2268` (`[x]`); `activity.rs:51-66`; `M` and `H` both append at the end of `BACKLOG.md` (`-U0` hunks `@@ -2267,0 +2268,12` and `+2268,16`), and `git diff --name-only D M` outside `apps/` is `BACKLOG.md` only; `sw_d` uses `[1]`, `{"a":"b"}` and a top-level `[clean]` (`sw_scan.rs:319`, `:328`, `:332`); the DAEMON.md row "(as `sw_a`, `sw_b`)" for `sw_g` (diff line 60) and the "Measured" sentence (diff line 24). FALSE: AFTER:64 (F2). Not checked: the `engine.rs` and `action.rs` lines AFTER cites per [S] or `<lb>`.

## FOR THE COORDINATOR TO RULE
1. **(T1)'s daemon step against (T2)'s final clean run.** The red script's final run is `cargo test --locked --no-fail-fast -p coagent-daemon -p coagent-mcp` at `H` on a clean build (script's last block): the same tests as (T1)'s daemon step. (a) Keep both (about 30 to 100 minutes more). (b) (T1) keeps fmt, clippy, bins, the others step and `--list`; its per-test report is made from (T2)'s `final_green.log` (copied out first); (T1)'s daemon step runs only if (T2) is cut or its final run is not green. **I recommend (b)** given F5's budget. No block written; if (b), drop the `STEP daemon` line in REPLACE 10's NEW.
2. **N3's planted-loosening clause (F8a).** (a) N3 only when the CHECK's comparer, on the check's own runs, passes a plant (the corpus or the head cannot show the loosening). A plant that only the lane's comparer misses is a Major against the lane's evidence. (b) As drafted (either comparer). **I recommend (a)** (REPLACE 20).
3. **Where the base red subset sits in the cut order (REPLACE 19 item 9).** I put it right after X-7 to X-9, because (T2) runs every one of those base rows at `H`. Confirm, or move it to "never cut".
4. **The specific list of void lane runs** is in the AFTER (A-REPLACE 1), not in the BRIEF. The BRIEF names only what the check re-makes, in neutral words (REPLACE 19 item 9). That keeps lane timings out of the read-first file. Confirm.

## REPLACE BLOCKS
Each OLD was counted with Python in its file: exactly 1 occurrence (count printed by this reader after writing).

### REPLACE 1 [BRIEF] (F4a: timing duty without the hint)
<<<OLD
Each shape 5 times: quote the LARGEST and the median, not the smallest.
OLD>>>
<<<NEW
Each shape 5 times: quote all five times, and name the largest and the median.
NEW>>>

### REPLACE 2 [BRIEF] (F4b: no lane figure in the read-first brief)
<<<OLD
(the lane reports 224 rows at `H`: count your own, and explain
OLD>>>
<<<NEW
(count your own, and explain
NEW>>>

### REPLACE 3 [BRIEF] (F4c: binary counts without the hint; the red-per-new-test duty in general words)
<<<OLD
the final clean run's result and its binary count, laid beside (T1)'s binary count with the difference explained.
OLD>>>
<<<NEW
the final clean run's result and its binary count, laid beside (T1)'s binary count, any difference explained; and for each test the lane added (by name, from your test-list difference), the red row whose own log shows THAT test failing, or "no red row".
NEW>>>

### REPLACE 4 [BRIEF] (F4d: X-4 keeps the duty, not the pointer)
<<<OLD
- **X-4** (only the first string scanned): only the first string value of the input scanned, in the iteration order of the map type `serde_json` uses at `H` (find which, from `Cargo.lock` and the workspace's features at `H`, and say which key is "first" for the lane's test inputs).
OLD>>>
<<<NEW
- **X-4** (only the first string scanned): only the first string value the loop meets is scanned, the others skipped. Before it runs, say for each lane test input which value that is and why, from the type the input is held in at `H` (show it by program from `Cargo.lock` and the workspace's features, with a control).
NEW>>>

### REPLACE 5 [BRIEF] (F5: no long suite in the blind part; build the decisive cell's trees instead)
<<<OLD
Section 3's setup and (T1) may be STARTED as soon as section 0 is done; the (T1) log is not opened before your blind list is in STATUS.
OLD>>>
<<<NEW
Section 3's setup may be done as soon as section 0 is done. The ONE heavy run you may start during the blind part is the build of (P)'s two trees `Q/p0` and `Q/p1` (section 3's bins step, then `cargo test --manifest-path <tree>/Cargo.toml -p coagent-daemon --locked --offline --no-run`, each in its own target), before your probe file is added (adding it later rebuilds that one test). You may write the probe file and each probe's expected answer during the blind part, from the sources this section allows. (T1) does not start before (M) has ended (section 4's order).
NEW>>>

### REPLACE 6 [BRIEF] (F5: the order of the heavy runs, decisive first)
<<<OLD
## 4. What to check, in this order (TESTED = you ran it; READ = you read it). Time every run.
OLD>>>
<<<NEW
## 4. What to check, in this order (TESTED = you ran it; READ = you read it). Time every run.
**Order of heavy runs (one at a time, slot rule):** (P)'s builds and probes; (M) X-1 to X-6, then X-7 to X-9; (T); (F); (T1); (T2); (G); then the base re-makes of RULED 9. The cells that need no heavy run, (D), (W) and (N), are done first ((D) before any heavy run after the blind part) and otherwise while a heavy run is going. A NO GO reason you find is written in STATUS at once, with the time; the remaining cells still run.
NEW>>>

### REPLACE 7 [BRIEF] (F3c: the run folders as the code makes them)
<<<OLD
so the daemon tests' run folders (`$COAGENT_TOOLS/tmp/pg/<6 hex>/` and `$COAGENT_TOOLS/tmp/m1-daemon/runs/`, `crates/coagent-daemon/tests/p1p_support/mod.rs:114`, `tests/common/mod.rs:133` at `H` [READ]) and the red script's logs
OLD>>>
<<<NEW
so the daemon tests' run folders (`$COAGENT_TOOLS/tmp/pg/<6 hex>/`, `$COAGENT_TOOLS/tmp/m1-daemon/<8 hex>/`, `$COAGENT_TOOLS/tmp/la/`, `tmp/vn/` and `tmp/vx/`: `crates/coagent-daemon/tests/p1p_support/mod.rs:114`, `tests/common/mod.rs:133-145`, `tests/la_support/mod.rs:24`, `:205`, `:267` at `H` [READ]) and the red script's logs
NEW>>>

### REPLACE 8 [BRIEF] (F3a: HOME and TMPDIR inside Q for every run)
<<<OLD
In every shell that builds: `export COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0` (the channel
OLD>>>
<<<NEW
In every shell that builds: `export COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qsw-d6ffb56/home TMPDIR=/private/tmp/qsw-d6ffb56/tmpd` (`Q/home` and `Q/tmpd` made empty right after `mkdir` of `Q`; why: "Never the owner's home" below; UNRUN with the moved `HOME`: a build that fails only for it is `STOP Q4`) (the channel
NEW>>>

### REPLACE 9 [BRIEF] (F3a: the same in the (T1) block)
<<<OLD
bash -c 'export COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0; . /private/tmp/qsw-d6ffb56/h/scripts/env.sh
OLD>>>
<<<NEW
bash -c 'export COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qsw-d6ffb56/home TMPDIR=/private/tmp/qsw-d6ffb56/tmpd; . /private/tmp/qsw-d6ffb56/h/scripts/env.sh
NEW>>>

### REPLACE 10 [BRIEF] (F1: the binaries before the daemon tests in (T1))
<<<OLD
cargo test --manifest-path /private/tmp/qsw-d6ffb56/h/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?"
OLD>>>
<<<NEW
cargo build --manifest-path /private/tmp/qsw-d6ffb56/h/Cargo.toml --workspace --bins --locked --offline; echo "STEP bins exit $?"
cargo test --manifest-path /private/tmp/qsw-d6ffb56/h/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast; echo "STEP daemon exit $?"
NEW>>>

### REPLACE 11 [BRIEF] (F3a: the same for the red script)
<<<OLD
( cd /private/tmp/qsw-d6ffb56/c && COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools 
OLD>>>
<<<NEW
( cd /private/tmp/qsw-d6ffb56/c && HOME=/private/tmp/qsw-d6ffb56/home TMPDIR=/private/tmp/qsw-d6ffb56/tmpd COAGENT_TOOLS=/private/tmp/qsw-d6ffb56/tools 
NEW>>>

### REPLACE 12 [BRIEF] (F1, F6b, F6c: one target per tree; binaries first; the helper's lock)
<<<OLD
`Q/tmg` (the merged tree), `Q/trh` / `Q/trd` (release builds for the differential and the timing), `Q/tx<n>` / `Q/tpl<n>` / `Q/tp<n>`.
OLD>>>
<<<NEW
`Q/tmg` (the merged tree `Q/mg`), `Q/tfh` / `Q/tfd` (release: (F)'s trees `Q/fh` / `Q/fd`), `Q/tp1r` / `Q/tp0r` (release: (T) in `Q/p1` / `Q/p0`), `Q/tsh` (the scan helper `Q/scanhelp`), `Q/tcd` (the base red subset in `Q/cd`, RULED 9), `Q/tx<n>` / `Q/tpl<n>` / `Q/tp<n>`. **Binaries first:** the daemon's integration tests, your probes and the harness start `coagent-hook`, `coagent` and `coagent-mcp` from the folder beside `coagentd` and fail "not built" when they are absent (`crates/coagent-daemon/tests/p1p_support/mod.rs:44-55`, `tests/common/mod.rs:39-52` at `H` [READ]); `cargo test -p coagent-daemon` builds no other package's binary. So every such test run is preceded, in the same tree and target, by `cargo build --manifest-path <tree>/Cargo.toml --workspace --bins --locked --offline` (with `--release` for a release target). A run whose tests fail "not built" is void: never a kill, never a red. `Q/scanhelp` is outside the workspace and has no lock at first: its first build runs `--offline` without `--locked` (the scanner has no dependency, `crates/coagent-scanner/Cargo.toml:11` at `H` [READ]); quote the lock it writes; later builds `--locked`.
NEW>>>

### REPLACE 13 [BRIEF] (F6b: (T)'s targets)
<<<OLD
In a release build (`Q/trh`):
OLD>>>
<<<NEW
In release builds (`Q/p1` with target `Q/tp1r`; for the round trip at `D`, `Q/p0` with `Q/tp0r`; each after its bins step with `--release`):
NEW>>>

### REPLACE 14 [BRIEF] (F6a: the harness gets its own trees; the lane's runner is not run)
<<<OLD
Run the harness in release trees `Q/d` and `Q/h` (empty release targets) on the lane's two seeds
OLD>>>
<<<NEW
Run the harness in two trees of its own, `Q/fd` (archive of `D`) and `Q/fh` (archive of `H`), each plus the one harness test file copied into `crates/coagent-daemon/tests/` (`cmp` silent; `Q/d` and `Q/h` stay unedited), with empty release targets `Q/tfd` and `Q/tfh`. Do NOT run the lane's runner script: read it, say what it sets (it may name the project's tools folder and set no `COAGENT_TOOLS`), and do its steps by your own commands under section 3's toolchain lines, every output file inside `Q`. The planted trees `Q/pl<n>` carry the same file. Run on the lane's two seeds
NEW>>>

### REPLACE 15 [BRIEF] (F1: the mutants' binaries)
<<<OLD
and `cargo test --manifest-path <copy>/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test sw_scan --lib -- --test-threads=1` (UNRUN; correct the form once if cargo refuses it).
OLD>>>
<<<NEW
and, after section 3's bins step in that copy and target, `cargo test --manifest-path <copy>/Cargo.toml -p coagent-daemon --locked --offline --no-fail-fast --test sw_scan --lib -- --test-threads=1` (UNRUN; correct the form once if cargo refuses it).
NEW>>>

### REPLACE 16 [BRIEF] (F3a, F3b, F3f: the test binaries' own HOME; trees directly under Q; leftovers after every run)
<<<OLD
never `~/.claude`, `~/.claude.json`, any `CLAUDE_CONFIG_DIR`, `<proj>/4_Credentials/.claude` or `~/Library/Application Support/CoAgent`.
OLD>>>
<<<NEW
never `~/.claude`, `~/.claude.json`, any `CLAUDE_CONFIG_DIR`, `<proj>/4_Credentials/.claude` or `~/Library/Application Support/CoAgent`. **Your own shell's `HOME` and `TMPDIR` too:** the test binaries themselves (not only the daemons they start) inherit your environment, and the red script builds whole variants, one of which writes a file under `$HOME` from inside the engine (`crates/coagent-daemon/src/engine.rs:483-487` at `H` [READ], variant `write_home`). So every cargo, test and script run of yours has `HOME` and `TMPDIR` inside `Q` (section 3's toolchain line). Before your first heavy run and after the last: `ls -la ~/.coagent-red` (expected: no such file; a file there is `STOP Q<n>`, touched by nothing). **Trees sit directly under `Q`:** the daemon's unit tests write to `<tree>/../tools/tmp/m1-daemon/` by `CARGO_MANIFEST_DIR`, whatever `COAGENT_TOOLS` says (`crates/coagent-daemon/src/datadir.rs:1278-1281`, `store.rs:839-841` at `H` [READ]); for a tree directly under `Q` that is `Q/tools/tmp/m1-daemon/`, beside the rest.
- **Leftover processes, after EVERY run of yours that starts a daemon, a relay, a hook or a test binary** (a probe, a mutant, a harness run, a timing, a suite, the red script, the merged tree), once that run has ended and before the next starts: `pgrep -fl '/private/tmp/qsw-d6ffb5[6]'` (the bracket keeps the command from matching a shell whose own arguments hold the pattern). You tell your processes from other seats' by that path alone: every binary you run, and every relay and guard your daemons start (`coagentd relay-guard` → `coagent relay`, both from the daemon's own binary folder, `crates/coagent-daemon/src/relay_child.rs:4-5`, `:310-315`, `:622-630` at `H` [READ]), runs from a target under `Q`. A process without a `Q` path is never touched. For each line of yours that is not a run still going or your own status loop (whose pid you recorded): write it in STATUS, then stop it by its pid as (T1) says. Each leftover is a finding against the run that started it (name the test from the run folder's `TEST` file where there is one).
NEW>>>

### REPLACE 17 [BRIEF] (F3d: a row re-run overwrites the whole run's logs)
<<<OLD
re-run that row alone (`RED_ONLY='^<name>$'`) under the slot rule, both results quoted.
OLD>>>
<<<NEW
re-run that row alone (`RED_ONLY='^<name>$'`) under the slot rule, both results quoted. Before any such re-run, copy the whole run's row logs and `final_green.log` into the evidence folder (logs you have read): a `RED_ONLY` run writes the same row log name again AND runs the whole final clean run again into the same `final_green.log` (`scripts/red-controls-daemon.sh` at `H`, its row loop and its final block [READ]), which also makes it a long run.
NEW>>>

### REPLACE 18 [BRIEF] (the rulings: heading)
<<<OLD
## FOR THE COORDINATOR TO RULE (the drafter's points; this section becomes RULED BY THE COORDINATOR at issue)
OLD>>>
<<<NEW
## RULED BY THE COORDINATOR (Friday, 2026-12-11 `<hh:mm>` AEDT; binding)
Each of points 1 to 7 is ruled AS RECOMMENDED: the option marked **Recommend** is the ruling, and the other option is struck. Points 8 to 10 are added.
NEW>>>

### REPLACE 19 [BRIEF] (the rulings: ruling (2)'s direction, the re-makes, "Measured")
<<<OLD
a commission claim that the landed text does not make is graded as the AFTER-BLIND rules (see its RULED, item proposed there).
OLD>>>
<<<NEW
a commission claim that the landed text does not make is graded as the AFTER-BLIND rules (see its RULED, item 8).
8. **Your comparer tests both directions.** It counts as a failure a cell the head made looser than the rule (a flagged, over-bound or unscanned share asked at the lower tier; any non-share answer or activity line moved) AND a cell the head left stricter than the rule (a share whose every text is clean still asked at the higher tier or with the flagged-or-unscanned reason: a lost promise). Each direction gets its own planted must-fire case, made in a COPY of a real output and run before your comparer judges any real output; the lane's comparer is run on the same plants and each result quoted.
9. **Re-made by you, whatever the lane's STATUS says of them** (no lane run of these is evidence for this check): (F)'s two-head differential and PL-1 to PL-4; (S)'s test list at `D`; and the red subset of `<lb>` Item 0 (5) at `D`, run once in its own archive copy `Q/cd` (directly under `Q`) with its own target `Q/tcd` and its own tools folder `Q/tools-d` (the same two links as `Q/tools`, so its logs go to `Q/tools-d/tmp/m1-daemon-red/` and not over (T2)'s; its socket paths are 2 bytes longer: say so beside section 3's figure), after (G). In point 1's cut order it is cut right after X-7 to X-9.
10. **A committed sentence that says a figure was measured** where the measurement it rests on is a lane run that began before 19:14:31 and was not re-run after: Minor if your own fresh run confirms the figure; NO GO (N5) if it does not.
NEW>>>

### REPLACE 20 [BRIEF] (F8a, coordinator item 2, only if ruled (a): which comparer N3 means)
<<<OLD
a planted loosening that the comparison does not fail. **At most 2.**
OLD>>>
<<<NEW
a planted loosening that YOUR comparer, on your own runs, does not fail (a plant that only the lane's comparer misses is a Major against the lane's evidence, not N3). **At most 2.**
NEW>>>

### REPLACE 1 [AFTER] (the rulings: the proposed items become ruled; the void lane runs named here, not in the brief)
<<<OLD
PROPOSED by the drafter for the coordinator to rule (each with the drafter's recommendation; delete or confirm at issue):
OLD>>>
<<<NEW
The lane's two-head differential, its four planted loosenings, its base red subset and its base test list all began before 19:14:31 and were not re-run (section 3's table): they count for nothing, and your brief's RULED 9 makes you re-make each.

Ruled by the coordinator as the drafter recommended (Friday, `2026-12-11 <hh:mm> AEDT`): items 3 to 9 bind as written below, items 5 and 9 as rewritten at the second read:
NEW>>>

### REPLACE 2 [AFTER] (F2, F8c: item 5's premise was false)
<<<OLD
5. **The comparer's "allowed class unchanged" mask:** a clean share that stays T3 at `H` is strict (fails safe), so it is a Major against the lane's promise ("`Some(false)` when every scanned text is clean"), not a NO GO. Recommend: Major if you find one, Note if none exists in your runs.
OLD>>>
<<<NEW
5. **The strict direction.** A real cell of your fresh runs where a share whose every text is clean stays at T3 at `H` fails safe: a Major against the lane's promise ("`Some(false)` when every scanned text is clean"), not a NO GO. A planted such cell (your brief's RULED 8) that the LANE's comparer passes is a Major against the lane's evidence, not a NO GO. The second reader reads `compare.py:135-138` as failing such a cell (section 4); confirm or reject by the plant.
NEW>>>

### REPLACE 3 [AFTER] (F8b: the coordinator's ruling on "Measured" replaces the drafted Note)
<<<OLD
9. **The pre-sleep differential under the DAEMON.md "Measured" sentence:** if your (F) on fresh runs gives the same result, the sentence stands (a Note that it was measured before the sleep); if your (F) finds a difference outside the allowed class, the sentence is a claim beyond the measurement about protection: graded by item 1. Recommend: as written.
OLD>>>
<<<NEW
9. **A "Measured" sentence resting on pre-sleep runs** (above all DAEMON.md §8's sentence on the lane's two-head differential, begun 17:50 to 17:53 and never re-run): Minor if your own fresh run confirms the figure it states; NO GO (N5) if it does not (the coordinator's ruling; your brief's RULED 10).
NEW>>>

### REPLACE 4 [AFTER] (F2: the mask bullet corrected at source)
<<<OLD
- **A clean share that stays T3 at the head is NOT a failure:** the comparer counts it as "allowed class unchanged" and exits 0 (its `unchanged_allowed` branch). The lane's figure was 0 [S, void run]. So a head that lost the T2 for some clean shape would still pass. The planted loosenings all loosen TOWARD clean; none tests this direction. Make that a failure in your comparer, or show the count with a must-fire control.
OLD>>>
<<<NEW
- **`unchanged_allowed` is not a mask for a clean share left at T3** (second reader, READ `compare.py`): for a cell it classes as a clean share it sets `exp = transform(base)` and records a failure when the head differs (`:135-138`), so a head that left `(Share, T3)` and the flagged-or-unscanned reason in place FAILS. `unchanged_allowed` (`:141-142`) counts only cells where `transform` changes nothing in the base's answer (no `(Share, T3)` and no `; why: shares content that was flagged or not scanned` in it) and the head equals the base; activity reasons the same way (`:169`). The planted loosenings all loosen toward clean; your brief's RULED 8 plants the other direction too. What this comparer cannot see is whatever its Python reading of R1 (`share_strings`, `:47-77`) classes differently from the daemon: say what your corpus holds of such cells.
NEW>>>

### REPLACE 5 [AFTER] (F2: the first attack re-aimed)
<<<OLD
**What I would attack first:** (1) the comparer's "allowed class unchanged" mask, with your own comparer that fails on it, on fresh runs at `D` and `H`;
OLD>>>
<<<NEW
**What I would attack first:** (1) your own comparer with both directions planted (your brief's RULED 8), on fresh runs at `D` and `H`, and the lane's comparer on the same plants;
NEW>>>

### REPLACE 6 [AFTER] (F7: candidates for X-7 to X-9, after the blind part)
<<<OLD
(3) X-4 with the sorted key order, and X-6;
OLD>>>
<<<NEW
(3) X-4 with the sorted key order, and X-6; candidates for your X-7 to X-9 (the second reader's, UNRUN): `gate.rs:576-578` answering `Some(false)` (an input with no string read as clean; should be noticed by `sw_d`'s "only null values", `sw_scan.rs:321`, and the unit row `gate.rs:745`), and `any` read as `all` at `:602` (unit row `:731-734`, `sw_e`'s flagged `re`);
NEW>>>

## NOT READ / NOT ESTABLISHED
- NOT READ: the lane brief beyond Item 0 (`:63-71`) and a search; `<a1>`; the lane STATUS beyond a search; `tests/sw_scan.rs` beyond the test names and the fixture lines cited; `tests/la_support/` beyond a search; `zz_sw_diff.rs` beyond a search; `plant.py`, `zz_sw_timing.rs`, `bytescan.py` and `<lsw>/out/`; the policy crate; `engine.rs` beyond `:476-495`; the QA-GATE-BIND check brief (cited by BRIEF, not re-read); `heavy_runs.sh`; the QA-LINK-UI AFTER-BLIND and its addendum; BRIEF's sections 5 to 7 beyond what F8 cites.
- NOT ESTABLISHED: that moving `HOME` into `Q` breaks no build (UNRUN; REPLACE 8 makes such a failure `STOP Q4`); whether any test reachable in the `write_home` row runs an engine in-process with the real `HOME` (the reason for F3a); the longest daemon name used by any test (only `start("…")` literals were searched; 5 bytes); every per-run figure in F5, which is an estimate; whether `pgrep -f` matches its parent shell in the check's own tool (it did not here).
