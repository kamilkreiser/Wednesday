VERDICT: NO GO — head cf0e2bea9e9359dad177ee15093d2430eed1ba01

**Check:** QA-DAEMON-LEFTOVERS, an independent check of lane DAEMON-LEFTOVERS (H1). It covers `git diff D H`: D = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c, H = cf0e2bea9e9359dad177ee15093d2430eed1ba01. Brief: `<bd>/2026-12-12_coagent_QA-DAEMON-LEFTOVERS_check_brief.md`. STATUS: `<proj>/5_Project_History/STATUS_QA_DAEMON_LEFTOVERS.md`. Evidence: `gate_daemon_leftovers_tests/`. Started 2026-12-12 01:32:12 AEDT.

## BLUF
1. **The stuck-guard relay is now stopped, and nothing else was signalled.** When the daemon has to kill a stuck relay guard, it now stops that guard's relay by its pid at `end`, `shutdown` and SIGTERM. At D the relay stays alive in all three. My sibling `coagent relay` stayed alive in every case. The narrowed name-kill plant (PL-1) was caught.
2. **Nothing the installed app reads changed.** `end` with no session gives the same bytes as D. `pairing.state` "waiting" is unchanged. The `status` key paths in the states `aw_off` scripts are unchanged. The new fields appear only where the rulings place them. One differential pair is fully clean with class (v) on. The other pairs differ only in cells that also differ between two runs of one tree.
3. **Each new test goes red on its own property under its row.** That holds for 16 of 16 rows in the red-script subset, and by hand for every lane variant, including the SIGTERM case that has no row.
   - The lane's tests do NOT hold four of its new branches. Mutants X-8, X-7, X-1 and X-9 each survive every lane test, and each moves an outcome on an input of mine.
   - **This is the NO GO (N2).**
4. **F-F row:** my counts show H missing the break 3 times in 20 and D 1 time in 20. The one-sided Fisher p is 0.30, so H's rate is not shown higher. This is a flaky row that predates the lane (Major, for the owning lane), not a NO GO.
5. **Merge readiness:** the merge with `main` (M) conflicts only in `BACKLOG.md` and resolves M first. The merged tree's daemon suite is green, 409 passed, 0 failed, 2 ignored, equal to H. After PAIR-HARDEN (P) lands, the daemon suite, the `dl_` tests and the F-F series must be re-run.

