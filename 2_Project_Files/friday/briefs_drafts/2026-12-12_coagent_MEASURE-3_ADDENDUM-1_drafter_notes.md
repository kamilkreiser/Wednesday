# MEASURE-3 ADDENDUM-1: drafter's notes (2026-12-12, about 11:05 AEDT)

R = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. OLD = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`. NEW = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. Read verbs only in R.

## Commands run (one line each)
1. Read the brief whole (270 lines), and the LINK-UI ADDENDUM-2 (form model).
2. `git -C R diff --stat OLD NEW` (59 files, 9482+/150-).
3. `git -C R log --oneline OLD..NEW` (32 commits).
4. `git -C R diff --stat OLD NEW -- crates/coagent-hook apps/desktop/src-tauri/src/service apps/desktop/src-tauri/tests/sv_support …/sv_stranger_never_running.rs …/sv_adopt_only_protected.rs …/as_daemon …/sv_seam_is_test_only.rs crates/coagent-ipc crates/coagent-daemon docs/DAEMON.md docs/M0-OUTCOMES.md spikes scripts/env.sh 1_Project_Definition` printed NOTHING; control in the same command: `-- client.rs README.md` printed 2 files.
5. `git -C R show --stat c816a20` (the "dead_code allowance for sv_support" commit touches only `as_join_blob_not_logged.rs`); `git -C R log OLD..NEW -- apps/desktop/src-tauri/tests/sv_support` printed nothing.
6. `git -C R diff OLD NEW -- apps/desktop/src-tauri/src/client.rs`.
7. `git -C R show OLD:client.rs | sed -n 255,298p` and `NEW:client.rs | sed -n 284,330p` (text equal; offset +31).
8. `git -C R grep -n` at OLD and NEW in client.rs for `IPC_VERSION))`, `pub fn data_dir`, `fn code_of`, `pub fn new`, `pub struct Client`, `pub enum ClientError` (259→290, 276→307, 285→316, 199→230, 223→254).
9. `git -C R diff OLD NEW -- apps/desktop/README.md apps/desktop/Cargo.toml apps/desktop/src-tauri/Cargo.toml`.
10. `git -C R show OLD:apps/desktop/README.md | sed -n 95,126p`; NEW `sed -n 96,111p` (99→100, 109→110, text equal).
11. `git -C R diff -U0 OLD NEW -- BACKLOG.md | grep '^@@'` (one hunk `-2267,0 +2268,179`: pure append); `wc -l` OLD = 2267.
12. `git -C R show <OLD|NEW>:BACKLOG.md | grep -n -F -f _scratch_MEASURE-3_pat1.txt` (both titles at :2181 and :2242 in both).
13. NEW BACKLOG `:2268-2446` with `grep -c -i -F -f _scratch_MEASURE-3_pat2.txt` = 0; control `:2170-2267` = 9; NEW `wc -l` = 2446.
14. NEW BACKLOG `:2268-2446` titles listed (`grep -n -e '^- \['`), read by eye: LINK-UI, WIZARD, RELAY-NOTES, PAIR-HARDEN, root-workspace items only.
15. `git -C R show NEW:spikes/lib/rustenv.sh | head -n 40`; `git -C R ls-tree --name-only NEW spikes/`.
16. `ls <project>/tools/cargo/registry/cache` and its `index.crates.io-…` folder filtered for the 5 crates added to `apps/desktop/Cargo.lock` (all 5 present; control `tauri-2.13.0` present).
17. `git -C R diff -U0 OLD NEW -- apps/desktop/Cargo.lock | grep +name/+version` (5 packages added).
18. `git -C R diff OLD NEW -- apps/desktop/src-tauri/src/lib.rs` (new `pub mod link`, `pub mod setup`, `setup::addon::at_start()` in `run()`).
19. `git -C R ls-tree --name-only NEW apps/desktop/src-tauri/tests/ | grep -c m3_` = 0; control `sv_` = 18.
20. `git -C R show NEW:…/setup/addon.rs | sed -n 1,45p` and `118-135,180-200p`; `git -C R grep -n 'pub fn' NEW -- …/src/setup …/src/link.rs`; `NEW:…/link.rs | sed -n 355,400p`.
21. `git -C R merge-base OLD NEW` = OLD; `git -C R ls-remote origin refs/heads/measure-3` printed nothing; `git -C R log --oneline -1 measure-3` = "unknown revision"; `git -C R ls-remote origin refs/heads/main` = NEW (at 11:04:09 AEDT, `date`).
22. `git -C R ls-tree --name-only NEW spikes/U-C1-owner-channel-facts` printed nothing; control `spikes/U-B2-host-facts` printed.
23. `git -C R log --oneline OLD..NEW -- <path>` for client.rs, README.md, BACKLOG.md, the three app Cargo files, lib.rs.
24. In B: `ls | grep` for the open lanes' briefs; `grep -n -i -A8 -F -f _scratch_MEASURE-3_pat3.txt` (OWNED lines) over SCANNER-WIRE, ROSTER-NOTES, AUDIT-NOTES, DAEMON-LEFTOVERS, KNOWN-TOOLS, APP-NOTES briefs; `sed -n` of the truncated OWNED lines.
(Scratch pattern files written in B: `_scratch_MEASURE-3_pat1.txt`, `_pat2.txt`, `_pat3.txt`.)

## Counts
- **moved: 4** (`client.rs:259-262`→`:290-293`, `client.rs:276-296`→`:307-327`, `README.md:99`→`:100`, `README.md:109`→`:110`). Plus `code_of` (cited by name) now at `:230`, unchanged.
- **CHANGED: 0** cited lines. One cited-by-section item changed in content without effect: `apps/desktop/src-tauri/Cargo.toml` `[dependencies]` gained `tauri-plugin-dialog.workspace = true`; the brief's claim on it (path dependency on `../../../crates`) still holds.
- **same: 87** by my tally (40 from Item 0's list, 47 more in the body: sv_support 7, service 13, daemon.rs 2, unix.rs 4, login/uninstall 2, datadir 2, rustenv 1, hook 4, engine 1, DAEMON.md 1, p1p 1, sv_stranger 2, redact.py 5, U-B2 RESULT 1, relay_child 1), plus the two BACKLOG titles at the same lines. The tally is a hand count of the brief's citations; the "same" status rests on command 4 (empty diff over every containing path, with control), not on a line-by-line read.
- No measurement row's expected answer is affected [RAN for files; DR for the rows].

## Commits of OLD..NEW that touch a cited or lane-relevant file
- `13c431e` LINK-UI: screen 6 links by the short code (wip): client.rs, lib.rs, BACKLOG.md.
- `98da940` LINK-UI: rustfmt; the join_code arm: client.rs.
- `00e5f63` WIZARD part 2: README.md, lib.rs, BACKLOG.md.
- `23b11ba` WIZARD item 1: pin tauri-plugin-dialog 2.9.0: apps/desktop/Cargo.toml, Cargo.lock, src-tauri/Cargo.toml (the harness build compiles these).
- `d1fa16e`, `4e95348`, `82617ae` WIZARD: lib.rs (new `setup` module, `at_start`).
- BACKLOG.md only (appends): `6afbe28`, `bda5b6a`, `aa27664`, `87eae0c`, `ab868f0`, `82c0fc5`, `ec3e8ac`, `14a0cd6`, `00afbf1`, `0ab4c22`, `1d4f136`.
- None touches the hook, the service, sv_support, the ipc crate or the daemon crate.

## Outcome walk (Item 0 under brief + addendum)
1. All cited lines `same` except the four listed as moved: addendum section 4, Item 0 sentence "This addendum's section 2 is the expected result at NEW …" applies; Item 0 passes. One sentence.
2. A moved line: if listed, the same sentence as 1; if not listed, "A line moved that section 2 does not list: write it in STATUS as `moved to :n (not in ADDENDUM-1)` and go on." One sentence each.
3. A CHANGED line that the addendum lists: none is listed as CHANGED (section 2 says so). The one content change named, the app `Cargo.toml` `[dependencies]` line, is in section 3, not in Item 0's list, so no Item 0 sentence fires; the build sentence (`--offline`, `STOP Q5` if a download is needed) covers it. Vacuous case, no conflict.
4. A CHANGED line not listed: "A line CHANGED that section 2 does not list: `STOP Q1`, whether or not an expected answer rests on it." This replaces the brief's narrower rule (Item 0 and section 6 "a CHANGED line that a row's expected answer rests on"); the addendum wins, so only one applies.
5. Main is no longer NEW at launch: section 4's replaced FIRST sentence (STATUS diff --stat, `STOP Q1: main is <new>, not 1d4f136; measure which?`). Item 0 is never reached. One sentence. (Main moving AFTER the cut is section 8's "still measures 1d4f136" plus section 6 F1's "write its SHA and WAIT": different moments, they agree.)
No text fix needed after the walk.

## NOT checked, and why
- The second reader's findings file: not read (the brief says its 26 changes are in it; the task made it optional).
- Notes 35 and 35b and the MEASURE-2, APP-NOTES, GATE-BIND briefs' cited lines: outside R, unchanged by the 32 commits.
- Every line of the 87 `same` citations by eye: not needed; the empty diff over the containing paths, with control, is the evidence.
- Whether the root build (step 1) still builds offline: root `Cargo.lock` unchanged at NEW, but `coagent-crypto`, `coagent-proto` and `coagent-cli` sources changed (PAIR-HARDEN, RELAY-NOTES); no new crate, so no download [DR].
- Whether the harness build of the app at NEW compiles with `--offline`: only the cache presence of the 5 new crates was checked, not their transitive features [DR].
- The pre-existing `plugin::` module (public at OLD too, may write the add-on): not in the brief's forbidden-name list then either; I added only `setup` (new at NEW). See Q3.
- Whether APP-NOTES is open, merged elsewhere or withdrawn: no APP-NOTES commit is in OLD..NEW; Friday's open list omits it. See Q1.
- The seats' worktrees: not read (rule).

## Questions for Friday (each with my recommended answer)
1. APP-NOTES has an issued brief owning `service/**`, `sv_*` tests and `apps/desktop/README.md`, is not in OLD..NEW and is not in your open list. Is it open? Recommend: confirm; if withdrawn or parked, cut the APP-NOTES clause from section 8's NEW sentence (the rest still holds).
2. The addendum widens Item 0's STOP to "any CHANGED line not in section 2". Accept? Recommend yes: at a known base, an unlisted CHANGED line means the addendum is wrong, and that is the coordinator's to see.
3. Add `plugin::` (render functions writing into CoAgent's folder) to the harness's forbidden names as well as `setup`? Recommend yes, same zero-count check; it costs nothing and closes a gap the brief had at OLD too.
4. WIZARD and PAIR-HARDEN are also in NEW, not only RELAY-NOTES and LINK-UI. Name them in section 8 as the addendum does? Recommend yes (already written).
5. The FIRST-check STOP line now names its question (`measure which?`). Keep, or keep the brief's bare `STOP Q1`? Recommend keep: it says what the answer must decide.
6. Fill `@@LSREMOTE-LINE@@` with your own `ls-remote` read and time before issue (mine at 11:04:09 AEDT printed NEW). Recommend: re-read at issue, since five lanes may land.
