STATE: DONE Sat 12 Dec 2026 16:05:27 AEDT

# DAEMON-LEFTOVERS ADDENDUM-7 drafter notes

## Section 0
- ls-remote on R (`git -C '<R>' ls-remote origin refs/heads/main refs/heads/daemon-leftovers`), `date` before and after: Sat 12 Dec 2026 15:52:19 / 15:52:22 AEDT:
  `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3 refs/heads/daemon-leftovers`
  `7034b233cfd781eec5802c97550e67fd95d0bacb refs/heads/main`
  Both equal Friday's. No STOP.
- `git merge-base 58ef160f 7034b233` (on R, read verb) = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`: the verdict's BASE confirmed. `merge-base --is-ancestor 1d4f136d 7034b233` exit 0. Lane log: 58ef160 (BACKLOG) <- f20ad9b (tests) <- 78e12ef (merge of cf0e2be and 1d4f136d).
- Listing of B for `DAEMON-LEFTOVERS` (15:52): brief, brief_DRAFT, brief_READ-ONCE, second-reader_findings, ADDENDUM-1 machine-slept-notice, -2 answer-Q3, -3 answer-Q10, -4 answer-Q12 (all 12-11), -5 answer-Q12-again, -6 fix-round-after-no-go (12-12), plus QA files. Highest issued: 6. No file of number 7 before mine.
- /private/tmp: no name beginning `dl7d` before (grep printed nothing).
- **Clone REFUSED**: `git clone git@github.com:kamilkreiser/coagent.git /private/tmp/dl7d` → `git@github.com: Permission denied (publickey).` Recorded; not worked round (no other clone route tried). Fallback: read verbs on R only (`ls-remote`, `merge-base`, `cat-file`, `rev-parse`, `diff --name-only`, `diff`, `log`, `archive`), R held all three commits (`cat-file -t` → commit, 15:52:33).
- My folder `/private/tmp/dl7d` (left in place): `h/` = `git archive 58ef160f`, `m/` = `git archive 7034b233`, `b/` = the 4 shared files of `git archive 1d4f136d`, `mf/` = `git merge-file` results, `sim/` = a scratch git repository of MY OWN (`git init`, three commits built from the 4 shared files of base/lane/main) in which I ran the order's merge-in command literals, `simmerge/` its copies, `app/` the n-3 change on a copy, `y1test/` the Y-1 helper on a copy, `anchors.py`, `rows.py`. Nothing was written to R or to the worktree.
- Lane STATUS read (read-only): scratch `<dl6>` = `/private/tmp/dl6-3019ce` (STATUS:393); last lines = `58ef160f…` then `READY FOR QA DAEMON-LEFTOVERS`. STOP labels used up to Q16 (grep of `Q1[7-9]|Q2[0-9]` in STATUS, brief, ADDENDUM-6: 0, 0, 0; control `Q16` in ADDENDUM-6: 4). `ls /private/tmp/dl6-3019ce` (16:04): no `r7` (it holds `merge`, `logs`, `mut`, `target`, `tools`, …).

## DONE SO FAR
- Read whole: verdict V (342 lines), ADDENDUM-6 (381 lines), the brief's sections 3-9 and W-10, check brief -2 (RULED 5, 6, 9 and (R1), (A), (G) parts), evidence `y1.applied.diff`, `P/tick.py`, `A/landing.diff`, `A/app_landing.log`.
- DRAFT written (all R1-R9 applied); every figure re-made below.

## STILL TO DO
- (nothing but the second reader's pass)

## Friday's rulings laid against the lane brief (owned files, append rules, red-script rows)
| ruling | file / test / row touched | owned? | in the order |
|---|---|---|---|
| R1 | `crates/coagent-daemon/tests/dl_saved_port.rs` (a new test appended) | GRANTED by the brief ("new crates/coagent-daemon/tests/dl_*.rs": the lane made this file) | Item 1 |
| R1 | `BACKLOG.md` (resolution entry appended) | GRANTED (append only) | Item 4 (a) |
| R1 | Y-1 in `engine.rs` | scratch copy only, never committed | Item 1 (p2) |
| R1 | `tests/common/**`, `rr_support` | FORBIDDEN / untouched (the input needs no edit there: `--coagent` given last wins) | untouched |
| R2 | `tests/dl_orphan.rs` doc of dl1 exited-relay test | GRANTED (lane's dl_ file) | Item 2 (a) |
| R2 | `relay_child.rs` | untouched (words only) | - |
| R2 | `BACKLOG.md` entry | GRANTED append | Item 4 (b) |
| R3 | `dl_saved_port.rs` doc of dl7 tries_once | GRANTED | Item 3 (a) |
| R3 | `engine.rs:292-293` `Sess` field doc | GRANTED by my reading: OWNED gives engine.rs "Items 3 to 7, 9 and 11, only the functions W-10 names"; W-10 names "the `Sess` struct" (for Items 5 and 11) and the flag is Item 9's. Least sure: see QUESTIONS Q-A | Item 3 (b) |
| R4 | `dl_saved_port.rs` doc of window test | GRANTED | Item 4 (a) test doc |
| R4 | `BACKLOG.md` entry (b)'s sentence | NOT editable in place (append only): CHANGED to an appended "Words corrected" entry that replaces the sentence by reference | Item 4 (c) |
| R4 | landing sentences (ii), (iii) | coordinator's text | FOR THE LANDING |
| R5 | `BACKLOG.md` entry | GRANTED append | Item 4 (d) |
| R5 | `scripts/red-controls-daemon.sh`, `build.rs` | untouched in Items 1-5 (no row) | Item 5 |
| R6 | merge commit: `BACKLOG.md`, `scripts/red-controls-daemon.sh` conflict resolution keeping both sides | the brief: "Shared, append-only, both sides kept at a merge"; GRANTED | Item 6 |
| R6 | any other conflicted file | STOP Q19 | Item 6 C2 |
| R6 | daemon suite, RED_ONLY subset (26 rows) | runs only | Item 6 B4 |
| R7 | `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs` | FORBIDDEN by the brief (`apps/**`); **GRANTED BY THE ORDER by name, for the comment line and the one assertion only, this round, after the merge-in** | Item 7 |
| R8 | order of work, READY form, third check | - | throughout; Final |
| R9 | pgrep/pkill patterns, scratch, build output | - | header paragraph; `<r7>` under `<dl6>`; target unchanged |

Files the order grants beyond the lane's owned list: ONE, `apps/desktop/src-tauri/tests/as_ipc_against_a_real_daemon.rs` (R7). (The `Sess` doc of R3 I judged owned, not granted.)

## Figures in the order, re-made (output beside each)
- `engine.rs:3450` on_tick call, `:3502` on_relay_exited call, `:1058` restore call (`grep -n -F 'ensure_own_relay('` at H: 1058 true, 1071 fn, 3450 false, 3502 false).
- `:1069` "keep their single" doc line; `:293` field doc (`grep -n`); `:292-293` the two-line anchor A4 count 1.
- `:3061` `s.relay_identity_changed = false;`, `:3087` `= changed;` (grep -n -F relay_identity_changed: 125, 293, 294, 1053, 1514, 1584, 3061, 3086, 3087).
- `:1091`/`:1092` retry consts, `:1099` failed_at, `:1101` sleep, `:1102` break test, `:1105` spawn retry, `:1113` port-0 fallback (grep -n -F).
- `:572` tick interval 100 ms; `:1165` relay_start_failed; `:1279` own_relay_wanted; `:1665` "retry_in_s" (grep -n).
- `relay_child.rs`: `:433` decision, `:437` `if relay_stopped {` (kill), `:440` `if killed {`, `:444` second `if relay_stopped {` (wait), `:453` suffix, `:490` kill_pid, `:502` pid_alive, `:517` wait_pid_gone, `:189-195` identity_survives (StartFailed → true at :193), RespawnClock doc `:219`, `remaining` `:270`, next item `:275`.
- `tests/dl_orphan.rs:172` `fn dl1_stuck_guard_with_an_exited_relay…`.
- `tests/common/mod.rs`: bin :46, signal :76, `pub struct Run` :101, `Run::new` :126, start's `--coagent` then `.args(&d.extra_args)` :204-207; `src/main.rs:174` `"--coagent" => coagent = Some(PathBuf::from(v)),`.
- `tests/rr_support/mod.rs`: status_of :29, relay_pid :50, guard_pid :57, wait_new_relay :71.
- `dl_saved_port.rs:16` `use std::time::{Duration, Instant};` (count 1).
- Anchors (anchors.py over archive of H, `str.count`; control: doubled anchor → 2): A1 1 (and the file ends with it: True); A5 1; A3 1; A2 1; A4 1; Y-1 old side 1; `self.ensure_own_relay(false).await;` 2; `(true)` 1; BACKLOG "None is plantable or measurable as a test today." 1; BACKLOG (g) title line 1; BACKLOG (b) title line 1.
- Y-1 helper on a copy of H's engine.rs: old before 1, new before 0; after: old 0, new 1; `(false)` 1, `(true)` 2; `diff -u` hunk `@@ -3447,7 +3447,7 @@` = y1.applied.diff's; second application refused (control).
- Path lists: `git diff --name-only M H` 14 paths; `M MG` 9 paths; `comm -12` = BACKLOG.md, build.rs, docs/DAEMON.md, scripts/red-controls-daemon.sh.
- `git merge-file` (three archives): BACKLOG conflicts 1, build.rs 0, DAEMON.md 0, red script 1. In `sim/` with `git merge --no-ff -m "<B1 text>" mainsim`: `CONFLICT (content)` in BACKLOG.md and scripts/red-controls-daemon.sh; `diff --name-only --diff-filter=U` printed exactly those two; `ls-files -u` stages 1/2/3 for both (red script mode 100755).
- Marker grep on the conflicted copies: 3 and 3; after resolution 0 and 0.
- BACKLOG sizes: base(M) 462494, H 483041, MG 468523 (`cat-file -s` on R: 468523); M prefix of H True and of MG True; control (first byte flipped) False. Concat MG + H[462494:] = 489070 bytes, 2597 lines, blob af9c17c2fbd2440eba30c38bcd65adfa6ce22f54; `git merge-file --union` gives the same bytes (cmp silent). In sim: the order's `{ show MG; show HEAD | tail -c +462495; }` gave 489070 / af9c17c2; `head -c 468523 | cmp - BACKLOG.main` silent; `tail -c +468524 | cmp - BACKLOG.lane_added` silent; lane_added 20547 bytes; control in the order's exact form (`show <lane commit>:BACKLOG.md > BACKLOG.lane`; `head -c 468523 | cmp - BACKLOG.lane`) printed `differ: char 462501, line 2447` (fires).
- Tap-gate check: the 18 names the seat writes in `/private/tmp/dl7d/names_check.txt` plus one planted name; `grep -c -i -E 'merge|push|start|deploy|continue|resume|archive|begin|proceed'` = 1, the planted one only.
- DRAFT size: `wc -l -c` = 223 lines, 42059 bytes.
- M's BACKLOG blob 21cb1bdd56ae01d013f84f0791dc0f5afa3e0d45 = `rev-parse 1d4f136d:BACKLOG.md` (helper control).
- Red script: rows (lines `^  "COAGENT_RED`) base 217, H 228, MG 226, union 237; union file 387 lines 40019 bytes blob 311c5513614a0ca388b0e8ab4fbe479eb6d1d585 (same in sim via the order's `:1:/:2:/:3:` + `merge-file --union -p red.main red.base red.lane`); mode kept `-rwxr-xr-x`; `diff MG union` = `328a329,346` (18 lines) only. H's red-script blob c00b7d52… = sim stage 2.
- Auto-merged blobs: build.rs 57245028b76a3e399adb2e57269aa17c2c22730d, DAEMON.md d30c9b835966de3a5ee2a41e9038561de058160f (merge-file and git's own merge in sim equal).
- Sim merge commit: `log -1 --format='%H %P%n%B'` printed both parents and the B1 text; `diff --name-only mainsim HEAD` printed the 4 lane paths (sim holds only 4 files).
- RED_ONLY regex (rows.py, Python `re.search` on the name field): merged script 26 rows selected (9 COAGENT_RED_SW), H 17 (= the verdict's 17).
- Tests main added: `git diff M MG -- crates/coagent-daemon | grep -c -E '^\+\s*#\[(tokio::)?test'` = 17; removed 0. Suite expectation 431 = 413 [CP] + 1 + 17 [DR].
- App test: blob at MG and H 3efa1b0b96327beaf147f7eeaec556669ea9d9c4 (both); `apps` tree c7c8b601… at M, MG, H; line 220 and 226 equal to the quoted bytes (Python, True/True); counts of old texts 1/1; after the change blob 5db54b6e969bd338ba761426b40bc6164c4684a4; my hunk from `@@` on equals landing.diff's from `@@` on (Python list compare: True, 20 lines each); `.gitignore` in src-tauri holds `/gen/`; README lines 96-117 hold the run form; COAGENT_TEST_SCRATCH limit 32 (README :100); `/private/tmp/dl6-3019ce/r7/it` = 29 bytes (counted by hand: 13+10+3+3).
- Relay binds before printing its banner: `relay_cmd.rs:179-189` at H (Relay::start then print_banner).

## Figures marked [CP] (copied, not re-made) in the order
- Y-1 holds 3.069 / 3.089 s, H 0.012 s; second variant 3.201 / 3.251 s; Y-2 green 18 of 18; daemon suite 413 passed at H; "400 and more reads" (first verdict, in Item 4 (c)'s text). All from the verdict; no run of mine.

## Commands of the order run by me (where, result)
- ls-remote, merge-base, cat-file -t/-s, rev-parse, diff --name-only: on R (read verbs), results above.
- `git merge --no-ff -m … <main>`, `diff --name-only --diff-filter=U`, `show :1:/:2:/:3:`, `merge-file --union -p`, `{ show; show | tail -c +462495; } >`, `head -c | cmp`, `tail -c | cmp`, `hash-object`, `add`, `commit -m`, `log -1 --format`: in my sim repository (refs named `mainsim`, `HEAD` in place of the SHAs); all as expected.
- anchor counts, Y-1 helper, rows regex count, app change by text: Python on archive copies.
- **Not run**: every cargo line (fmt, clippy, build, test, the red script, the app test) — "copied, not run" / unrun; `git push`; `fetch`; `status --porcelain` (forbidden to me on R and its worktree); `git diff --name-only N1 HEAD`/`X7 N` (need the seat's commits).
- No `rev-parse` or `diff` in the order names no ref; no pathspec matching nothing (checked: every path exists at H or MG); greps paired with controls (marker grep 3 → 0; rows 237 with base/H/MG counts).

## Outcome table (every cell, one sentence of the order)
In the order under "Outcomes, one sentence each" (17 rows), plus S1-S5 in Item 6 B4 and T1-T3 in Item 7 D3. Cells: (p1) green / red; (p2) red at status / red elsewhere / green / void build; B1 conflict in the two / elsewhere / none-or-one; B2-B3 figures unlike; B4 S1 suite and rows as named / S2 suite red / S3 F-F not red / S4 other row not red / S5 final clean run red; D1 bytes equal / differ; D3 green / red / no build.

## Tap-gate words in file names
Names the seat writes: `<r7>` = `r7`, `logs`, `mg`, `y1`, `ty1`, `tapp`, `it`; files `BACKLOG.conflicted`, `red.conflicted`, `BACKLOG.main`, `BACKLOG.lane_added`, `BACKLOG.lane`, `red.base`, `red.lane`, `red.main`, `y1.log`, `red_subset.log`, `app_n3.log`. None holds merge, push, start, deploy, continue, resume, archive, begin, proceed. (I deliberately did NOT reuse the seat's existing `<dl6>/merge` folder name.) Prose and commands do use such words (allowed).

## Owner decisions left out
The verdict's "For the owner": what an ended link should say after an unproven `end`, and whether a new pairing is refused while an ended session is kept: left out; the order says so under "Left out on purpose" and in FOR THE LANDING.

## Changes I made to Friday's rulings (and why)
- R4: BACKLOG (b)'s sentence cannot be "replaced" in place (the brief: BACKLOG append only). The order appends a "Words corrected" entry that quotes the old sentence and gives the replacement.
- R1: the variant: I named "copy put back before the first retry is due" (Y-1 PASSES it), and widened the sketch with `tries >= 2` (a fixture assertion AFTER the status assertion, so Y-1 still goes red on the status line) so the input cannot degrade into it. I also name a second variant (copy back while the port is held; Y-1 fails it; a narrower busy-port-only change would pass the test) and record it in the R1 BACKLOG entry instead of widening (keeps the test one input, as R1 orders).
- R1 test name avoids "tries once" (R3's lesson: the test does not count tries).
- R5's BACKLOG entry covers five tests (the four of round one plus R1's), as Friday wrote.
- R6: the order adds fmt and clippy on the merged tree (ADDENDUM-6 Closing (b)'s rules), since the merged tree brings SCANNER-WIRE's code; the F-F row not RED is a report, not a STOP (S3).
- R7: the order checks the file's whole blob (3efa1b0b…) as well as the two lines, and gives the expected new blob.
- New STOP labels Q17-Q21.

## R4 sentences, every mode laid against code
(a) Window test doc. Mode: the window W (`engine.rs:1092`) with tries 250 ms apart (`:1091`, `:1101`) plus each failed start's own time (`:1105`; a failed start ends when the relay exits, `relay_cmd.rs:179-187` binds first); the loop stops starting tries once `failed_at.elapsed() > W` (`:1102`); the listener is dropped 3.75 s after the guard's line (`dl_saved_port.rs:173-181`). (i) W ≤ about 3.75 s: no try binds after the drop → green (passes). (ii) W > 3.75 s by more than one spacing: a try is sure to start after the drop → binds the saved port → red at the assert_ne. (iii) W just over 3.75 s: red only if a try falls in the gap (not sure). (iv) A try that STARTS before the drop but BINDS after it also takes the port (the relay binds at its start) — this is why the sentence says "binds", not "starts". Cut: no mode without a line read. Not in the sentence (at-head risk, verdict BL-4): at W = 3 s a last try whose bind comes over 0.75 s late would make the test red while the code is right.
(b) BACKLOG (b) sentence. (1) no wait after the guard's death: `relay_child.rs:444-446` (`wait_pid_gone` after the kill) — no input moved an outcome; only load could bring a reply before the exit. (2) signalled at every stop: `:433-436` (`killed &&` gates the decision) — differs only at a pid reuse, which neither check planted. (3) latch on connected: `engine.rs:3196-3197` (`s.m.channel_proven()` sets `proven_once`) — 400+ reads, none showed it [CP]. "No test of any of the three exists": true of the round's search (BACKLOG (f)/(g) and the verdict list no such test); I did not grep every test for it — second reader please check.

## R2 sentences, walked against the code
`relay_child.rs:433-436` decides `relay_stopped` with `pid_alive(relay_pid)` before `:440-443` kills/reaps the guard; the suffix is printed iff `relay_stopped` (`:453`). The test's assertion `line.ends_with("; its relay was stopped by pid")` (`dl_orphan.rs:198-201`) reads only that. Y-2 moves `:437-439` after `:440-443`: `relay_stopped` unchanged → suffix kept → green; the signal then goes after the guard's reap, when the zombie relay has been reaped by the system → a free or reused pid.

## QUESTIONS (with my proposed answer; I did not wait)
- Q-A. Is the `Sess` field doc (`engine.rs:292-293`) inside the lane's owned scope? Proposed: YES (W-10 names the `Sess` struct; the flag is Item 9's; doc-only, S2-clean). If Friday rules NO: drop Item 3 (b) and add a BACKLOG entry "The relay_identity_changed field doc says only 'cleared by a successful attach'; a link Down of another cause clears it too (engine.rs on_link Down arm)".
- Q-B. The order's scratch for this round is `/private/tmp/dl6-3019ce/r7` (the seat's existing prefix). Proposed: yes; socket paths unchanged because `COAGENT_TOOLS` stays `/private/tmp/dl6-3019ce/tools`.
- Q-C. Union merge (`git merge-file --union`) for the red script rather than a hand rewrite. Proposed: yes; it is proven byte-exact against my expected blob in a scratch repository, and the order's proofs (blob, 237 rows, one 18-line block) catch any drift.
- Q-D. Should the seat also run the F-F series after this merge-in? Proposed: no (Friday's R6 did not ask; the order says so); the F-F row's result in the subset is reported only.
- Q-E. The `<hh:mm>` send time on line 1 is for Friday to fill.

## What I am least sure of (for the second reader)
1. Q-A (scope of the `Sess` doc).
2. The sketch's `tries` detector: it relies on `retry_in_s` rising after each failed tick try (`div_ceil` of the remaining ms; the wait doubles because StartFailed keeps the identity, `relay_child.rs:193`, so `end_relay_life` does not reset the clock). If a read at exactly 0 then the next at the new wait is missed by sampling, the count could be low; at 50 ms spacing and 1 s+ waits I judge it safe, unrun.
3. Whether `std::fs::copy` of the `coagent` binary runs on this Mac as the probe's `shutil.copy2` did (permissions copied by both; the probe ran).
4. The 431 expectation (17 `#[test]` lines in main's daemon diff may include cfg-gated ones).
5. The relay-comes-back wait (45 s) under Y-1: the next due try may fall about 24 s after the kill; inside 45 s by my arithmetic.