## Findings against the lane
**NO GO reasons (N2; RULED 3: a surviving mutant on one of the lane's own new branches that moves an outcome on an input of my (P)).** The brief caps N2 at "At most 2". I list the two RULED 3 names most directly (X-8 by its 3 s rule; X-7 the AFTER-BLIND predicted) as the NO GO reasons. X-1 and X-9 meet N2's wording just as well; they are written under them as findings over the cap, with the reading of the cap put to the coordinator. All four are in the fix list.

**N2-1 (X-8: the saved-port retry's scope is unguarded).** `crates/coagent-daemon/src/engine.rs:3450` and `:3502` (`ensure_own_relay(false)` in `on_tick` and `on_relay_exited`), with `:1065-1122`.
- What it shows: with both calls given `true`, the mutant survives all 14 `dl_` tests.
- My input: the daemon's own relay killed by pid, with my listener taking its port 1 ms later. X-8 then holds the next `status` for **3.158 s, twice**; H answers in 0.039 s and 0.034 s, and D in 0.070 s.
- RULED 3 names an IPC answer held 3 s or more on this path as an outcome.
- Reproduction: `/usr/bin/python3 -B /private/tmp/qdl-cf0e2be/probe/p.py /private/tmp/qdl-cf0e2be/tx8/debug r x8` (then the same against `th/debug`).
- Fix: add a `dl_saved_port` case that kills the relay child by its `status.relay.relay_pid` while another listener takes its port. It should assert that every `status` in the next 5 s answers in under 1 s and that the relay moves to a new port (the single try kept).

**N2-2 (X-7: the saved-port retry window is unguarded between 3 s and 4.5 s).** `engine.rs` `SAVED_PORT_RETRY_FOR` (3 s), in `ensure_own_relay`.
- What it shows: the 4.5 s mutant survives `dl_saved_port`, whose holds are 1 s and 5 s.
- My input: the saved port held 3.5 s from the daemon's spawn. H takes a NEW port and writes `relay_moved_line` (twice). X-7 keeps the SAVED port, with no moved line (twice).
- Reproduction: `/usr/bin/python3 -B /private/tmp/qdl-cf0e2be/probe/p.py /private/tmp/qdl-cf0e2be/tx7/debug r item7`.
- Fix: add a case at the window's edge, a hold that ends between 3 s and 4 s after the daemon's FIRST failed try. Time it from the daemon's first failure (a log line, or a test hook), not from spawn. Alternatively, a unit test of the retry loop with a fake clock.

**Over the cap, same kind (graded Major here because of the cap; the coordinator rules whether they are N2):**
- **X-1 (the order "signal BEFORE the guard is reaped" is unguarded).** `relay_child.rs:421-445` (stop arm).
  - What it shows: the mutant moves `relay_stopped` and the kill after the guard's reap, and survives `dl_orphan`.
  - My input: the relay SIGKILLed by me while its guard is SIGSTOPped, so it is a zombie; `/bin/kill -0` exits 0 and `ps` shows `Z`. In this case H's stop line ends "; its relay was stopped by pid" (3 of 3, twice). X-1's line has no suffix (3 of 3, twice).
  - Only the log text moves. The danger X-1 opens is a pid reuse, which is timing-only.
  - Reproduction: `p.py /private/tmp/qdl-cf0e2be/tx1/debug r item1`.
  - Fix: add a `dl_orphan` case for the zombie: kill the relay by pid while the guard is stopped, then assert the suffix. That pins the order.
- **X-9 (once per CHANGE is unguarded across two changes).** `engine.rs:3080-3095` (Down arm).
  - What it shows: logging the per-attempt line once per process survives `dl_cert_line` and `dn_cert`, which each have one change.
  - My input: two identity changes of the host, with the guest's refused attempts while the host was down in between. H logs the line 2 times in total; X-9 logs it 1 time (design-06's text is 2 at both).
  - Reproduction: `p.py /private/tmp/qdl-cf0e2be/tx9/debug r item9`.
  - Fix: a `dl_cert_line` case with a second change after other-cause Downs, asserting 2 lines.

**Major**
- **The F-F row (`COAGENT_RED_DAEMON|seal_without_place`, recovery_repro) is flaky at both trees.** H was green (missed the break) 3/20, D 1/20, and the uncounted second H target 1/5. Every RED is at recovery_repro.rs:869:5. By RULED 4 row 2 this is a Major: a flaky row that predates the lane, for the owning lane, not a NO GO.
  - The lane's record (base 0 of 9 plus 23 of 23) never saw D miss.
  - Reproduction: Q/bin/ff.sh (series table Q/ff/series.tsv).
  - Fix (owning lane): make the V12/R4 recovery test deterministic, or count it under an explicit repeat rule.

**Minor**
- X-2 (no `wait_pid_gone` after the guard's death): every probe case is the same as H. A SIGKILLed relay is gone before the reply. The effect is a wait for a process to be gone, which is timing-only (RULED 3). Minor by reading: under load, a reply could precede the relay's exit.
- X-3 (the relay signalled at every stop): EQUIVALENT except for a pid reuse. When the guard is not stopped it has reaped its relay before `pid_alive` asks (probe: no suffix, relay gone). That leaves a timing-only reuse window, so Minor.
- X-10 (latch on `connected`): it moved no outcome I could build. In 400+ reads at 20 ms, across line and code pairings and both roles, no read showed `confirming` with connected true. Minor by RULED 3.

**Notes**
- In the zombie case H prints "its relay was stopped by pid" about a relay that had already exited. The KILL went to a zombie. The words are true of the signal sent, not of a running relay that was stopped.
- `engine.rs:2535`: the comment's reason "(the installed app compares it)" is not in the app source at H or M, which only reads `ended == true` (session.rs:125). The bytes are unchanged, so the claim stands; only its reason does not.
- These existing comments predate the lane and are now wider than the code (for the next lane):
  - `engine.rs` Down arm, "the flag clears only on a successful attach": any other-cause Down clears it too, as my Item 9 probe shows.
  - `relay_child.rs` `kill_pid` doc, "Used only … when that guard has died": it is now also used while the guard lives.
- The DL-1 SIGTERM case has no red row. By hand it is RED under `stop_leaves_relay` at :131.
- Commit `5f1b881`'s message still describes the withdrawn Item 8. That is history, not a byte of H's tree.
- After an `end` with the peer never proven, `pairing.state` stays "confirming" for the daemon's life, in both roles. The lane wrote this down as the owner's to rule.
- At a restore with a busy saved port, the daemon answers no IPC for about 2.65 to 3.3 s (D: at once). That is by design (`<lb>` Item 7), but the owner should know.
- The `docs/DAEMON.md` and M0-OUTCOMES figures for the :2196 shape (14.4/11.5/18.3 s against 8.2/12.5/48.9 s) were not re-measured by me. The lane's files show them (SHOWN). Two of the three "before" runs were faster than the "after" ones.

**Open (not the lane's)**
- At 06:11:15 something outside my runs sent SIGKILL to `cargo` (pid 13237), in my (T) run 3 at D, and the test's outside relay was gone with it. The orphaned test binary and its two daemons (Q paths) were recorded and stopped by pid with TERM. The run was VOID and re-run. Cause unknown.

## Findings against the coordinator
1. **The PL-1 literal in `<lb>` (:273), `pkill -f "coagent relay"`, is unsafe on a shared machine.** It would kill other seats' relays. RULED 3's narrowed pattern was run instead.
2. **The brief's PL-1 anchor `kill_pid(relay_pid).await;` occurs 2 times in Q/h.** The other one is the banner path, :393. I narrowed it once to the stop arm's two lines.
3. **The addendum files' birth times do not fit the lane's read times.**
   - `<a1>` was born 19:18:29; the lane says it read it whole at 19:17.
   - `<a2>` was born 21:42:18 against the lane's 21:05.
   - `<a4>` and `<a5>` were born 00:15:16 against the lane's ≈23:58 and ≈00:13.
   - The lane's ADDENDUM-4 comparison run ended (00:12:35) before `<a4>` existed.
4. **The F-F record (ADDENDA 4/5's words, "head was green 5 times on record against base 0 …") misses that D also misses the break.** D was green 1 of 20 in my series.
5. **The N2 cap "At most 2" is unclear.** Four survivors meet N2's wording (X-8, X-7, X-1, X-9). I listed two as the NO GO reasons and two over the cap. Please rule.
6. **`<lb>` §8's "everything else is a failure" has no class for harness races outside class (v)'s three paths.** In my differential those cells are `verify.*` words, `pending_exchanges`, `epoch`, `connected`/`last_proven_frame_s` at `just_paired_*`. All are in my same-tree set, and no lane line touches them. I judged them noise, not N3, and stood on the clean pair 11a. Please confirm or rule otherwise.
7. **RULED 8's question (the combined state).** While an ended session exists, D and H both ACCEPT a new `invite` and a new `invite_code`: the pairing goes to `waiting` and a line or code comes back.
   - H then answers `end` with `{"already_ended":true,"ended":true,"pairing_ended":true}` (BOTH fields); D answers `{"ended":true}`.
   - Is that the ruled answer? `<lb>` Item 3's "added to the existing reply in the same way" reads as yes.
   - Should a new pairing be refused while an ended session exists? Neither tree refuses it.
8. **Landing sentences, against my runs.**
   - (i) holds.
   - (ii) holds at H, with H at 5.1 to 16.8 s on `dl_reconnect`. At D the same test took 39.6 s, 45.7 s and more than 60 s. "Up to a minute and a half" rests on the SERVICES runs. I would sign: "the two sides link again in about 5 to 17 seconds on our test (at most about 25), where before it took 40 seconds to over a minute".
   - (iii) holds; add: "if the old address frees within 3 seconds; meanwhile the daemon answers nothing for up to about 3 seconds".
   - (iv) holds. Allowed classes only; the app reads `ended == true` and `pairing.state == "waiting"`.
   - (v) holds. Add: "after an `end` before the other side proved itself, it keeps saying 'confirming'".
9. **The differential was run on debug builds**, per the brief's ruling. `<lb>` §8 names release builds.
10. **Item 11 after `end`:** whether an ended, unproven pairing should read `failed` is still the owner's to rule. The lane raised it, and my probes confirm the behaviour in both roles.

## Merge readiness
- **Merge with M:** in scratch `Q/mg`, with no remote, merging `m` into `h` conflicts in `BACKLOG.md` only.
  - It was resolved by program, keeping M's file as a byte prefix of the result (442835 B).
  - The merged build inputs (`crates scripts Cargo.toml Cargo.lock`) equal H's: 0 lines of difference.
  - (G) merged-tree run: green. Bins build exit 0; `cargo test -p coagent-daemon` gave 92 result lines, all ok, 409 passed, 0 failed, 2 ignored, equal to T1 at H (06:20:00-06:54:05, target Q/tmg from empty). No red, so no N6.
- **RULED 5 (after P):** P changes `coagent-crypto` and `coagent-proto`, which `coagent-daemon` depends on (Cargo.toml :23-24). The merge-in addendum after P must re-run the daemon suite, the lane's 14 `dl_` tests and the F-F series, because (F) found the row flaky.

**RULED 2:** this check ran the red script on its 16-row subset (RED_ONLY), with the script's own final clean run, and NOT whole; the other 211 rows were not run.

**RULED 8:** recorded under finding against the coordinator 7, not graded.

## For the owner, in plain words
- **What changed for you.**
  - If CoAgent's background program has to force-stop the helper that guards its own relay, it now stops that relay too. I watched it happen 9 times; another relay running beside it was never touched.
  - After a relay outage, the two sides found each other again in 5 to 17 seconds in my runs. Before this lane the same test took 40 seconds to over a minute.
  - A daemon restarted quickly keeps its relay address if the old one frees within 3 seconds. It answers nothing for those few seconds.
  - Nothing the app reads changed. The new words and fields are there for the app to use later.
- **What is still not protected.** The new tests would not notice if someone loosened four of the new rules:
  - the 3-second window;
  - keeping the retry to restarts only;
  - the order that makes the stop safe against a recycled process number;
  - the identity line repeating on a second change.

  That is why this is a NO GO: the code is right today, but nothing holds it there. The relay the app itself starts is still not covered.
- **What nobody has seen.**
  - These fixes on Windows, in the desktop app, or across a real network.
  - A recycled process number being hit.
  - The code from PAIR-HARDEN together with this lane.

## What was NOT checked
- The app's own session relay.
- Windows.
- The desktop app (never run).
- A relay across a real network: everything here was loopback.
- A pid reuse (it cannot be planted).
- PAIR-HARDEN's code (P was read only, not built).
- Any lane landing on `main` after section 0's read (main = M at 01:32:20).
- Release builds: the differential used debug builds.
- The red script WHOLE: the subset only (RULED 2).
- The lane's :2196-shape harness (14.4/11.5/18.3 s), not re-run.
- The F-F second series and bisect, not called for by my rule.
- Whether a `join` waiting on a SIGSTOPped inviter is the only waiting-join state reachable (probed one way).
- The time used against RULED 1's 5 hours: about 3 h 15 min of work, waits for the slot rule and for heavy runs not counted. Nothing was cut from the cut order.

## The AFTER-BLIND's points, weighed
- **(a) Item 1.**
  - Is the reported relay always stopped? Yes, in every stuck-guard case I built: `end`, `shutdown` and SIGTERM, each with a running relay and with a zombie relay, at H, twice. At D the relay was alive at the reply and 500 ms later in all three running cases.
  - Is anything else signalled? No. The sibling relay was alive in every case, and PL-1 was caught at dl_orphan.rs:132 in all three stop cases (`pgrep` of its pattern empty before and after).
  - The SIGTERM case is RED by hand under `stop_leaves_relay` but has no red row (Note).
  - Mutants: X-1 survives and moves the zombie line (over the N2 cap); X-2 is timing-only (Minor); X-3 is equivalent except for a pid reuse (Minor).
  - Every stop took 5.07-5.16 s, under `stop`'s 8 s and the app's 10 s.
- **(b) Nothing the app reads changed.**
  - FROZEN app reads: `ended == true` and `pairing.state == "waiting"`. They are untouched; the app's tree ids are equal at D and H.
  - `aw_off` key paths: equal in the scripted states, by (S) and by (P)'s live paired-in-this-life check on both sides. Mutant X-6 is killed by `aw_off`.
  - Differential: the pair 11a has 0 failures with class (v) on and 2 with it off. Those 2 are (v) cells that are in my same-tree set. Every (v) cell passed is in that set.
  - The fresh-daemon `end` bytes are identical in every comparison, and PL-2 breaks them.
- **(c) The fields and the word.**
  - `pairing_ended` appears exactly when this call cancelled a waiting invite, invite_code, join or join_code; that covers the BACKLOG's "or a join", which I probed.
  - `already_ended` appears on every already-ended `end`, both roles, including restored ended sessions.
  - `restored` is true only on the side loaded at this start: live or ended, convener or joiner, and kept after `end`.
  - "confirming" shows in both roles, for line and code pairings, until proven; it is latched as `done` through an outage; there is no pairing record after a restart; and it stays "confirming" after an unproven `end`.
  - X-4, X-5 and X-6 are killed. X-10 survives but moves nothing I could build (Minor). The combined state is recorded under RULED 8.
- **(d) The timing items.**
  - (T): H linked 5.1-16.8 s with +10/+11 attempts. D failed on its own assertion twice (+6 attempts, 45.7 and 39.6 s) and on the 60 s wait once (one D run voided by an outside SIGKILL and re-run).
  - Item 7: a 2.5 s hold keeps the port and a 3.5 s hold moves it, at H. D always moves it. SIGTERM inside the window leaves nothing running.
  - X-7 and X-8 are NO GO (N2).
- **(e) Item 9.** Two changes give 2 lines at H, 1 at X-9 and 6 at D (every attempt). X-9 is over the N2 cap.
- **(f) The reds.**
  - (B): all six files fail at D on their own property and pass the cases that state unchanged behaviour.
  - (R1): 16 of 16 rows RED on their own lines, with a green final clean run of 414 passed, 0 failed, 2 ignored.
  - (R2): each variant fails only its own test. Each named opposite is green under its row's variant (dl_saved_port busy, the dl_orphan running guard, dl_end_status fresh/dl4/dl5, 11a and 11b/c). No Minor.
- **(g) The F-F row.** Mine: H 3/20, D 1/20, p = 0.30, so H is not shown higher.
  - The lane's record (head green 5 times, base 0 of 9 plus 23 of 23) shares one fact with mine: the head greens are real. It misses that the base misses too.
  - So the greens are not shown to be this lane's doing; this is a flaky row that predates the lane (Major).
  - No bisect was called for.
- **(h) The words.** Every added sentence is in the (W) table: none is false, none claims more protection than the code gives (no N5). The landing sentences are in finding 8 against the coordinator.
- **(i) The lane's evidence.** In the run-by-run table (section 2 below), my fresh figures confirm:
  - row 15 (409/0/2) by (S);
  - row 6 (DL-6 +11, 8.4 s) by (T);
  - the DL-1 stop times by (P);
  - row 22 (395/0/2) by D's `--list` count, 397 = 395 + 2.

  Lane figures I mark UNSHOWN or LOOSE that my run confirms are Notes against the lane's STATUS (RULED 7):
  - rows 3, 4 and 7: the orphan at base and head, and the zombie's `kill -0`;
  - row 9: the new tests at base (my (B)).
- **(j) Merge:** see Merge readiness.


## What Q holds
`du -sh /private/tmp/qdl-cf0e2be`: 10G	/private/tmp/qdl-cf0e2be (06:54). It holds the trees and the targets of every run: th, td, tdb, thr, tc, tffh, tffd, tffh2, tx1-tx10, tpl1-tpl3, tmg; the probe and harness outputs; and the scratch merge repo `mg`.

**Re-runs after a restart empties `/private/tmp`.** The figures are in this file and the evidence folder; the binaries and targets are not. Everything would need a rebuild from empty: (S), (F), (B), (R1), (R2), (M), (PL), (T) and (G), plus (P) and (I), which drive the debug bins in Q/th, Q/td and Q/t<x>. (D), (N) and (W) need only the archives of D and H.

## The cells, from STATUS by program
This is the STATUS text from section 0 to the end, with its IN PROGRESS heartbeat lines left out. It holds section 0's facts and the sleep line, the BLIND LIST and both its times, the two comparison lists and the run-by-run table of section 2, and every cell with its table and times.

## 0. Facts (my own read verbs, 01:32 AEDT)
- ls-remote (my one network command, 01:32:20): daemon-leftovers = cf0e2bea9e9359dad177ee15093d2430eed1ba01 (= H); main = 82617aeec08413eade5180d3596ca2eebd44e22b (= M, no M2); pair-harden = fc59c31c648cbfaf0d3c1846ca25af8904edc860 (= P, no P2). main does not move, so "main contains P" is moot: main = M, and P contains M (merge-base --is-ancestor M P true); main does NOT contain P.
- cat-file -t: H, D, M, P each `commit`.
- merge-base D H = D; merge-base M H = D; rev-list --count D..H = 6; D..M = 5. All match the brief.
- D..H commits (all single-parent; no merge commit), dates (author = commit) against the sleep 18:27:18–19:14:31 AEDT 2026-12-11:
  - 5f1b8811 2026-12-11 17:58:16 +1100 — BEFORE the sleep
  - 06cef215 2026-12-11 18:05:31 +1100 — BEFORE the sleep
  - e0097527 2026-12-11 19:20:14 +1100 — AFTER the sleep (6 min after wake)
  - d874c4af 2026-12-11 21:08:55 +1100 — after
  - 7aacc096 2026-12-11 21:08:55 +1100 — after (same second as d874c4af)
  - cf0e2bea 2026-12-12 00:14:18 +1100 — after (= H)
  So the lane's commits straddle the sleep: two before, four after; no commit falls inside it.
- <ls> last two non-empty lines: `cf0e2bea9e9359dad177ee15093d2430eed1ba01` then `READY FOR QA DAEMON-LEFTOVERS` (od -c checked: SHA alone on its line). Match.
- Q=/private/tmp/qdl-cf0e2be absent before mkdir (ls: No such file) → made, with Q/home, Q/tmpd, Q/tools; Q/tools/cargo -> <tools>/cargo, Q/tools/rustup -> <tools>/rustup (ln -s; ls -la shown).
- df -g: /private/tmp (Data) 212 GiB free (floor 8); /Volumes/Laptop-DEV 17 GiB free (floor 2). hw.ncpu 12; vm.loadavg { 7.47 7.94 7.96 }.
- <tools>/rustup/toolchains: 1.100.0-aarch64-apple-darwin, stable-aarch64-apple-darwin.

## BLIND LIST (written before any lane answer; commit messages, <ls> beyond 0.3, <lsw>, <lt>, <red>, <a3>-<a5> NOT read)
Read for it: the brief whole; <lb> whole; <a1>, <a2> whole; `git diff D H` whole (1418 lines, saved Q/diff_DH.patch) with --name-only/--numstat/--stat; files at H by `git show`/archive (relay_child.rs stop/guard/kill_pid/pid_alive/wait_pid_gone; engine.rs Down arm; recovery.rs connected/channel_proven; tests/common/mod.rs; red script loop); <proj>/CLAUDE.md.
Socket path (computed before any daemon run): harness = Q(24)+"/tools/tmp/m1-daemon/"(21)+8 hex+"/"+name+"/ipc/daemon.sock"(16); the longest `.daemon("…")` name at H is 1 char → 71 bytes; the longest literal path part a test joins under a run root is 23 chars ("moved-away-audit-folder") → at most 93 bytes even if a socket sat under it. My probes: Q/v/<≤4>/<name≤2>/ipc/daemon.sock ≤ 52 bytes. All < 104 → no STOP.

### Files of `git diff D H --name-only` (14, `wc -l`), with --numstat
| + | - | path | mark |
|---|---|---|---|
| 84 | 0 | BACKLOG.md | OWNED (§4 "BACKLOG.md … (append only)"; Item 10) |
| 11 | 0 | crates/coagent-daemon/build.rs | OWNED (§4 "red names APPENDED per R12") |
| 131 | 19 | crates/coagent-daemon/src/engine.rs | OWNED (§4 Items 3-7, 9, 11, W-10 functions only) |
| 28 | 4 | crates/coagent-daemon/src/relay_child.rs | OWNED (§4 Items 1, 2) |
| 58 | 0 | crates/coagent-daemon/tests/dl_cert_line.rs | OWNED (§4 new dl_*.rs) |
| 179 | 0 | crates/coagent-daemon/tests/dl_confirming.rs | OWNED (new dl_) |
| 157 | 0 | crates/coagent-daemon/tests/dl_end_status.rs | OWNED (new dl_) |
| 180 | 0 | crates/coagent-daemon/tests/dl_orphan.rs | OWNED (new dl_) |
| 134 | 0 | crates/coagent-daemon/tests/dl_reconnect.rs | OWNED (new dl_) |
| 72 | 0 | crates/coagent-daemon/tests/dl_saved_port.rs | OWNED (new dl_) |
| 8 | 1 | crates/coagent-daemon/tests/dn_cert.rs | OWNED + GRANTED (§4 "ONLY the named edit of Item 9"; ruling after the second read :354) |
| 47 | 4 | docs/DAEMON.md | OWNED (§4 "Item 10 and R13 only") |
| 2 | 0 | docs/M0-OUTCOMES.md | OWNED (append only) |
| 17 | 0 | scripts/red-controls-daemon.sh | OWNED (rows APPENDED under a DAEMON-LEFTOVERS comment) |
No OUTSIDE path. No link.rs, no dn_g28.rs, no dl_join_open.rs in the list (Item 8 withdrawn: consistent with <a2>; blob-equality checked in (D)).

### BL items
- **BL-1 (item 1: the stop path).** relay_child.rs stop arm at H: `relay_stopped = killed && relay_pid>1 && !red && pid_alive(relay_pid)`; `kill_pid` = `/bin/kill -KILL <pid>` (by pid only; no name/port anywhere in src added lines); order kill relay → start_kill+wait guard → wait_pid_gone(2 s). Ways it could be wrong or pass while wrong: (a) X-1 (signal after the guard is reaped) gives the SAME outcome for a running relay (orphan reparented, still alive, still killed) — the lane tests cannot tell the order; only the zombie input differs (at H the zombie is "alive" to `kill -0` IF macOS answers 0 for a zombie → suffix "; its relay was stopped by pid"; under X-1 the zombie is reaped before the ask → no suffix, or a reused pid signalled). So the order is guarded by NO lane test: (P) zombie probe + reading; pid reuse = timing-only, judged by reading. (b) X-2 (no wait) — the lane test grants 500 ms grace after the stop; a SIGKILLed relay goes fast, so X-2 likely survives; (P) checks `kill -0` immediately at the `end` reply / daemon exit. (c) time bound: 5 s + 3 process spawns + guard reap + ≤2 s polling (`/bin/kill -0` spawned per 20 ms poll) must stay inside `stop`'s 8 s; on overrun `stop` logs "not confirmed within 8 s" and returns while the task continues (at shutdown the runtime may drop it before wait_pid_gone; the kill was already sent). The `end` case asserts NO time bound in dl_orphan (only Shutdown/Term assert exit ≤10 s); (P) measures each. (d) a guard that never printed its pid line never yields a RelayChild (banner loop needs pid Some; 10 s timeout) → nothing to signal; relay_pid 0/1 guarded by `>1`. (e) a running guard: killed=false → no kill, no suffix, line unchanged (opposite test dl1_opposite). (f) SIGTERM: same stop as shutdown (§1); the red script has rows for End and Shutdown only, NO row for the SIGTERM case → (R2) by hand. Which goes red when the kill is dropped: dl_orphan End/Shutdown/Term ("the relay the guard reported is gone") under `stop_leaves_relay`; neighbours relay_orphan/orphan_on_guard_kill rows. Cells: (R1), (R2), (M) X-1/X-2/X-3, (PL) PL-1, (P) Item 1. X-3 (drop `killed &&`): with a running guard, the guard kills AND reaps its relay before exiting (guard_main EOF arm: start_kill + wait), so pid_alive is false at H's ask → EQUIVALENT except a pid reuse window (by reading; a probe of the opposite shows the line unchanged).
- **BL-2 (item 2: `end` states).** cmd_end: pairing_ended iff THIS call aborted a `PendState::Waiting` pend; already_ended iff `s.m.d.ended` before the call; no session + no abort → `{"ended":false}`. States the lane tests visit: fresh; waiting invite_code (convener, no session); waiting invite (after a failed code pend); live convener; already ended convener; joiner ended by the peer. NOT visited: joiner with a waiting `join` (the BACKLOG append claims "an invitation, a code invitation or a join" — join blocks the client; whether a second client's `end` can reach a waiting join pend is to be probed, else the claim is unbacked), waiting join_code, a live session WITH a waiting pairing (refused by session_active? — the combined state of RULED 8 after an ended session), a restored live session, a restored ended session, each `end` twice on restored. X-4 (field whenever a pend exists) should die on dl3's second `end` (pend Failed → NO_SESSION_RESULT) and dl4's first `end` (pend Done); X-5 dies on dl4's first end. `status.session.restored`: present (true) for ANY session loaded by `restore` — live or ended, convener or joiner; absent for new_sess; kept after `end` (dl5 checks convener only). Fresh-daemon bytes: dl3 uses `line.contains("\"result\":{\"ended\":false}")` — a substring, so a reordered or extra top-level key would not be seen; my (I) and (P) compare the whole raw line minus `id`. Cells (P) `end` probes, (I), (M) X-4/X-5/X-6, (PL) PL-2/PL-3.
- **BL-3 (item 3: FROZEN 4/7 key paths).** `restored` is added only when `s.restored`; a state aw_off scripts with a RESTARTED daemon would gain a key — check whether aw_off.rs restarts (read) and run it in (S)/(M X-6). `pairing.state` value "confirming" is a value, not a key; the app reads only `== "waiting"` (views.rs:58 at H, read-check in (W)/(D) that apps/ is blob-equal). New `end` keys only in the two ruled states. Every other reply byte must be equal: (I) differential, allowed classes only. Cells (S) aw_off, (I), (P).
- **BL-4 (item 4: cap and saved port).** Cap: `backoff_max` 10 s in DaemonConfig::new (variant 60 s); `RecoveryConfig` untouched. dl_reconnect: port from bind(0)+drop, re-bound by the relay 90 s later → another process (other seats' tests) can take it in between (fixed-port reuse race: relay_up would then fail "relay exited"/banner); (i) `r1-r0 >= 8`: 10 s cap worst jitter ≈ 9 attempts in 90 s, 60 s cap best jitter ≈ 6-7 — margin 1-2 attempts, and a loaded machine stretches each attempt (fewer attempts at H: a red at H under load is a timing suspect, re-run alone); attachment bucket 5 + 1/12 s also bounds it (≈12 in 90 s). (ii) linked ≤30 s. Saved port: only `ensure_own_relay(true)` from `restore` (`!ended`), tick and relay-exited pass false; retry every 250 ms, last try ≤3 s after the first failure, then port 0. It runs inside `restore`, before IPC and before the stop signals are installed: IPC unanswered meanwhile; SIGTERM → default action (process dies; each try's guard sees EOF and kills its relay — probe for leftovers). dl_saved_port times the listener drop from BEFORE `run.start` (thread starts sleeping first), so the window is measured from spawn, not from the daemon's first failure: on a loaded machine (a) 1 s may already be free at the daemon's first try → (a) passes at D (B expectation weak), and (b) 5 s may fall inside a late daemon's 3 s window → (b) fails at H. X-7 (4.5 s) likely survives (b) when the first failure comes < 0.5 s after spawn → (P) hold 3.5 s (expected: H new port + line; X-7 saved port). X-8 (retry on every call) survives every lane test unless a pre-existing test restarts a relay child onto a busy port → (P) relay killed by pid while my listener takes its port: H answers status at once (single try, new port), X-8 holds IPC ~3 s (RULED 3: an outcome). Cells (T), (B), (M) X-7/X-8, (P) Item 7.
- **BL-5 (item 5: once per change).** Down arm: `changed = why == DOWN_IDENTITY_CHANGED`; `newly_changed = changed && !s.relay_identity_changed`; `s.relay_identity_changed = changed` — so ANY other-cause Down (e.g. connection refused while the host is down) clears the flag, and the next changed Down logs both design-06's text and the per-attempt line again: "once per change" really means "once per run of consecutive identity failures". A second change with the host down in between logs again at H; X-9 (static once per process) would log only once → (P) Item 9: host restarted twice without a saved identity with the host down between (guest cannot link in between: its pin stays the original). X-9 survives dl_cert_line and dn_cert (one change each). dn_cert's named edit: the wait now counts `reconnects >= r0+2 && log contains DOWN_CHANGED`; the test still proves design-06's text once over ≥2 more attempts; it no longer proves the per-attempt line repeats (intended). Its two rows (pin_mismatch_dropped, identity_field_never_set) must still be red at the earlier field wait. Cells (R2) dn_cert under the three variants, (M) X-9, (P) Item 9.
- **BL-6 (item 6: "confirming").** Latch `proven_once` set at the end of `drive` when `s.m.channel_proven()` (live && live_since, i.e. a key exchange INSTALLED a channel); map: Done → "confirming" iff a session exists and !proven_once. Both roles share the map. Gaps: (a) `connected()` = live && pos && peer_present && !hard_stop && !ended; X-10 latches on connected instead — for an honest link both become true close together, and dl11a's convener never reaches connected (asserted), so X-10 may survive every lane test; an input with connected true before install (pairing channel as `live`, label 0, with the peer's position) would move it → (P) Item 11 fast reads right after pairing. (b) A status read between pairing completion and the first install reads "confirming" — dl11b reads after `run.pair` (which waits for connected?) so it could read before the latch only if connected precedes install. (c) After `end` unproven: stays "confirming" (ruled). (d) After a restart: pend is not restored (to confirm: pairing absent/None after restart) and the restored Sess has proven_once=false → no pairing map at all, or "confirming" if a pend exists. (e) Code pairing (invite_code/join_code) both roles: same map → (P). (f) A session ended with pend Done and proven: "done". Cells (R2) dl_confirming under both variants, (M) X-10, (P) Item 11.
- **BL-7 (item 7: each new test's red).** Rows (red script at H): DL-1 ×2 (End, Shutdown; SIGTERM case has NO row), DL-3 (cancel test; the fresh-daemon byte test is its opposite and has no variant of its own: PL-2 is its only plant), DL-4, DL-5, DL-6, DL-7 (only the 1 s case; the 5 s case is its opposite), DL-9, DL-11a, DL-11c. Row comments name opposites; each must be green under its row's variant when the WHOLE file runs ((R2)). Ways to pass at H for another reason: DL-6 by luck of jitter/load; DL-7(a) by a slow daemon start (the port already free at the first try); DL-11a: under `pairing_done_unproven` the FIRST read fails ("done") — its own line; dl11a also asserts `connected != true`, a timing/assertion that could fail for another reason; DL-1 red could come from the "exits within 10 s" assertion rather than "gone" (wrong line). Red script RED = "test result: FAILED" + "test <name> ... FAILED" — any failing line counts; I judge the line myself. Cells (R1), (R2), (B).
- **BL-8 (item 8: red machinery, the F-F rule).** The script `cd`s to its tree root, sources env.sh, runs each row as `env VAR=name cargo build --workspace --bins --locked` + `cargo test --locked -p pkg --test T -- --exact name`, RED iff "test result: FAILED" AND "test name ... FAILED"; logs to `$COAGENT_TOOLS/tmp/m1-daemon-red/<name>__<target>__<item>__<test>.log` and final_green.log — shared by every seat whose COAGENT_TOOLS is <tools> (mine: Q/tools/tmp/m1-daemon-red). A row existing at D changed by the lane: compare its result at H vs D with my own counts. **F-F RULE (fixed now, not changed later):** runs: 20 at H in Q/tffh and 20 at D in Q/tffd, in this order of 40, written now: blocks B1=[H D D H], B2=[D H H D], sequence B1 B2 B1 B2 B1 B2 B1 B2 B1 B2 (positions 1-40). The 5 Q/tffh2 runs (H, second empty target) are inserted after positions 8, 16, 24, 32, 40. **They do NOT count in H's rate** (reported apart). Each run = the row's two commands (build then the --exact test) with COAGENT_RED_DAEMON=seal_without_place; RED iff that test FAILED with "test result: FAILED"; green iff "test result: ok" with the test passed; void (replaced in place) if the variant build cannot be shown or `not built`. **Test:** one-sided Fisher exact test on the 2×2 table (green/RED × H/D, Q/tffh vs Q/tffd only), alternative "green rate at H > green rate at D", by my own Python (hypergeometric sum); "higher at H" iff p <= 0.05 (equality counts as higher), and only if H's green rate is strictly greater than D's; a higher rate at D is never "different". Applied only if H shows ≥1 green (RULED 4 row 1). **Second series (RULED 4):** 10 at H (Q/tffh) and 10 at D (Q/tffd), order H D D H, D H H D, H D D H, D H H D, H D, D H (10/10); "repeats" iff the same one-sided Fisher test on the SECOND SERIES ALONE (not pooled) gives p <= 0.05 with H's green rate strictly higher. (Note: with 10 a side p<=0.05 one-sided needs e.g. ≥4 greens at H against 0 at D.)
- **BL-9 (item 9: words).** Sentences that could be false: (a) BACKLOG :1614 append "Remaining gap: … leaves a free pid that is signalled" — at H a FREE pid fails `pid_alive` and is NOT signalled; only a REUSED pid is; (b) docs "end answered 5.25 s after the request, the daemon exited 5.14 s after shutdown and 5.12 s after SIGTERM" — measured; my (P)/(S) dl_orphan DL-1 lines confirm in kind or not; (c) docs/BACKLOG/M0 "8.2, 12.5, 48.9 s before; 14.4, 11.5, 18.3 s after", "dl6: reconnects grew by 11, linked 8.4 s" — measured on a harness I do not re-run except dl6 ((T)); note the "before" figures overlap the "after" ones (8.2 and 12.5 before vs 14.4 after), so "instead of up to a minute and a half" rests on one 48.9 s run plus the SERVICES record; (d) "72 reads over 20 s" — my dl11a count; (e) BACKLOG :2105 "(an invitation, a code invitation or a join)" — join untested; (f) "once per change" (BL-5: per run of consecutive failures); (g) "No other process is signalled: not one found by name or port" — true by code (kill_pid only on relay_pid); (h) F-F entry figures ("19 of 20 failed", "23 of 23 at the base", "green 5 times on record") — measured claims about a red row: my (F); (i) kill_pid's PRE-EXISTING doc comment "Used only for the relay pid … when that guard has died" is now wider than the code (used while the guard is alive and stuck) — not edited by the lane; (j) engine doc comment "DAEMON-LEFTOVERS Item 6" etc.: lane names, no seat names — words rule check; (k) "never", "every", "only", "always", "nothing", "no other" in added lines by program ((W)).
- **BL-10 (scope/sha).** (D): owned files only; engine hunks only in the W-10 functions; relay_child hunks only in the spawned task; build.rs one block at the END of DN_RED; red rows one block inside ROWS under the comment; BACKLOG/M0 byte-prefix; DAEMON.md hunks only §3 end/status rows, §4 two sentences (:405 Budgets and :510 Reconnect), new section after §4's last subsection; protected sha256 ×25; apps/ and other crates' tree ids equal.
- **BL-11 (merge with M).** D..M (5 commits, WIZARD app files per the brief) may touch BACKLOG.md / M0-OUTCOMES.md (append conflicts expected, resolvable M first) and maybe build.rs/red script; the merged suite must stay green (G).
- **BL-12 (leftovers and harness hygiene).** Each SIGSTOPped guard and each relay the stop kills; the saved-port retries spawn one guard+relay per try (up to ~12) — each must exit; a SIGTERM inside the restore window kills the daemon by default action (no stop path): its in-flight try's guard must see EOF and kill its relay. `pgrep -fl '/private/tmp/qdl-cf0e2b[e]'` after every run.

Blind list written: `date` = 2026-12-12 01:38:16 AEDT.
AFTER-BLIND opened at: 2026-12-12 01:38:21 AEDT

## 2. After the blind list (read 01:38-01:40 by file stamps: AFTER-BLIND whole, <a3>, <a4>, <a5> whole, <ls> whole (383 lines), `git log --format='%H%n%B' D..H`; then `ls`/`stat` of <lsw>, `ls -la` <lt>, <red> listing and the F-F row log, `stat` <a1>-<a5>)
Process note (against me, harmless): one compound read command of mine began `cd /tmp` (no program run there; the harness reset the shell). Breach of "never cd" recorded; not repeated.
Other STATUS naming `tools/tmp/dl` (`/usr/bin/grep -l -i`): `STATUS_DAEMON_LEFTOVERS.md` (control: <ls> listed) and `STATUS_QA_WIZARD_2.md` (its hit is not `c11410`; another lane's check; nothing of this lane).
Commit messages: `5f1b881`'s message still names Item 8 ("the joiner's re-sent open", "Item 8: a joiner re-sends `chan.open` …") — history, not a byte of H's tree (new commits only were ordered); recorded as a Note, not N1. `cf0e2be`'s message repeats the lane's F-F counts ("19 of 20 … 23 of 23"): lane figures (judged in (F)).

### Items the lane's tests hold that my blind list did not
- dl5 checks `restored` kept after `end` on the restored side, and absent on the side that did not restart (I had them as probes only).
- dl11a also asserts the convener's `session.connected != true` for 20 s (I noted it; it is an extra assertion that could fail for another reason).
- dl_orphan's Sibling drop guard (e009752) — hygiene.
- (Nothing else: every lane test case is in my BL-1…BL-7.)
### Items of mine the lane did not test
1. Item 1 with the relay ALREADY dead (zombie of the stopped guard): suffix and order (BL-1a); X-1's order effect — no test.
2. Item 1 timing at `end` (no time assertion for End); immediate `kill -0` at the reply (X-2) — no test.
3. SIGTERM case has no red row (test exists, row does not).
4. `end` in: a waiting `join`/`join_code` (claimed in BACKLOG "or a join"), a restored live/ended session, the combined state (RULED 8) — no test.
5. `restored` on a restored JOINER; restored ENDED session at start (restart after end) — no test (the lane's differential covered U/after_restart_ended_a).
6. Saved-port window edge (3.5 s hold: X-7), scope (X-8 on the relay-exited/tick path), SIGTERM inside the restore window, leftover guards from the tries — no test.
7. Item 9 with two changes / a flag cleared by another cause in between (X-9) — no test (dl9 and dn_cert hold one change).
8. "confirming" on the JOINER's own side, code pairing on both roles, after a restart — no test; X-10 (`connected` vs `channel_proven`) — no test can tell them unless connected precedes install.
9. dl_saved_port's hold timed from before `run.start` (not from the first failure) — load-sensitive at both ends.

### Run-by-run table (the lane's runs, from <ls> claims and <lsw> file times; sleep window 18:27:18-19:14:31)
| # | lane run (claim, <ls> line) | commit / tree / target | file [birth – change] | spans sleep? | what the file shows | mark |
|---|---|---|---|---|---|---|
| 1 | 0.4 `--list` base 397 (:40-41) | d3f9f3f worktree, <lt> | base_list.log 17:08:21–17:08:58 | no | (not re-read) | LOOSE (file exists, count not re-read; my (S) re-makes it) |
| 2 | 0.5 red subset at base, 11 RED (:43-59) | d3f9f3f, <lt> | base_red_subset.out 17:09:32–17:45:36 | no | the rows; final verdict in a shared <red> written by two seats | LOOSE (row lines in own stdout; final run UNSHOWN) |
| 3 | 0.6 orphan at base: ALIVE ×3, 5187/5123/5126 ms (:61-69) | bin-base, w6b/ | w6b/{e,s,t} 17:22 | no | three stop lines "(killed after the 5 s wait)" 5001-5004 ms; no single log of the ALIVE checks found | LOOSE (lines shown; ALIVE and the ms figures UNSHOWN) |
| 4 | 0.6 zombie answers `kill -0` exit 0 (:69) | python fork | no log | no | — | UNSHOWN (my (P) re-makes it) |
| 5 | 0.7 reconnect at base 8.2/12.5/48.9 s (:73-80) | bin-base | m7-base.out 17:46:58–17:51:13 | no | exactly those three | SHOWN |
| 6 | first head dl_ runs; DL lines (:86-88) | 5f1b881 (with Item 8, before drop guard) | head_dl1.log 17:52:27–17:53:41; head_dl2.log 17:54:02–17:57:03 | no | DL-1 5.07/5.15/5.08 s alive false; DL-6 +11, 8.4 s; DL-7 52012=52012 / 52014→52026; DL-3/4/5 lines | SHOWN for 5f1b881 only (engine/relay_child unchanged since; H's tests differ by the drop guard) |
| 7 | 0.6 at head 5248/5143/5117 ms, gone (:91) | bin-head, w6h/ | w6h/ 17:57 | no | three stop lines with the suffix (5006/5007/5054 ms); the ms of end/exit and "gone" not in a log | LOOSE |
| 8 | 0.7 at head 14.4/11.5/18.3 s (:92) | bin-head (5f1b881) | m7-head.out 17:57:50–18:01:41 | no | exactly those three | SHOWN (for 5f1b881's engine = H's) |
| 9 | (e) new tests at base: FAIL (1)×3,(3),(4),(5),(6)(i) 6,(7),(9) 3,(11a) (:94) | e-base (D + 7 dl files), target-ebase | e_base.log 18:01:53–18:05:06 | no | failing lines as AFTER-BLIND §7 row 7 (not re-read by me line by line) | LOOSE (my (B) re-makes it) |
| 10 | full workspace test from 18:05:58 (:115) | e009752? (5f1b881+) | quarantined head_full_spanned_sleep.log | YES | VOID by <a1> | UNSHOWN (void) |
| 11 | dl_orphan re-run 19:18 after drop guard (:117) | e009752 | no separate log | no (after wake) | — | UNSHOWN |
| 12 | full workspace test 1739/1/25 (:121-128) | e009752 | head_full2.log 19:21:39–21:02:11 | no | (V11 fail; withdrawn code) | not evidence for H |
| 13 | V11 table (:129-136) | e009752 / e-base / target-red8 | g4_2_red8.log 21:05:27–21:06:24 | no | ends after the lane says it read <a2> (21:05) and <a2> born 21:42:18 | LOOSE (order of events does not fit; coordinator's record) |
| 14 | gate test ×3 green (:151-156) | 7aacc09 | g4_2_head3.log 21:09:07–21:09:53 | no | — | LOOSE (not re-read) |
| 15 | daemon suite 409/0/2, 92 lines (:160-161) | 7aacc09, <lt> | head_full3.log 21:10:17–21:43:25 | no | my awk: 92 lines, 409 passed, 0 failed, 2 ignored | SHOWN |
| 16 | differential (:165-216) | release dtgt-base/head | diff/ 21:44-22:09 | no | not re-read (my (I) replaces it) | LOOSE |
| 17 | red WHOLE 226/1 (:219-237) | 7aacc09, <lt> | red_whole.out 22:01:40–23:43:26; F-F row log in <red> 22:43 (Compiling … worktrees/daemon-leftovers …; RED CONTROL BUILD seal_without_place; `ok` 25.85 s) | no | the F-F row log is the lane's (its tree path, its time inside the run) | SHOWN (F-F green 25.85 s); start overlaps the differential's claimed 21:56-22:04 noise runs (file times end 21:59): LOOSE overlap |
| 18 | F-F alone head 3/3 green (:240-242) | 7aacc09, <lt> | ff_alone.out 23:44:29–23:46:39 | no | three `ok` (AFTER-BLIND [READ]) | LOOSE (not re-read) |
| 19 | F-F base 3/3 RED; bisect; 6+6 (:243-247) | e-base, bx1/bx2, <lt> | ff_alone_base.out, ff_bisect.out, ff_rates.out 23:46-23:54 | no | — | LOOSE |
| 20 | plants PL-1/2/3 fail (:264-268) | pl1-3 own targets | pl_run.out 23:56:52–23:59:30 | no | — | LOOSE (my (PL) replaces) |
| 21 | ADDENDUM-4 comparison 13/14 vs 14/14 (:271-303) | <lt>, ffcmp-head-target, target-ebase | ff_cmp.out 23:59:58–00:12:35 | no | <a4> born 00:15:16 — AFTER this run ended (lane says read ≈23:58) | LOOSE (counts in file per AFTER-BLIND; addendum timing does not fit) |
| 22 | base suite 395/0/2, 86 lines (:332) | btree (D), btree-target | base_full.log 00:15:27–00:46:23 | no | my awk: 86 lines, 395/0/2 | SHOWN (ran after the push 00:14:56) |
Overlaps: rows 16 and 17 by the lane's words only; every target served one tree except <lt>, which served the lane's worktree throughout (5f1b881 → 7aacc09) — one tree at successive commits. Addendum file times: <a1> born 19:18:29 (lane "read whole at 19:17"); <a2> 21:42:18 (lane 21:05); <a3> 22:07:54 (lane 22:10: fits); <a4>, <a5> 00:15:16 (lane ≈23:58, ≈00:13). On-disk birth times do not bear out the lane's read times for <a1>, <a2>, <a4>, <a5> (a coordinator-record Note, as AFTER-BLIND §6.11).

## (D) Scope — TESTED 01:40:36-01:41:18 (output file stamps) (programs Q/dcell/d.py, d2.py, d3.py; outputs copied to evidence D/)
- name-only D..H: 14 paths; OWNED-pattern filter prints **nothing** (`outside OWNED: []`). Control D..M: 26 outside (apps/desktop/Cargo.lock, Cargo.toml, README.md, …) — fires.
- Forbidden set by program: no hit (no Cargo.toml/lock, nothing under apps/preview/spikes/other crates, no forbidden src, nothing under tests/gate or tests/common, no pre-existing test file but dn_cert.rs). `link.rs` and `tests/dn_g28.rs` blob-equal D/H; no `dl_join_open.rs` at H; `git grep -E 'joiner_open_not_retried|dl_join_open|DL-8' H`: none. (Item 8 absent; the :1215 BACKLOG paragraph is <a2>-ordered.)
- Protected sha256: 25 lines extracted from <lb> :205-229 by program; recomputed at H: **0 mismatches**; control (one hash zeroed) → reports `crates/coagent-daemon/src/main.rs`.
- Tree ids D=H for 16 trees (apps, 12 other crates, tests/common, tests/gate, tests/rr_support): **0 differ**. Control: src differs, scripts differs.
- build.rs: base lines kept in order (457 by splitlines); 11 added lines, ONE block, head :212-222, the line after it `];` = the end of DN_RED (:194-223); nine names exactly as <lb> §5 minus joiner_open_not_retried. Red script: base 358 lines in order; 17 added lines one block :318-334, the line after it `)` (the end of ROWS); comment `# DAEMON-LEFTOVERS …`; 10 rows, each COAGENT_RED_DN, each name in the build.rs block, each test file new at H. Controls (one base line moved): kept-in-order False — fires. Rows by program D 217, H 227.
- Hunks: engine.rs 23 hunks, each in DaemonConfig doc / DaemonConfig::new / Sess / restore's literal and its ensure_own_relay(true) call / ensure_own_relay (doc+signature+body) / new_sess literal / status (pairing map, session object) / cmd_end / on_link Down arm / end of drive / on_tick and on_relay_exited calls (false). No hunk in cmd_invite, cmd_join, cmd_invite_code, cmd_join_code, on_mb, on_mb_data, fail_pairing_with or a mailbox call. Every `-` line (quoted in d3.out) is a replaced line of those functions; cmd_end's abort branch statements unchanged (only `pairing_ended = true;` added inside it — an addition, not a change of the abort). relay_child.rs: 8 hunks, all inside the task spawned at :402 (exit arm :408, stop arm :418); guard_main, kill_pid, pid_alive, wait_pid_gone bodies unchanged (program compare).
- dn_cert.rs: 2 hunks (+1 line `let r0 = …` after :83; the wait closure replaced); 12 assertion lines at D and H identical and in order.
- docs/DAEMON.md: hunks at :185 (§3 status row), :194 (§3 end row), :405 (§4 "Recovery: the rules" Budgets), :510 (§4 Reconnect), :571-613 new section (last subsection of §4; §5 at :614). `:518` relay-child clock untouched.
- BACKLOG.md (426922 → 440760) and docs/M0-OUTCOMES.md (51760 → 53210): base is a byte prefix; control flipped byte → not a prefix.
- Added src lines (159): no `unsafe`, no `pub` item, no pkill/killall/pgrep. Controls: 19 `pub fn` lines in relay_child at H; `fn kill_pid` found. Added test lines (788): no `unsafe`. No dependency change (no Cargo file in the diff).
**(D) verdict: no N1.**

## Program search (section 3) — ≈01:43
`git grep -n -i -E 'CARGO_BIN_EXE|not built|Command::new|TcpListener|UnixListener|bind\('` at H over tests/dl_*.rs + tests/common/mod.rs: common/mod.rs:40 CARGO_BIN_EXE_coagentd, :50 "not built", :68/:77 /bin/kill, :201 coagentd, :307 coagent-mcp, :580 coagentd; dl_confirming.rs:102 coagent relay (outside relay, port 0); dl_end_status.rs:24 coagentd ctl; dl_orphan.rs:41 coagent relay (sibling, port 0); dl_reconnect.rs:33 coagent relay, :97 TcpListener::bind(127.0.0.1:0) then dropped → that port FIXED and re-bound by the relay twice, 90 s apart (reuse-race timing suspect); dl_saved_port.rs:40 TcpListener::bind on the daemon's saved port (fixed after a bind to 0 by the daemon's own relay; race with other processes between `wait_gone` and the bind: timing suspect). Control: tests/common/mod.rs alone → 7 (non-zero). Names passed to `bin(` over all daemon tests at H: coagentd 30, coagent 28, coagent-mcp 5, coagent-hook 1 — confirms the brief's four.

## (N) Names — TESTED 01:44:43 (output stamp) (Q/ncell/scan.py; needles on the command line + the folder names under !CODING read at run time by `os.listdir`, never written; evidence N/)
- Scanned: 1108 added lines (`git diff D H` lines starting "+" not "+++") and 58 commit-message lines of D..H; 37 needles × variants (plain, backslash-escaped, URL-encoded ×2, slug, `!`-escaped; case-insensitive).
- Hits: ONE needle (hash 0615570f9ea1), 6 hits, all in commit messages: it is a folder name under !CODING that equals the word `Claude`, and the hits are the six `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` trailers (identified by hash comparison in a separate one-line program; needle not printed). That trailer is the tool's attribution, not a client/project/person name: **listed, not graded** (Note: a folder-name needle that is also the tool's name). 0 hits in added lines.
- Id shapes over added lines and messages: toolu_ 0, UUID 0, 64-hex 0, 32-hex 0.
- Planted controls: a scratch copy of dl_saved_port.rs with one planted line → fired; a planted binary → fired.
**(N) verdict: no N7.**
Correction (01:45): the clock times first written in the headings of section 2, (D), the program search and (N) were my estimates, not `date`; replaced above by file stamps. Every later time is read by `date` or stat.

## (P) Expected answers — written 01:50, BEFORE any probe run (from <lb> items, docs/DAEMON.md §3 at H, and the code at H)
Probe program: Q/probe/p.py + lib.py (my own; drives `coagentd`/`coagent` binaries under Q/v/<tag>/, HOME/TMPDIR in Q, env otherwise only PATH=/usr/bin:/bin; `ctl` with an empty environment like the harness).
- **end, every state, both roles.** H: fresh → `{"ended":false}` bytes identical to D, twice. Waiting invite / invite_code (convener) → `{"ended":false,"pairing_ended":true}`, pairing then `failed`. Joiner waiting on join / join_code (inviter's engine SIGSTOPped) → the same `pairing_ended:true` answer, the join returns refused/cancelled. Live → `{"ended":true}` first, then `{"ended":true,"already_ended":true}`. Peer-ended side → first `end` answers `already_ended:true` (its session is ended before the call). Restored ended → `already_ended:true`. D: no `pairing_ended` / `already_ended` key anywhere.
- **restored.** Present `true` only on the side whose session was loaded at this start; absent otherwise; never `false`. Restored ENDED session: H shows `restored:true` (RULED/§8 says "a session loaded from disk at this start"); flagged as a question for RULED 8, not a defect, unless docs say otherwise.
- **Combined state (RULED 8).** An ended session then `invite`: expected to be accepted (a new pairing replaces it) or refused with a code; whichever, the `end` that follows answers ONE of `pairing_ended` / `already_ended`, not both. I record what H gives.
- **Item 1, guard SIGSTOPped, sibling relay present.** `end`/`shutdown`/SIGTERM: daemon replies or exits within 10 s; stop line contains "its relay was stopped by pid"; the relay that guard reported is gone; sibling `coagent relay` still alive; guard gone (child killed). D: relay left running.
  - Zombie case: the relay is SIGKILLed while the guard is SIGSTOPped, so it is a zombie child of the stopped guard; `/bin/kill -0` on a zombie exits 0 on macOS (expected: TRUE, matching the lane's claim). Then H sends `kill -KILL` to a zombie (harmless), kills the guard; the zombie is reaped by launchd once the guard dies; `wait_pid_gone` 2 s: the relay pid should vanish once the guard is killed — expected gone by 500 ms after the reply/exit.
  - Guard NOT stopped, `end`: no "stopped by pid" text (normal path), relay gone via the guard.
- **Item 7.** Saved port held 2.5 s from spawn → the SAME saved port, no `relay_moved_line`. Held 3.5 s → a NEW port and `relay_moved_line` present (retry window 3 s from the FIRST failure, so a hold of 3.5 s from spawn could still land inside the window if the first try starts late: I record the measured result; the boundary claim is "no new try later than 3 s after the first failure"). SIGTERM 1 s into a 5 s hold → daemon exits within 10 s, no relay/guard of that daemon left.
- **X-8 scope.** Own relay killed with the port grabbed by another socket: on_relay_exited passes at_restore=false, so H takes a new port at once: no `status` call stalls ≥ 1 s (max status ≈ < 0.5 s); `relay_moved_line` set.
- **Item 9.** After change 1: `relay_identity_changed` true, design 06's text once, the per-attempt pin-mismatch line once. Host down between change 1 and change 2 (refused attempts = another cause): those clear the flag (any other-cause Down clears it), so change 2 logs the line ONCE more and the text once more: totals 2 and 2. If the flag were not cleared by refused attempts, change 2 would log nothing (finding).
- **Item 11.** Honest pairing, both line and code: a read after the pairing step may show `confirming` with connected=false; NO read shows `confirming` with connected=true after the latch; then `done`, kept through the joiner's down period (convener reads `done`). Joiner restart: `done` (or absent pairing: the pairing record is per life) — recorded. Peer engine stopped right after pairing (no channel proven): reader shows `confirming` for 20 s at every read; `end` then answers `pairing_ended`? — NO: a session exists, so `{"ended":true}`; recorded.

## (M)/(PL) edits — written ≈01:52 (tree mtimes 01:52:10), BEFORE any mutant/plant run (trees Q/<name> made by Q/mcell/mk.py: copytree of Q/h + exact-string edit; anchor counted by program; `diff -r -u Q/h Q/<name>` below = the only hunks)
Correction (section 7, once): PL-1's named line `kill_pid(relay_pid).await;` counts 2 in Q/h (the pre-existing banner path :393 and the stop arm :438); anchor narrowed to the stop arm's two lines `if relay_stopped {
 kill_pid(relay_pid).await;` = 1. Only :438 is edited.

### x1 — x1: anchor grep -c -F 'let relay_stopped = killed' in Q/h/crates/coagent-daemon/src/relay_child.rs = 1
```diff
--- h/crates/coagent-daemon/src/relay_child.rs	2026-12-12 00:14:18
+++ x1/crates/coagent-daemon/src/relay_child.rs	2026-12-12 01:51:33
@@ -430,16 +430,16 @@
                     // after the guard's death, when the system has reaped it; the whole stop stays
                     // inside `stop`'s 8 s bound.
                     // RED CONTROL `stop_leaves_relay`: the broken variant leaves the relay running.
+                    if killed {
+                        let _ = child.start_kill();
+                        let _ = child.wait().await;
+                    }
                     let relay_stopped = killed
                         && relay_pid > 1
                         && !cfg!(coagent_red = "stop_leaves_relay")
                         && pid_alive(relay_pid).await;
                     if relay_stopped {
                         kill_pid(relay_pid).await;
-                    }
-                    if killed {
-                        let _ = child.start_kill();
-                        let _ = child.wait().await;
                     }
                     if relay_stopped {
                         wait_pid_gone(relay_pid, Duration::from_secs(2)).await;
```

### x2 — x2: anchor grep -c -F 'wait_pid_gone(relay_pid, Duration::from_secs(2)).await;' in Q/h/crates/coagent-daemon/src/relay_child.rs = 1
```diff
--- h/crates/coagent-daemon/src/relay_child.rs	2026-12-12 00:14:18
+++ x2/crates/coagent-daemon/src/relay_child.rs	2026-12-12 01:51:35
@@ -441,9 +441,6 @@
                         let _ = child.start_kill();
                         let _ = child.wait().await;
                     }
-                    if relay_stopped {
-                        wait_pid_gone(relay_pid, Duration::from_secs(2)).await;
-                    }
                     // Diagnosis aid (as above): how long the stop took, and whether the guard had
                     // to be killed after the 5 s wait (and its relay stopped by pid).
                     crate::log!(
```

### x3 — x3: anchor grep -c -F 'let relay_stopped = killed' in Q/h/crates/coagent-daemon/src/relay_child.rs = 1
```diff
--- h/crates/coagent-daemon/src/relay_child.rs	2026-12-12 00:14:18
+++ x3/crates/coagent-daemon/src/relay_child.rs	2026-12-12 01:51:38
@@ -430,8 +430,7 @@
                     // after the guard's death, when the system has reaped it; the whole stop stays
                     // inside `stop`'s 8 s bound.
                     // RED CONTROL `stop_leaves_relay`: the broken variant leaves the relay running.
-                    let relay_stopped = killed
-                        && relay_pid > 1
+                    let relay_stopped = relay_pid > 1
                         && !cfg!(coagent_red = "stop_leaves_relay")
                         && pid_alive(relay_pid).await;
                     if relay_stopped {
```

### x4 — x4: anchor grep -c -F 'pairing_ended = true;' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x4/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:45
@@ -2529,8 +2529,8 @@
                 let f = p.pairing.abort();
                 self.fail_pairing_with(Some(f), "ended by the local user")
                     .await;
-                pairing_ended = true;
             }
+            pairing_ended = true;
         }
         // Additive fields only; `ended` is unchanged in every case, and the answer with no session
         // and no waiting pairing stays exactly `{"ended": false}` (the installed app compares it).
```

### x5 — x5: anchor grep -c -F 'let already_ended = s.m.d.ended;' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x5/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:46
@@ -2545,8 +2545,7 @@
         };
         // DAEMON-LEFTOVERS (Item 4, the coordinator's ruling R5): the session was ended before this
         // call; `ended` stays `true`.
-        let already_ended = s.m.d.ended;
-        if !already_ended {
+        if !s.m.d.ended {
             let kind = if s.rec.role == SessionRole::Convener {
                 "session.end"
             } else {
@@ -2555,6 +2554,7 @@
             self.drive(Event::SendEnd(kind));
             self.end_session("ended by the local user").await;
         }
+        let already_ended = self.sess.as_ref().is_some_and(|s| s.m.d.ended);
         let mut reply = json!({"ended": true});
         // RED CONTROL `end_already_field_dropped`: the broken variant never adds `already_ended`.
         if already_ended && !cfg!(coagent_red = "end_already_field_dropped") {
```

### x6 — x6: anchor grep -c -F 'restored: false,' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x6/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:48
@@ -1512,7 +1512,7 @@
             peer_asks: false,
             quarantined: vec![],
             relay_identity_changed: false,
-            restored: false,
+            restored: true,
             proven_once: false,
         }
     }
```

### x7 — x7: anchor grep -c -F 'const SAVED_PORT_RETRY_FOR: Duration = Duration::from_secs(3);' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x7/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:49
@@ -1089,7 +1089,7 @@
             Ok(c) => c,
             Err(first) if port != 0 => {
                 const SAVED_PORT_RETRY_EVERY: Duration = Duration::from_millis(250);
-                const SAVED_PORT_RETRY_FOR: Duration = Duration::from_secs(3);
+                const SAVED_PORT_RETRY_FOR: Duration = Duration::from_millis(4500);
                 let mut again = None;
                 // RED CONTROL `saved_port_once`: the broken variant tries the saved port once.
                 if at_restore
```

### x8 — x8: anchor grep -c -F 'self.ensure_own_relay(false).await;' in Q/h/crates/coagent-daemon/src/engine.rs = 2
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x8/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:50
@@ -3447,7 +3447,7 @@
         }
         // R6: a failed own relay child is started again on its clock (no waiting without one).
         if self.own_relay_wanted() && self.relay_retry.due(now()) {
-            self.ensure_own_relay(false).await;
+            self.ensure_own_relay(true).await;
         }
         // Idle exit.
         if !self.session_active()
@@ -3499,7 +3499,7 @@
         let active = self.sess.as_ref().map(|s| !s.m.d.ended).unwrap_or(false);
         if active {
             self.end_relay_life(SlotEvent::ExitedInSession);
-            self.ensure_own_relay(false).await;
+            self.ensure_own_relay(true).await;
         } else {
             self.end_relay_life(SlotEvent::ExitedWithoutSession);
         }
```

### x9 — x9: anchor grep -c -F 'let repeated_change =' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x9/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:51
@@ -3093,8 +3093,8 @@
                 // changed relay identity is logged once per change, as design 06's text is; the
                 // retries themselves are unchanged. Every other cause logs at every attempt.
                 // RED CONTROL `identity_line_every_attempt`: the broken variant logs it every time.
-                let repeated_change =
-                    changed && !newly_changed && !cfg!(coagent_red = "identity_line_every_attempt");
+                static SEEN_CHANGE: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);
+                let repeated_change = changed && SEEN_CHANGE.swap(true, std::sync::atomic::Ordering::Relaxed) && !cfg!(coagent_red = "identity_line_every_attempt");
                 if !ended && !repeated_change {
                     log!("session link down ({why}); reconnecting");
                 }
```

### x10 — x10: anchor grep -c -F 'if !s.proven_once && s.m.channel_proven() {' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ x10/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:52
@@ -3193,7 +3193,7 @@
         // DAEMON-LEFTOVERS (Item 11): record, once, that the session's channel was proven; the
         // record is kept (the proof itself is false again after any lost link).
         if let Some(s) = self.sess.as_mut() {
-            if !s.proven_once && s.m.channel_proven() {
+            if !s.proven_once && s.m.connected() {
                 s.proven_once = true;
             }
         }
```

### pl1 — pl1: anchor grep -c -F '                    if relay_stopped {
                        kill_pid(relay_pid).await;' in Q/h/crates/coagent-daemon/src/relay_child.rs = 1
```diff
--- h/crates/coagent-daemon/src/relay_child.rs	2026-12-12 00:14:18
+++ pl1/crates/coagent-daemon/src/relay_child.rs	2026-12-12 01:52:10
@@ -435,7 +435,7 @@
                         && !cfg!(coagent_red = "stop_leaves_relay")
                         && pid_alive(relay_pid).await;
                     if relay_stopped {
-                        kill_pid(relay_pid).await;
+                        let _ = Command::new("/usr/bin/pkill").args(["-f", "tpl1/debug/coagent relay"]).status().await;
                     }
                     if killed {
                         let _ = child.start_kill();
```

### pl2 — pl2: anchor grep -c -F 'let mut reply = json!({"ended": false});' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ pl2/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:53
@@ -2538,7 +2538,7 @@
         let pairing_ended = pairing_ended && !cfg!(coagent_red = "end_pairing_field_dropped");
         let Some(s) = self.sess.as_ref() else {
             let mut reply = json!({"ended": false});
-            if pairing_ended {
+            if true {
                 reply["pairing_ended"] = json!(true);
             }
             return Response::ok(id, reply);
```

### pl3 — pl3: anchor grep -c -F 'let mut reply = json!({"ended": true});' in Q/h/crates/coagent-daemon/src/engine.rs = 1
```diff
--- h/crates/coagent-daemon/src/engine.rs	2026-12-12 00:14:18
+++ pl3/crates/coagent-daemon/src/engine.rs	2026-12-12 01:51:54
@@ -2555,7 +2555,7 @@
             self.drive(Event::SendEnd(kind));
             self.end_session("ended by the local user").await;
         }
-        let mut reply = json!({"ended": true});
+        let mut reply = json!({"ended": !already_ended});
         // RED CONTROL `end_already_field_dropped`: the broken variant never adds `already_ended`.
         if already_ended && !cfg!(coagent_red = "end_already_field_dropped") {
             reply["already_ended"] = json!(true);
```

Expected (test files run per mutant = all six `dl_*` files + named extras):
- X-1 (relay probed/killed AFTER the guard is reaped): after the guard dies the relay is reparented to launchd → `pid_alive` true, `kill -KILL` still hits the same pid (it cannot be reused while running) → dl_orphan likely GREEN: **survives** (pid-reuse window exists only if the relay exited meanwhile; the property attacked is "the pid cannot have passed to another process"). Probe: zombie case (relay dead before the guard is reaped → after reap, pid free → X-1 would signal a free/reused pid: not observable without reuse). Expected EQUIVALENT-or-survivor; grade per RULED 3.
- X-2 (no wait for the relay's exit): dl_orphan asserts the relay gone within its own wait (`gone` at :131, polling) → likely survives; probe Item 1 "relay alive at reply" moves (H: false; X-2: maybe true for ≤ms). Extra: none.
- X-3 (relay signalled at every stop): normal stop has guard exited → relay already gone → pid_alive false → no kill: mostly EQUIVALENT; when the guard exits normally its relay is killed by the guard first. dl_orphan's guard-alive case asserts no KILLED text (`:176`), text is keyed on `killed` too? No: text keyed on relay_stopped → if relay still alive at that moment the line gains "stopped by pid". Expected survives/equivalent.
- X-4 (pairing_ended whenever a pairing exists): dl_end_status — after a FAILED pairing (state failed), `end` would add pairing_ended → expected RED at dl_end_status :78 (`line.contains(NO_SESSION_RESULT)` after "Nothing waits any more").
- X-5 (already_ended true on every session): dl_end_status :97 `{"ended": true}` first end → RED.
- X-6 (restored true for a new session): aw_off (key paths in session gain `session.restored`) RED; dl_end_status restored checks RED.
- X-7 (4.5 s window): dl_saved_port's busy-port case (holds the port longer than 3 s?) → expected RED at :70 (`assert_ne!(now, saved)`) if its hold is between 3 and 4.5 s; else survives → probe Item 7 3.5 s hold moves.
- X-8 (retry on tick/exit too): no lane test exercises a held port on relay exit → **survives**; probe x8scope moves (status stalls ~3 s).
- X-9 (once per process life): dl_cert_line has ONE change → survives; probe Item 9 change 2 moves (H logs 2 lines total; X-9 logs 1). Test processes running two daemons in one process: none of the daemon tests run daemons in-process (coagentd is spawned as a child process per daemon) → the static is per daemon process; unit tests in engine.rs share it.
- X-10 (latch on connected): dl_confirming 11a (joiner drops binary frames: channel never proven but `connected`? connected requires live && peer_present) → may RED at :66 if connected flips true while unproven; else survives.
- PL-1: dl_orphan sibling assertion `:132`/`:177` RED (pkill kills the sibling too). Other dl_orphan cases in the same binary may also fail (their relays share the pattern).
- PL-2: dl_end_status :56 (`{"ended": false}` fresh) RED; (I) fresh-daemon byte compare FAIL.
- PL-3: dl_end_status :113 (second end `{"ended":true,"already_ended":true}`) RED.

## (B) Q/db made ≈01:52 — expected answers BEFORE the run
Q/db = `cp -R Q/d` + the six `tests/dl_*.rs` from Q/h; `cmp` each = identical (6/6 "cmp ok"); `diff -rq Q/d Q/db` = only those six files (two pre-existing symlink loops under tests/gate reported as loops in both trees); tests/common/mod.rs identical at D and H (diff -q). Cargo autotests on (only gate_r6_model has an explicit [[test]]), so the six are discovered.
Expected at D (each must go RED on the property its item adds; a green at D means the test does not test the item):
- dl_end_status: RED at the first `pairing_ended` assertion (:74 or :85) — D has no such field.
- dl_orphan: RED at `gone` (:131) — D leaves the relay running after killing a SIGSTOPped guard.
- dl_reconnect: RED at :127 (`r1 - r0 >= 8`) or the 60 s wait — D's backoff cap is design 03's 60 s.
- dl_saved_port: RED at :63 (`assert_eq!(now, saved)`) — D takes a new port at once.
- dl_cert_line: RED at :55 (lines == 1) — D logs the identity line at every attempt.
- dl_confirming: RED at :66 (`confirming` expected, D reads `done` from the pairing step).

## (G) Merge readiness — scratch part before 01:54:38 (no build yet)
- Q/mg: `git init -q`; first attempt's commit line failed (zsh did not word-split my `$G` variable; NO commit made, `rev-list --all` = 0) — form corrected once (a shell function `gc`), same repo continued. Every git in Q/mg with HOME=Q/home GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1; commits with -c user.name=check -c user.email=check@invalid -c commit.gpgsign=false. Q/m = `git archive M | tar -x` (this cell only).
- **Tree proof (TESTED):** synthetic D tree b60bc50a97735ea932aeb46962ba3d86e3ef7b4c = real; h 3377d570f253ff21970a1ddca34b3aa6afd4def2 = real H tree; m cd704273b3a05c298353ae32635e4eca5fc13161 = real M tree. All EQUAL → no STOP Q1. `git remote` count 0.
- **Expected before the merge:** D..H 14 paths, D..M 27 paths (apps/desktop/** + BACKLOG.md; the "26" I wrote in (D) was the control line count of a different filter — the program count here is 27), shared = BACKLOG.md only → a textual conflict can arise only in BACKLOG.md (both append at its end: a conflict is EXPECTED there, resolved by program, M's block first); apps/desktop is excluded from the workspace (Cargo.toml `exclude`), so M changes nothing the daemon builds: expected test results = T1's.
- **P (READ only):** M..P 11 paths; shared with D..H = BACKLOG.md only. P changes crates coagent-crypto and coagent-proto (and docs/CRYPTO-GLUE.md, scripts/red-controls-pair.sh): coagent-daemon depends on BOTH (`crates/coagent-daemon/Cargo.toml` at H :23-24) → a merge after P needs the daemon suite re-run on top of P (RULED 5: recorded, not done).
- **Merge (TESTED, merge commit time 01:54:38):** `checkout -q -f h` (tree 3377d570… = H); `merge --no-ff --no-edit m` → rc 1, "CONFLICT (content): Merge conflict in BACKLOG.md", every other path clean (apps/desktop/** from M). As expected. Resolved by program (Q/mcell): base (stage 1, D's file, 426922 B) is a byte prefix of both sides; result = M's file (428997 B) + H's appended block → M's file a byte prefix of the result (True), result ends with H's block (True), length 442835 = sum; no conflict markers left (count 0). Scratch commit 991ec87 "Merge branch 'm' into h". `git diff h HEAD -- crates scripts Cargo.toml Cargo.lock` = 0 lines: the merged build inputs equal H's. Test run of the merged tree waits for its slot (last heavy run).

## (W) words scan — READ 01:56:31 (program Q/wcell, evidence later W/)
`git diff -U0 D H`, added lines in .md files and comment lines of code, words never/every/only/always/nothing/"no other": **53 hits** (list in Q/wcell/words.out). Each checked against code or a run (claims needing a run are tied to the run that tests them):
- BACKLOG (18 hits): record-only "Kept as it is … Nothing was built" entries and symptom texts matching Items 3/4/7/11 — each tested by (P)/(I)/(B).
- engine.rs:297 restored "Never saved": READ — `restored` is a field of the in-memory session struct, set in restore's literal / new_sess; I will check by program that no data file under any probe's data folder holds the word `restored` (P).
- engine.rs:300 latch "never cleared": READ — the only writes of `proven_once` at H are its init false and the latch `= true` (checked by grep below).
- engine.rs:1065 "`at_restore` is true only for the call [from restore]": READ — callers: :1058 `ensure_own_relay(true)` (restore), :3450 and :3502 `(false)` (on_tick, on_relay_exited). TRUE by reading; X-8 attacks it.
- engine.rs:2535 "the answer with no session and no waiting pairing stays exactly {"ended": false} (the installed app compares it)": the app source at H reads only `r["ended"] == Value::Bool(true)` (apps/desktop/src-tauri/src/service/session.rs:125) and `pairing.state == "waiting"` (views.rs:58); no byte compare of the `end` reply is in the app source at H or M (READ). **Note (W):** the reason given ("compares it") is not in the app source; the bytes ARE unchanged (to be TESTED in (I)/(P)), so the claim stands, its stated reason does not.
- engine.rs:3094 "Every other cause logs at every attempt": TESTED in (P) Item 9 (refused attempts between changes).
- relay_child.rs:426 / DAEMON.md:579 "never a process found by name" / "No other process is signalled": READ — the stop arm signals `relay_pid` from the guard's own line only; tested by (P) Item 1 sibling + PL-1.
- DAEMON.md:612 "The installed app reads only `waiting` from this field": TRUE at H's app source (views.rs:58 is the only read of `pairing.state`; grep for "confirming"/"done" in apps/desktop src and ui: none) (READ).
- DAEMON.md:600 "tried again every 250 ms, no new [try later than 3 s]": TESTED by (P) Item 7 and X-7.

## (S) T1 at H — TESTED 01:42:07-02:16:20 (Q/bin/t1.sh; log Q/suite.log, evidence S/)
Slot: `T1 SLOT OK: 01:41:47 { 7.30 8.46 8.35 } | 01:42:07 { 7.05 8.32 8.30 }`, heavy_runs.sh 4, df /private/tmp 210G, Laptop-DEV 17G.
- `rustc 1.100.0 (0ef1bc386 2026-11-09)`, host aarch64-apple-darwin, LLVM 23.1.5; cargo = Q/tools/cargo/bin/cargo. `Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/h/crates/coagent-daemon)` (the counted line; the bins were already in Q/th from the blind build of the same tree).
- STEP fmt exit 0 · STEP clippy (-p coagent-daemon --all-targets -D warnings) exit 0 · STEP bins exit 0 · STEP daemon exit 0 · STEP list exit 0.
- By program over the log: **92 `test result:` lines, all ok; 409 passed, 0 failed, 2 ignored**; 0 `panicked at`. Ignored = the two RULING tests (gr3 r3_item2…, r3_local_client_holding_64…). Warnings: 4× the same manifest warning "unused workspace dependency `rand_core`" (Cargo.toml:38; pre-existing, not in D..H) + its 4 summary lines = 8 `^warning` lines; no compiler warning.
- Every dl_ and dn_cert result: dl_cert_line 1/1 ok 8.36 s; dl_confirming 2/2 ok 20.61 s; dl_end_status 4/4 ok 2.51 s; dl_orphan 4/4 ok 6.58 s; dl_reconnect 1/1 ok 108.82 s; dl_saved_port 2/2 ok 6.01 s; dn_cert 1/1 ok 37.50 s (14 dl tests named in the log, all ok).
- Lane figures laid against mine: head_full3 = 92 lines, 409/0/2 → **mine 92, 409/0/2: equal**. base_full 86 lines, 395/0/2 → D's `--list` (below) 397 tests = 395+2: consistent.
- **Test lists (TESTED 02:16-02:17):** D `--list` in Q/d with Q/td (slot `D list` heavy_runs 1; no recompile: the D test build from the blind part was current, 0 Compiling lines — counted run is the blind build's `Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/d/crates/coagent-daemon)`). H 411 tests, D 397. **H − D = exactly the 14 dl_ tests; D − H = ∅** (no test dropped or renamed). Control: one name removed from a copy of H's set → the difference finds it.
- pgrep after: only my hb.sh (84230) and my own monitor's tail (stopped by me, task id). du: Q/th and Q/td below.

## (F) F-F series 1 started 02:18 (Q/bin/ff.sh, rule of the BLIND LIST; table Q/ff/series.tsv). Run 1 valid: `Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/h/crates/coagent-daemon)` + `RED CONTROL BUILD: coagent_red="seal_without_place"`; p1 H (tffh) RED 20.75 s at recovery_repro.rs:869:5 "V12/R4: an honest pair with a stalled socket lost a frame it had sealed". Results laid out when the 45 runs end.
### (F) result — TESTED 02:18:40-03:20:40 (45 runs; table Q/ff/series.tsv, evidence F/ with the green logs and each target's first log)
Order exactly B1 B2 ×5 with H2 after 8/16/24/32/40 (by program from the table). Every one of 45 logs holds `RED CONTROL BUILD: coagent_red="seal_without_place"`; each target's first log (p1 tffh, p2 tffd, p8-H2 tffh2) holds `Compiling coagent-daemon v0.0.1 (<tree>/crates/coagent-daemon)` from an empty target; later runs in the same target reuse that build (no source change), so they show no Compiling line — I count them as runs of the build their target's first log shows. 0 VOID.
| side | runs | green (missed the break) | RED |
|---|---|---|---|
| H (tffh) | 20 | 3 (p9 02:41:02, p14 02:49:32, p15 02:50:18) | 17 |
| D (tffd) | 20 | 1 (p3 02:20:26) | 19 |
| H2 (tffh2, not counted) | 5 | 1 (after p16, 02:51:40) | 4 |
Every RED at recovery_repro.rs:869:5 "V12/R4: an honest pair with a stalled socket lost a frame it had sealed". Test seconds min 19.33 / median 20.38 / max 27.03. Loads at each start are in the table (all 1-min < 8 by the slot rule).
**Rule applied (fixed in the BLIND LIST):** H has ≥ 1 green → one-sided Fisher exact (H green rate higher): **p = 0.3025 > 0.05 → H's rate is NOT shown higher than D's.** The second series is not called for; bisect not called for. For the record: D (the base) also misses the break (1/20), which the lane never saw at base (its base 0 of 9 + 20/20 RED).

## (B) the six dl files at D — TESTED (Q/db, target Q/tdb from empty; log Q/mcell/db.run.log, evidence B/)
`Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/db/crates/coagent-daemon)`; STEP bins exit 0. Each file `--no-fail-fast --test <file>`:
| file | result at D | first failing line | property? |
|---|---|---|---|
| dl_cert_line | 0/1 FAILED 10.08 s | dl_cert_line.rs:55 "the per-attempt line once per change" | yes (Item 9) |
| dl_confirming | 1 ok / 1 FAILED 5.03 s | dl_confirming.rs:66 read 0 at 107 ms `"state":"done"` (11a); 11b/11c green (unchanged behaviour) | yes (Item 11) |
| dl_end_status | 1 ok / 3 FAILED 2.29 s | :74 `{"ended":false}` (dl3 cancel), :100 (dl4 second end), :139 "kept from before this start" (dl5); dl3 fresh-daemon green (unchanged by design) | yes (Items 3,4,5) |
| dl_orphan | 1 ok / 3 FAILED 7.65 s | :131 "the relay the guard reported is gone" (End, Shutdown, Term); the "running guard" opposite case green | yes (Item 1) |
| dl_reconnect | 0/1 FAILED 151.56 s | common/mod.rs:64 "timed out after 60s waiting for: both sides linked again" (the 60 s wait, as in the lane's variant; not the ≥8 line) | yes (Item 6, via the wait) |
| dl_saved_port | 1 ok / 1 FAILED 6.58 s | :63 "the saved port again"; the busy-after-3 s case green (unchanged) | yes (Item 7) |
All six as I expected (expected answers written before). The greens at D are exactly the cases that state unchanged behaviour. pgrep after: nothing.

## (R1) red script on the 16-row subset — attempt 1 at 03:25:42 never ran: MY wrapper called `rustc -Vv` before the script's env.sh put the toolchain on PATH ("rustc: command not found", exit 127; no build, Q/tc left empty, Cargo.lock sha256 cd92a00c…ef94 before = after). Log kept as Q/r1_attempt1_rustc_not_found.log. Form corrected once (env.sh sourced first, inside Q/c); attempt 2 started 03:26:10 with CARGO_TARGET_DIR=Q/tc (still empty). Rows selected by program from the script: 16 (relay_orphan, orphan_on_guard_kill, seal_without_place ×2 [V12, F-F], DN-r2, DN-r8, DL-1 ×2 [end, shutdown], DL-3, DL-4, DL-5, DL-6, DL-7, DL-9, DL-11a, DL-11c).
### (R1) result — TESTED 03:26:16-04:09:34 (Q/r1.log; row logs Q/tools/tmp/m1-daemon-red/; evidence R1/)
rustc 1.100.0 (0ef1bc386 2026-11-09); Cargo.lock sha256 cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94 before = after. **16 of 16 rows RED (as required)**, each on its own property line:
11 relay_orphan → "relay and guard processes gone" timeout · G9 orphan_on_guard_kill → "the relay is gone" timeout · V12 seal_without_place → "1 frames lost at the link queue" · F-F seal_without_place → recovery_repro "V12/R4 … lost a frame it had sealed" · DN-r2 pin_mismatch_dropped and DN-r8 identity_field_never_set → "timed out after 120s waiting for: the guest's status names the changed identity" · DL-1 stop_leaves_relay (End, Shutdown) → "the relay the guard reported is gone" · DL-3 → `{"ended":false}` · DL-4 → "the second end: … already ended" · DL-5 → "kept from before this start" · DL-6 → "timed out after 60s waiting for: both sides linked again" · DL-7 → "the saved port again" · DL-9 → "the per-attempt line once per change" · DL-11a → read 0 at 50 ms `"state":"done"` · DL-11c → "convener while the link is down: … confirming".
Build lines by program: every row log holds `RED CONTROL BUILD: coagent_red=…` (2-3 each) and `Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/c/crates/coagent-daemon)` — except the DL-1 Shutdown row (0 Compiling: same variant as the DL-1 End row just before, build reused, nothing changed) and the F-F row (1: its bins reused from the V12 row, same variant).
**Final clean run (the script's own): green, 94 test binaries, 414 passed / 0 failed / 2 ignored (the two rulings)** (-p coagent-daemon -p coagent-mcp).
**RULED 2's sentence:** the red script was run on its 16-row subset (RED_ONLY) plus its final clean run, NOT whole (the other 211 rows were not run by this check).
Lane comparison: the lane's WHOLE run had F-F STILL GREEN once; in my subset run F-F was RED — consistent with (F)'s rates (H misses ≈ 3/20).

## (R2) each lane red name by hand — TESTED 04:10-04:19 (Q/h, target Q/thr; COAGENT_RED_DN for build and test; whole test file; Q/r2/, evidence R2/)
Every log: 2 `Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/h/crates/coagent-daemon)` + 2 `RED CONTROL BUILD` lines.
| variant | file | result | failing test(s) → line | others in file |
|---|---|---|---|---|
| stop_leaves_relay | dl_orphan | 1 ok/3 FAILED 8.05 s | end, shutdown, **sigterm** → :131 "the relay the guard reported is gone" | opposite case ok |
| end_pairing_field_dropped | dl_end_status | 3/1 | dl3 cancel → :74 | fresh, dl4, dl5 ok |
| end_already_field_dropped | dl_end_status | 3/1 | dl4 → :100 | others ok |
| restored_field_never_set | dl_end_status | 3/1 | dl5 → :139 | others ok |
| backoff_cap_ignored | dl_reconnect | 0/1 153.11 s | dl6 → common/mod.rs:64 60 s link wait | — |
| saved_port_once | dl_saved_port | 1/1 | dl7 freed → :63 | busy case ok |
| identity_line_every_attempt | dl_cert_line | 0/1 | dl9 → :55 | — |
| pairing_done_unproven | dl_confirming | 1/1 | dl11a → :66 | 11b/c ok |
| pairing_proof_not_latched | dl_confirming | 1/1 21.52 s | dl11b_dl11c → :169 "convener while the link is down" | 11a ok |
| pin_mismatch_dropped | dn_cert | 0/1 130.46 s | :64 120 s wait "the guest's status names the changed identity" | — |
| identity_field_never_set | dn_cert | 0/1 129.38 s | same | — |
| identity_line_every_attempt | dn_cert | **ok** 38.66 s | — (dn_cert checks the status field, not the line count: expected green) | — |
Each variant fails exactly the test of its own property and no other test of its file. The SIGTERM case of DL-1 (not a red-script row) is RED by hand.

## (M)/(PL) result — TESTED 04:20:20-05:28:58 (Q/bin/mchain.sh; each tree Q/<n>, its own empty target Q/t<n>, ≥118 Compiling lines in each log; slot waits 04:32-04:37, 04:50-05:10, 05:12-05:22 not counted as work; evidence M/ and PL/ with each run log, diff and table.tsv)
Tests per mutant: the six dl files (cert_line 1, confirming 2, end_status 4, orphan 4, reconnect 1, saved_port 2 = 14); x6 + aw_off; x9 + dn_cert. Plants: their own file only.
| cell | edit (one hunk, diff in M/ or PL/) | result | first panic | expected (written ≈01:52) | match |
|---|---|---|---|---|---|
| X-1 | relay probed/killed after the guard is reaped | 14/14 ok | — | survives | yes → SURVIVOR, (P) Item 1 |
| X-2 | no wait for the relay's exit | 14/14 ok | — | survives | yes → SURVIVOR, (P) Item 1 |
| X-3 | drop `killed &&` | 14/14 ok | — | survives/equivalent | yes → SURVIVOR, (P) Item 1 opposite |
| X-4 | pairing_ended whenever a pend exists | end_status FAILED 2 passed 2 | dl_end_status.rs:78:5 (dl3 cancel, second end `{"ended":false,"pairing_ended":true}`); also dl4 :97 | RED :78 | yes — KILLED |
| X-5 | already_ended on every session | end_status FAILED 3/1 | dl_end_status.rs:97:5 "the first end: unchanged" | RED :97 | yes — KILLED |
| X-6 | restored true for a new session | end_status FAILED 3/1; aw_off FAILED 0/1 | dl_end_status.rs:126:9 "paired in this life: the key is absent"; aw_off.rs:179:5 the_switch_absent_is_the_base | RED both | yes — KILLED |
| X-7 | saved-port window 4.5 s | 14/14 ok | — | survives unless the hold is 3-4.5 s (holds are 1 s / 5 s) | yes → SURVIVOR, (P) Item 7 (3.5 s hold) |
| X-8 | saved-port retry on every call | 14/14 ok | — | survives | yes → SURVIVOR, (P) x8 |
| X-9 | identity line once per process | 14/14 ok + dn_cert 1/1 ok | — | survives | yes → SURVIVOR, (P) Item 9 |
| X-10 | latch on `connected` not `channel_proven` | 14/14 ok | — | may RED :66, else survives | survives → SURVIVOR, (P) Item 11 |
| PL-1 | stop arm uses `pkill -f <relay path>` | dl_orphan FAILED 1 passed 3 | dl_orphan.rs:132:5 "a relay the daemon did not start was not signalled (Shutdown)" — same line for End, Shutdown, SIGTERM | RED :132 | yes — CAUGHT (all three stop cases) |
| PL-2 | `if pairing_ended` → `if true` | end_status FAILED 2/2 | dl_end_status.rs:52:5 "byte-identical result" fresh daemon; also :78 | RED fresh (written ":56" — the assertion is at :52; same assertion) | yes — CAUGHT |
| PL-3 | `{"ended": true}` → `{"ended": !already_ended}` | end_status FAILED 3/1 | dl_end_status.rs:100:5 "the second end: ended stays true…" | RED second end (written ":113"; the assertion is at :100) | yes — CAUGHT |
PL-1 pgrep of `/private/tmp/qdl-cf0e2be/tpl1/debug/coagent relay` before: [] ; after: [] (Q/mcell/pl1.pgrep). pgrep -fl '/private/tmp/qdl-cf0e2b[e]' after the chain (05:29:01): only hb.sh 84230.
Line-number note: my written expected lines for PL-2/PL-3 were approximate (":56", ":113"); the assertions that fired are the ones named by property. Graded on the property, not the number.
Survivors to (P): X-1, X-2, X-3 (Item 1), X-7 (Item 7), X-8 (x8), X-9 (Item 9), X-10 (Item 11). Per RULED 3 a survivor is a finding only if a probe moves it and no lane test holds that input.

## (P) results part 1 — TESTED 05:29:52-05:38:50 (Q/probe/p.py, logs Q/pr/<tree>_<probe>*.log; pgrep after every run: only hb.sh 84230; evidence P/ at the end)
Probe correction (once, my tool, before any graded read): the Item 7 port holder and the X-8 grabber bound with SO_REUSEADDR 0/default and got `[Errno 48] Address already in use` at H, D and X-7 alike (TIME_WAIT of the relay's own connections; no OBS line written; logs kept Q/pr/{H,D,x7}_item7.log). Set to 1 (as Rust's std/tokio listeners do; two listeners on one port are still refused on macOS); diff kept as Q/probe/p.py.v1 → p.py (2 lines). Every Item 7 / X-8 row below is from the corrected program.
### `end`, every state, raw bytes (H 05:29:52-05:30:08, D 05:30:1x; lane test holding the case in brackets)
| state | H end1 / end2 | D end1 / end2 | status after (H) |
|---|---|---|---|
| fresh [dl3 fresh] | `{"ended":false}` ×2 (whole line `{"id":7,"ok":true,"result":{"ended":false},"v":1}`) | identical bytes | no session, pairing null |
| waiting invite, convener [dl3 cancel] | `{"ended":false,"pairing_ended":true}` / `{"ended":false}` | `{"ended":false}` ×2 | pairing failed "ended by the local user" |
| waiting invite_code, convener [dl3 code] | same as invite | `{"ended":false}` ×2 | same |
| waiting join, joiner (inviter SIGSTOPped) [none] | `{"ended":false,"pairing_ended":true}` (0.01 s) / `{"ended":false}`; join returns `invite_refused` "pairing failed" | `{"ended":false}` ×2, same join reply | joiner pairing failed |
| waiting join_code, joiner [none] | same as join | same as join | same |
| live, convener ends [dl4] | `{"ended":true}` / `{"already_ended":true,"ended":true}` | `{"ended":true}` ×2 | ended, pairing done, restored ABSENT |
| peer-ended, joiner [none] | `already_ended` both times | `{"ended":true}` ×2 | ended |
| live, joiner ends first [none] | `{"ended":true}` / `already_ended` | `{"ended":true}` ×2 | |
| peer-ended, convener [none] | `already_ended` ×2 | `{"ended":true}` ×2 | |
| restored ENDED, convener [dl5 partly] | `already_ended` ×2; status restored:true, pairing null | `{"ended":true}` ×2, restored ABSENT | |
| restored live, convener [dl5] | `{"ended":true}` / `already_ended`; restored:true | `{"ended":true}` ×2 | |
| restored, peer-ended joiner [none] | `already_ended` ×2; restored:true | `{"ended":true}` ×2 | |
| **RULED 8 combined** (ended session + new `invite`; + new `invite_code`) | `invite` ACCEPTED (pairing waiting, line returned); `invite_code` ACCEPTED; each `end` → `{"already_ended":true,"ended":true,"pairing_ended":true}` | `invite` and `invite_code` ACCEPTED (pairing waiting); `end` → `{"ended":true}` | — recorded, NOT graded (RULED 8) |
Expected-answer check: all as written at 01:50 except the combined state, where I wrote "ONE of pairing_ended/already_ended, not both": H gives BOTH (the AFTER-BLIND's reasoned answer). Question for the coordinator (RULED 8).
Key paths vs aw_off.rs lists (H): live paired-in-this-life convener and joiner: missing [] added []. Restored live joiner: added `session.restored` and `session.resyncs.key exchange clock`, missing `pairing.*` — at D the same state adds `session.resyncs.key exchange clock` and misses `pairing.*` too (pre-existing, not a state aw_off scripts); only `session.restored` is the lane's, as ruled (R10 (a)).
### Item 1 (H 05:30:38-05:31:17, D 05:31:17-05:32:03, repeated at H 05:34) [lane: dl_orphan dl1 End/Shutdown/SIGTERM; zombie: none; not stopped: dl1_opposite]
| case | H: stop/exit s, relay at reply, sibling, line suffix | D |
|---|---|---|
| guard SIGSTOP, end | 5.159 s; relay gone; sibling alive; "…(killed after the 5 s wait); its relay was stopped by pid" | 5.163 s; relay ALIVE (ps S) at reply and 500 ms later; no suffix |
| guard SIGSTOP, shutdown | exit 5.082 s; gone; alive; suffix | exit 5.07 s; relay ALIVE |
| guard SIGSTOP, SIGTERM | exit 5.077 s; gone; alive; suffix | exit 5.091 s; relay ALIVE |
| zombie (relay SIGKILLed by me while guard stopped): `/bin/kill -0` exit 0, ps stat `Z` | end 5.133 / shutdown 5.075 / term 5.074; gone; sibling alive; suffix "its relay was stopped by pid" | gone (reaped with the guard); no suffix |
| guard NOT stopped, end | 0.143 s; "relay guard stopped 1 ms after its end of input" (no suffix); gone | same |
All under stop's 8 s and the app's 10 s. Expected: all as written. **Machine fact (Item 1's NOT ESTABLISHED):** macOS `/bin/kill -0` on a zombie exits 0 (ps `Z`) — TESTED here.
Note: in the zombie case H's line says "its relay was stopped by pid" about a relay that had already exited (the KILL went to a zombie) — the suffix is true of the signal sent, not of a running relay stopped. Note-grade wording.
### Mutants X-1..X-3 on Item 1 (05:32-05:34; X-1 repeated 05:35)
- X-1: non-zombie cases = H. **Zombie cases (3 of 3, twice): NO suffix** ("…(killed after the 5 s wait)") where H prints "; its relay was stopped by pid" (3 of 3, twice). The order (signal BEFORE the guard is reaped, `<lb>` :121) moves a deterministic outcome on an input of mine; no lane test holds the zombie input.
- X-2: every case = H (relay gone at the reply, SIGKILLed relays vanish in < the probe's first read). Moves no outcome I can build; its effect is a wait for a process to be gone → timing-only (RULED 3).
- X-3: every case = H; guard not stopped: line "stopped 8 ms…", no suffix, relay gone (the guard reaped it before `pid_alive` asks). EQUIVALENT except a pid reuse (by reading: relay_stopped = pid_alive(relay_pid) after a guard that killed+reaped its child; only a reused pid answers) — no probe can plant it.
### Item 7 (corrected program; H 05:36, D 05:36, X-7 05:37; H and X-7 repeated 05:37) [lane: dl_saved_port 1 s / 5 s holds; 2.5 s / 3.5 s: none]
| hold from spawn | H (run 1 / run 2) | D | X-7 (run 1 / run 2) |
|---|---|---|---|
| 2.5 s | SAME port, no moved line, IPC ready 2.65 / 2.65 s | NEW port, moved line, IPC 0.05 s | SAME, 2.66 / 2.66 s |
| 3.5 s | NEW port, moved line, IPC 3.19 / 3.26 s | NEW port, moved line, IPC 0.06 s | **SAME port, no moved line, IPC 3.71 / 3.79 s** |
| SIGTERM 1 s into a 5 s hold | exited 0.015 / 0.011 s; relay/guard left [] | 0.058 s; [] | 0.017 / 0.013 s; [] |
Expected: as written (2.5 s same, 3.5 s new at H; X-7 moves). IPC is unanswered during the restore retry (2.65 s / ~3.2 s at H; D answers at once): as `<lb>` Item 7 says (restore runs before IPC).
### X-8 scope (H 05:37, D 05:38, X-8 05:38; H and X-8 repeated 05:38) [lane: none]
Own relay killed by me by pid, my listener takes its port 1-3 ms later; `status` timed for 5 s: H max 0.039 / 0.034 s, new port + moved line; D max 0.070 s; **X-8 max 3.158 / 3.158 s (the first status after the kill), then new port + moved line**. Expected: as written. RULED 3: an IPC answer held ≥ 3 s on the on_relay_exited path is an outcome.

## (P) results part 2 — TESTED 05:39-05:48 (logs Q/pr/*_item9*.log, *_item11.log; pgrep after each: only hb.sh 84230)
### Item 9 [lane: dl_cert_line (one change), dn_cert (one change); two changes: none]
Run 1 (05:39, H and X-9): host down 6 s between the changes gave 0 refused attempts (guest backoff longer than 6 s), so the flag never cleared and "change 2" was the same run of identity failures: H 1 line, X-9 1 line — not a valid second change (kept: Q/pr/{H,x9}_item9.log). Probe corrected once (Q/probe/p.py.v2 → p.py, 1 line): wait while the host is down until the guest has made ≥ 2 more attempts (refused = another cause), max 60 s. Why the guest cannot link in between: its pin is the ORIGINAL identity; any host restart without `--keep-relay-identity` keeps it mismatched, so "in between" can only be other-cause Downs.
| after change | H per-attempt lines / design-06 texts | X-9 | D |
|---|---|---|---|
| 1 | 1 / 1 | 1 / 1 | 3 / 1 |
| 2 (2 refused attempts in between) | **2 / 2** | **1 / 2** | 6 / 2 |
Expected: as written (H 2 and 2). X-9 moves the per-attempt count after the second change; no lane test holds two changes.
Pre-existing (D :2984-2988, H :3080-3087), Note for the next lane: the comment "the flag clears only on a successful attach" is wider than the code — `s.relay_identity_changed = changed` also clears it on every Down of another cause (TESTED above: the refused attempts cleared it).
### Item 11 [lane: dl_confirming 11a (convener, joiner engine dropping frames), 11b/11c; joiner's own side, code pairing, after end, after restart: none]
| case | H | X-10 | D |
|---|---|---|---|
| line pairing, honest, 20 ms reads both sides | waiting → confirming(conn false) both → conv confirming / joiner done(true) at 0.119 s → done both at 0.152 s; 0 reads confirming+connected | waiting → confirming → done; 0 reads confirming+connected | waiting → done(conn false) → done(true); never "confirming" |
| code pairing, honest | null → confirming both (0.039) → done both (0.148); 0 confirming+connected | same shape; 0 | done(false) → done(true) |
| convener while joiner down (line / code) | done, connected true (latched) | same | same |
| joiner after its restart | pairing null; restored true | same | pairing null; restored ABSENT |
| joiner engine SIGSTOPped after pairing, convener reads 20 s | confirming(false) ×76 | same | done(false) |
| convener engine SIGSTOPped, joiner reads 20 s | confirming(false) ×76 | same | done(false) |
| `end` after that, convener / joiner | `{"ended":true}`; pairing STAYS "confirming" (inviter / joiner) | same | done |
Expected: as written. X-10 moves no outcome I could build (no read ever showed connected true before the latch: `connected` needs the peer present and a live channel, which comes with the install). Grade: Minor (RULED 3, "moves no outcome you can build, not timing-only").
**Question / Note (Item 11 after end):** an ended session whose peer never proved itself reads `pairing.state == "confirming"` for the rest of the daemon's life (nothing clears `pend` on end; tested both roles). `<lb>` :175 says "confirming" while "a session exists and its proven_once is false" — an ended session still exists in the engine, so H follows the words; whether "confirming" is the intended word for an ENDED unproven session is not ruled. The app reads only `== "waiting"` (views.rs:58), so nothing it shows moves.

## (I) IPC differential — TESTED 05:48:5x-05:51:30 (harness Q/diffh/harness.py copied byte-identical, `cmp` 0, into Q/I/<run>/ for each run; comparer Q/diffh/compare.py; evidence I/)
DEBUG builds from (S) (`Q/th/debug`, `Q/td/debug`), NOT the release builds `<lb>` §8 names — the coordinator's ruling at issue (check brief (I)). Scenarios U (own relay child, ungated, kept relay identity so the restarted host re-links), C (invite_code/join_code), G (gated with the app's Mac flags, `--audit`, outside relay on 127.0.0.1 with an identity file, relay outage and return, restart); 81 replies per run; every "live" state read only after both sides `connected == true`: 0 NOT_SETTLED states in all 9 runs. Seeds 11 and 29 (printed in each run.log); order U,G,C (11) / C,U,G (29).
Runs (each ≈ 12-22 s): H11a 05:49:04, H11b 05:49:31, D11a 05:49:53, D11b 05:50:13, H29a 05:50:36, H29b 05:50:50, D29a 05:51:03, D29b 05:51:18, PL2_11 (Q/tpl2/debug) 05:51:30. pgrep after each: only hb.sh 84230.
**Comparer correction (ONCE, the per-run rule):** first comparison D11a↔H11a gave 46 failures, all `session.peer_nickname` (peer-<key id prefix>, per run like the already-masked `contacts[].nickname`) and `verify.shown_words[][]` (nested list; the mask matched one level). Corrected: `peer_nickname` added, `shown_words`/`words` masks to any depth (diff kept as compare.py.v1 → compare.py). Must-fire controls for the corrected rule: c_pr (peer_nickname → null: FAIL 1) and c_pr2 (dropped: FAIL 1). First-pass outputs kept (Q/I/cmp_*.txt, raw_*.json; also 4 EMPTY files `raw_<x> <y>_.json` from my zsh word-split slip, kept, not used).
**Same-tree set (noise floor), by program, corrected comparer `--raw`:** H11a~H11b 31 cells, D11a~D11b 9, H29a~H29b 21, D29a~D29b 51; union 69 cells (Q/I/noise2.json, printed in Q/I/raw2_*.json): `attached`, `exchange_in_flight`, `peer_present`, `pending_exchanges`, `epoch`, `connected`, `last_proven_frame_s` at just_paired_*; `pairing.state` at G/just_paired_b; `verify.{ceremony,words,shown_words}` at live / outage / after_* states (my harness sends `verify_start` in a seed-shuffled order, so whether the peer's words are shown at the read is a race); `reconnects`, `not_connected_since` (class iii); `exchange_in_flight` at G/after_restart_a. Rests on ONE repeat per tree per seed.
| D vs H | (i) | (ii) | (iii) | (iv) | (v) | failures v off | failures v on | failing cells NOT in the same-tree set |
|---|---|---|---|---|---|---|---|---|
| 11a | 9 | 7 | 6 | 6 | 2 | 2 | **0** | 0 |
| 11b | 9 | 7 | 4 | 6 | 9 | 27 | 18 | 0 |
| 29a | 9 | 7 | 5 | 5 | 7 | 41 | 34 | 0 |
| 29b | 9 | 7 | 6 | 6 | 7 | 11 | 4 | 0 |
Class (i): exactly `pairing_ended` at end_waiting_invite/code and `already_ended` at end_already / peer-ended / after-restart-ended. Class (ii): `restored` only at side a after its restart (U, G). Class (iv): `confirming` vs `done` only at just_paired_* with connected not true. Every (v) cell passed is in my printed same-tree set (comparer refuses otherwise). Fresh-daemon `end` bytes identical in all 4 comparisons (U end_none ×2, G end_none).
**Judgement on the remaining failing cells (11b, 29a, 29b):** all are cells of my own printed same-tree set (by program: 0 outside it), on paths no line of `git diff D H -- crates` assigns or gates (grep of added/removed lines for verify|shown_words|pending_exchanges|epoch|last_proven_frame|exchange_in_flight|peer_present|attached: 0 lines). By `<lb>` §8's letter ("everything else is a failure") they are failures; I judge them NOISE of my harness (they differ between two runs of one tree), not N3, and say so for the coordinator; the clean pair 11a (0 failures with v on) is the comparison I stand on. No allowed class was widened to pass them.
**Must-fire controls** (on D11a↔H11a, v on): c_i (pairing_ended on a live end) FAIL 1; c_ii (restored on the never-restarted side) FAIL 1; c_iii (ended flipped) FAIL 1; c_iv (confirming on a connected live read) FAIL 1; c4 (attached flipped in a live state) FAIL 1; c5 (peer_present at ended_b) FAIL 1; c6 (a resyncs name no base shows, at U/after_restart_live_a) FAIL 1; c7 (resyncs name at live) FAIL 1; **c9 (connected true → false on U/after_restart_live_a, a CONNECTED reply)** FAIL 1; c_fresh (fresh end gains a field) FAIL 1; c_pr, c_pr2 FAIL 1 each. **PL-2** (Q/tpl2/debug, seed 11) vs D11a: FAILURES 3, all "FRESH-DAEMON END BYTES differ" (U end_none, U end_none_again, G end_none: `{"ended":false,"pairing_ended":true}`) — CAUGHT.

## (W) the lane's sentences — READ/TESTED 05:55-06:05 (docs/DAEMON.md hunks + new section, M0-OUTCOMES paragraph, code comments; BACKLOG appends by the 01:56 words scan; each against code at H or my run)
| where (H) | sentence (short) | evidence | grade |
|---|---|---|---|
| DAEMON.md:185 | `session.restored` true when loaded from disk at this start, absent for a session paired in this life | (P) end/restored rows; (I) class (ii) only at a's restarts; aw_off keys unchanged | true |
| DAEMON.md:185 | `pairing.state` waiting / confirming (session exists, other side not yet proven) / done (once, in this life; an outage does not change it back) / failed | (P) Item 11 (both roles, code+line, outage); X-10 | true |
| DAEMON.md:194 | `pairing_ended` when this call cancelled a waiting pairing; `already_ended` when ended before; absent otherwise; no session no pairing → exactly `{"ended": false}` | (P) end rows, (I) fresh bytes, PL-2 | true (combined state gives BOTH: consistent with the words; RULED 8 question) |
| DAEMON.md:405, :510 | backoff 1 s doubling to 10 s | code `backoff_max` 10 s; (T) | true |
| DAEMON.md new §, Item 1 | relay pid signalled BEFORE the guard is killed; exit awaited ≤ 2 s; line ends "; its relay was stopped by pid"; **No other process is signalled: not one found by name or port** | code; (P) Item 1 sibling alive ×6 at H; PL-1 caught | true. (N5: no — protection claimed = protection given.) The ORDER is not held by any lane test (X-1 survives, see findings) |
| same | measured: before the lane alive 2 s after each of 3 stops; after, gone; `end` 5.25 s, exit 5.14 s after shutdown, 5.12 s after SIGTERM; outside `coagent relay` kept running | (P) at D: alive at reply and +500 ms ×3; at H: gone ×3 (twice); end 5.159/5.128 s, shutdown 5.082/5.073, SIGTERM 5.077/5.076; sibling alive | CONFIRMED in kind and size (RULED 7; my probe checks +0.5 s, not +2 s) |
| same | "Remaining gap: … leaves a pid that is free and could be another process's by the time it is signalled" | code: a FREE pid fails `pid_alive` and is not signalled; only a REUSED one is — sentence says "could be another process's", correct | true (my BL-9 (a) worry not borne out by this wording) |
| same | guard-exit line written after the engine is told | relay_child.rs diff (send then log) | true |
| same | cap: :2196 shape 14.4/11.5/18.3 s vs before 8.2/12.5/48.9 s; SERVICES 51.3-96.4 s | NOT re-run (lane harness shape); lane files SHOWN (run table rows 5, 8) | not re-measured: Note (UNSHOWN by me); "before" overlaps "after" in two of three runs |
| same | `dl6`: reconnects +11 in a 90 s outage, linked 8.4 s after | (T) below | see (T) |
| same | saved port: every 250 ms, no new try later than 3 s after the first failure, before any port is taken; later restarts keep their single try; dl7 1 s / 5 s | (P) Item 7 (2.5 s same, 3.5 s new, IPC 2.65/3.2 s), X-8 probe at H (no hold) | true |
| same | identity line "logged once per change, as design 06's text is"; dl9 one line one text after two more attempts | (P) Item 9: change 1 → 1/1; change 2 after refused attempts → 2/2 | true ("change" = a new run of identity failures; a refused attempt in between clears the flag) |
| same | confirming: dl11a convener `confirming` at each of 72 reads over 20 s; after `end` unproven it stays `confirming` (owner to rule); the app reads only `waiting` | (P) 76/76 reads over 20 s both roles; after end: confirming both roles; app views.rs:58 | true |
| M0-OUTCOMES :462 | summary of the above with the same figures | as above | true; same Note on :2196 figures |
| engine.rs:2535 comment | fresh `end` stays exactly `{"ended": false}` "(the installed app compares it)" | bytes identical (P),(I); the app source at H/M reads only `ended == true` | Note: the reason is not in the app source |
| D :2984 / H :3080 comment (pre-existing) | "the flag clears only on a successful attach" | code + (P) Item 9: any other-cause Down clears it | pre-existing, Note for the next lane |
| relay_child.rs kill_pid doc (pre-existing, not edited) | "Used only for the relay pid … when that guard has died" | now also used while the guard lives (stuck) | pre-existing wording now wider than the use: Note |
Words never/every/only/always/nothing/"no other" (53 hits, 01:56): none found false.

## (T) dl_reconnect alone, alternating — TESTED 05:59:22-06:14:10 (Q/bin/tcell.sh; H in Q/h with Q/th, D in Q/db with Q/tdb; slot rule before each; logs Q/tcell_*.log, table Q/tcell.tsv; evidence T/)
| run | side | start, load | result | DL-6 line / failing assertion |
|---|---|---|---|---|
| 1 | H | 05:59:22 {6.10 9.04 9.50} | ok 99.70 s | reconnects 1 → 12 (+11); both linked **7.8 s** after the relay listened again |
| 1 | D | 06:01:24 {6.97 8.35 9.16} | FAILED 137.95 s | +6; linked **45.7 s** → dl_reconnect.rs:127 (`r1 - r0 >= 8`) |
| 2 | H | 06:04:03 {6.82 7.80 8.80} | ok 97.38 s | +10; **5.1 s** |
| 2 | D | 06:06:00 {8.52 8.06 8.77}* | FAILED 152.57 s | common/mod.rs:64 "timed out after 60s waiting for: both sides linked again" (> 60 s) |
| 3 | H | 06:08:53 {7.26 7.92 8.60} | ok 109.48 s | +10; **16.8 s** |
| 3 | D | 06:11:03 {7.32 7.68 8.40} | VOID: `cargo` (pid 13237) got SIGKILL ("Killed: 9") at ≈06:11:15, 12 s in, the test running; NOT sent by me (no command of mine ran then; my only signals are by recorded pid). The test's outside relay was gone too; the orphaned test binary 13510 (ppid 1) and its two coagentd 13532, 14945 were LEFT (Q paths, mine): recorded, then `kill -CONT`, `-TERM` 06:11:32, gone by 06:11:34 (no KILL needed). Cause unknown → Open. |
| 3r | D | 06:11:59 {6.35 7.35 8.23} | FAILED 131.15 s | +6; linked **39.6 s** → :127 |
*the 1-min load read at the run's start (the slot's two reads were 7.93 / 7.96 < 8).
At D the test fails as `<lb>` Final (e) expects: twice on its own assertion :127 (attempts +6 < 8), once on the 60 s link wait. H: linked 5.1-16.8 s, attempts +10/+11. Lane's figures: dl6 +11, 8.4 s (SHOWN, head_dl2) — CONFIRMED in kind and size.
**Landing sentence (ii)** "within about 12 seconds, at most about 25, instead of up to a minute and a half": my H 7.8 / 5.1 / 16.8 s (lane :2196-shape 14.4 / 11.5 / 18.3) — within "at most about 25", typical ≈ 10-12 s: holds; D 45.7 s, 39.6 s, > 60 s on the same test (the lane's 8.2/12.5/48.9 on its harness; SERVICES 51-96 s): "up to a minute and a half" rests on the SERVICES runs; at D on this test I saw 40 to > 60 s. I would sign: "… link again in about 5 to 17 seconds on our test (at most about 25), where before it took 40 seconds to over a minute."
Process note (against me, 06:15): `git -C Q/mg status --short` and `log --oneline -1` were run WITHOUT the brief's HOME/GIT_CONFIG_GLOBAL=/dev/null/GIT_CONFIG_NOSYSTEM prefix (read verbs only; nothing written; git may have read the global config file). Not repeated.

## (G) merged tree — TESTED 06:20:00-06:54:05 (Q/bin/g.sh; tree Q/mg at scratch merge 991ec87, target Q/tmg from empty; slot `G SLOT OK: 06:19:39 {7.40 …} | 06:19:59 {7.30 …}`; log Q/g_suite.log; evidence G/)
`Compiling coagent-daemon v0.0.1 (/private/tmp/qdl-cf0e2be/mg/crates/coagent-daemon)`; STEP bins exit 0; STEP daemon exit 0. **92 `test result:` lines, all ok: 409 passed, 0 failed, 2 ignored** = T1 at H exactly; 0 panics; warnings only the pre-existing `rand_core` manifest warning. All 7 `dl_`/`dn_cert` binaries ran green. No red in the merged tree. pgrep after: only hb.sh 84230.

