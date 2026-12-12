VERDICT: GO WITH NOTES — head e87103bedca836c86cdde01270a19e0cfeabe861
Two seats made this check. The first worked 2026-12-12 16:02:44 to 16:43:44 AEDT and ended with its terminal session; the second took over at QO1's build, under ADDENDUM-1, at 17:19:08. The second seat laid every scratch tree it used against fresh archives, read every result below from its log, and ran again the one build that had been cut. Work by the clock: 41 minutes, then from 17:19:08 to 18:01:28, of which 15 minutes were waits for the load.

Second independent check of lane APP-NOTES: the round `git diff H N3`, where `H` = 6c2db79743a91bd9483d8204f16cd0c192c45782 (the head the first check judged) and `N3` is the head above. `M` = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac, the lane's base.

## BLUF
1. Both faults the first check found open now turn a test red, each at the test and line the round added for it. The four new folder rows hold the `.claude` rule in other letters, through a link, and for the folder itself. They still let two wrong rules through: one that looks only one folder deep, and one that also refuses names that merely begin with `.claude`.
2. The whole suite is green at `N3`: 75 result lines, 186 passed, 0 failed.
3. The five rewritten sentences are the order's words. Three have a corner where they are not exact (findings against the coordinator). One older comment about the launch file is false when a function named `echo` is in the environment: a Major, not a stop.
4. Scope is clean: seven files, and no product line changed but those sentences. The lane's record holds: every run it rests on is shown by its logs, and its times are believable.
5. Merge readiness: `main` has moved to 7034b233cfd781eec5802c97550e67fd95d0bacb. The only conflict is in `BACKLOG.md` and it resolves. The app's own lock file does not match `main`, at `main` itself, so the joined tree's tests could not be run; that must be put right first in the merge-in.

## Section 0 and the arrival facts
- 16:02:50 to 16:02:52: `app-notes` = `N3`, `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb (= `MI`, not `M`). The same two at 17:19:08 (second seat) and `main` the same at 16:13:51.
- All SHAs are commits; `H`, `T`, `W` are ancestors of `N3`, the control the other way is not. `H..N3` is exactly `T`, `W`, `N3`, one parent each. The lane's last two lines are `N3` and `READY FOR QA APP-NOTES`.
- Toolchain: cargo from `Q/tools`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, fmt and clippy of the same commit. `node` v26.8.1. `/bin/sh` is `/bin/bash`.
- Second seat's arrival: one leftover of the first seat, its status loop (pid 49577), stopped by number at 17:19:30; gone at 17:19:55. Trees: every one as named, none re-made. Logs: 59 files, 42 whole, 11 data, 5 leftover reads, 1 cut (QO1's first build, run again).

## The blind part
List complete 2026-12-12 16:07:21 AEDT; AFTER-BLIND first opened 16:07:23. The whole list is in STATUS under `BLIND LIST` and in the evidence folder (`s_blind.md`); in short:

| Item | How the round could pass while wrong | What showed it |
|---|---|---|
| BL-1 | no row puts `.claude` two or more folders above the work folder | QO1 |
| BL-2 | no row says a name that only begins with `.claude` is accepted | QO2 |
| BL-3 | no row has a link NAMED `.claude` that leads to an ordinary folder | (F), row named-link: refused, as it should be |
| BL-4 | the four rows are one loop that stops at the first red | `Q/bm1p` |
| BL-5 | row e cannot tell "went through `found`" from "returned at once": the line stood before End | read only: `sv_end_restart.rs:443, 455`, `service/mod.rs:1505` |
| BL-6 | row e knows one reason why a program is not the app's: another pid | QO3 |
| BL-7 | a function named `cd` is a third exception to the README's two | (L) |
| BL-8 | "one byte above 0x7F in any value" is too wide | (L) |

- **In the AFTER-BLIND, not in my list:** the `plan.rs` departure was the order's; the uninstall modes M-b, M-d, M-f, M-g; `echo` as `exit 0`; a folder ABOVE the work folder swapped; AB-2 and AB-3 as mutants; `found`'s arm with no record is unreachable; the app's lock file against main's new dependency.
- **In my list, not in the AFTER-BLIND:** BL-2 as a mutant, BL-3, BL-5, BL-6, BL-7, BL-8; the older red control that can no longer fall to 0; the test file's table without row e.
- **In both:** BM-1, BM-3, the depth position, the suffix rows, the `echo` corner, a stranger met with no record.

## (E) The lane's record of this round
The run table, one row for each of its 62 logs (`<ls>` = the lane's STATUS; `<an3>` = its scratch folder; the times are the logs' own):

| log | `<ls>` line | born, changed | first, last `date` | commit printed | porcelain lines | exit | compiled | born after its commit, before the push | mark |
|---|---|---|---|---|---|---|---|---|---|
| a0-links | 248 | 14:48:18, 14:48:18 | 14:48:18, 14:48:18 | none | - | none | - | yes | SHOWN |
| a0-rustc | 248 | 14:48:18, 14:48:18 | 14:48:18, 14:48:18 | H | 0 | 0 | - | yes | SHOWN |
| a1 | 249 | 14:48:18, 14:48:21 | 14:48:18, 14:48:21 | H | 1 | 128 | - | yes | SHOWN |
| p0 | 250 | 14:48:56, 14:48:56 | 14:48:56, 14:48:56 | H | 0 | 0 | - | yes | SHOWN |
| item1-edit | 251 | 14:49:15, 14:49:15 | 14:49:15, 14:49:15 | H | 0 | 0 | - | yes | SHOWN |
| slot-item1 | 253 | 14:49:25, 14:49:45 | 14:49:25, 14:49:45 | none | - | none | - | NO | LOOK |
| item1-fmt | 253 | 14:49:45, 14:49:46 | 14:49:45, 14:49:46 | H | 2 | 0 | - | yes | SHOWN |
| item1-fmtcheck | 253 | 14:49:46, 14:49:52 | 14:49:46, 14:49:52 | H | 2 | 0 | - | yes | SHOWN |
| item1-clippy | 253 | 14:49:52, 14:50:51 | 14:49:52, 14:50:51 | H | 2 | 0 | worktrees/app-notes | yes | SHOWN |
| after-item1 | 253 | 14:50:51, 14:50:51 | 14:50:51, 14:50:51 | none | - | none | - | NO | LOOK |
| item1-lines | 254 | 14:51:09, 14:51:09 | 14:51:09, 14:51:09 | T | 0 | 0 | - | yes | SHOWN |
| copy-clean | 256 | 14:51:09, 14:51:11 | 14:51:09, 14:51:11 | T | 0 | 0 | - | yes | SHOWN |
| slot-root | 256 | 14:51:12, 14:51:33 | 14:51:12, 14:51:33 | none | - | none | - | yes | SHOWN |
| root | 256 | 14:51:33, 14:51:50 | 14:51:33, 14:51:50 | T/T | 0 | 0 | - | yes | SHOWN |
| root-ls | 256 | 14:51:50, 14:51:50 | 14:51:50, 14:51:50 | T | 0 | 0 | - | yes | SHOWN |
| after-root | 256 | 14:51:50, 14:51:50 | 14:51:50, 14:51:50 | none | - | none | - | yes | SHOWN |
| slot-clean | 257 | 14:51:50, 14:52:10 | 14:51:50, 14:52:10 | none | - | none | - | yes | SHOWN |
| clean | 257 | 14:52:10, 14:53:30 | 14:52:10, 14:53:30 | T/T | 0 | 0 | <an3>/mut/clean | yes | SHOWN |
| after-clean | 257 | 14:53:30, 14:53:30 | 14:53:30, 14:53:30 | none | - | none | - | yes | SHOWN |
| copy-bm1 | 261 | 14:53:43, 14:53:44 | 14:53:43, 14:53:44 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm1-before | 261 | 14:53:44, 14:53:47 | 14:53:44, 14:53:47 | T | 0 | 0 | - | yes | SHOWN |
| mutant-bm1 | 261 | 14:53:47, 14:53:47 | 14:53:47, 14:53:47 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm1-after | 261 | 14:53:47, 14:53:48 | 14:53:47, 14:53:48 | T | 0 | 0 | - | yes | SHOWN |
| diff-bm1 | 261 | 14:53:48, 14:53:48 | 14:53:48, 14:53:48 | T | 0 | 1 | - | yes | SHOWN |
| copy-ref | 284 | 15:08:39, 15:08:43 | 15:08:39, 15:08:43 | T | 0 | 0 | - | yes | SHOWN |
| trees-ref-clean | 285 | 15:08:43, 15:08:46 | 15:08:43, 15:08:46 | T | 0 | 0 | - | yes | SHOWN |
| copy-bm1b | 295 | 15:08:46, 15:08:47 | 15:08:46, 15:08:47 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm1b-before | 295 | 15:08:47, 15:08:48 | 15:08:47, 15:08:48 | T | 0 | 0 | - | yes | SHOWN |
| mutant-bm1b | 300 | 15:08:58, 15:08:58 | 15:08:58, 15:08:58 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm1b-after | 300 | 15:08:59, 15:08:59 | 15:08:59, 15:08:59 | T | 0 | 0 | - | yes | SHOWN |
| diff-bm1b | 300 | 15:08:59, 15:08:59 | 15:08:59, 15:08:59 | T | 0 | 1 | - | yes | SHOWN |
| slot-bm1b | 300 | 15:08:59, 15:09:19 | 15:08:59, 15:09:19 | none | - | none | - | yes | SHOWN |
| bm1b | 270 | 15:09:19, 15:10:26 | 15:09:19, 15:10:26 | T/T | 0 | 101 | <an3>/mut/bm1b | yes | SHOWN |
| after-bm1b | 300 | 15:10:26, 15:10:26 | 15:10:26, 15:10:26 | none | - | none | - | yes | SHOWN |
| copy-bm3 | 305 | 15:10:29, 15:10:29 | 15:10:29, 15:10:29 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm3-before | 305 | 15:10:29, 15:10:32 | 15:10:29, 15:10:32 | T | 0 | 0 | - | yes | SHOWN |
| mutant-bm3 | 312 | 15:10:39, 15:10:40 | 15:10:39, 15:10:40 | T | 0 | 0 | - | yes | SHOWN |
| trees-bm3-after | 312 | 15:10:40, 15:10:40 | 15:10:40, 15:10:40 | T | 0 | 0 | - | yes | SHOWN |
| diff-bm3 | 312 | 15:10:40, 15:10:40 | 15:10:40, 15:10:40 | T | 0 | 1 | - | yes | SHOWN |
| slot-bm3 | 312 | 15:10:40, 15:16:21 | 15:10:40, 15:16:21 | none | - | none | - | yes | SHOWN |
| bm3 | 266 | 15:16:21, 15:17:43 | 15:16:21, 15:17:43 | T/T | 0 | 101 | <an3>/mut/bm3 | yes | SHOWN |
| after-bm3 | 312 | 15:17:43, 15:17:43 | 15:17:43, 15:17:43 | none | - | none | - | yes | SHOWN |
| item3-edit | 318 | 15:17:56, 15:17:57 | 15:17:56, 15:17:57 | T | 0 | 0 | - | yes | SHOWN |
| item3-fmtcheck | 318 | 15:17:57, 15:18:04 | 15:17:57, 15:18:04 | T | 4 | 0 | - | yes | SHOWN |
| item4-append | 319 | 15:18:04, 15:18:05 | 15:18:04, 15:18:05 | W | 0 | 0 | - | yes | SHOWN |
| p0-after | 320 | 15:18:05, 15:18:05 | 15:18:05, 15:18:05 | N3 | 0 | 0 | - | yes | SHOWN |
| scope | 321 | 15:18:05, 15:18:06 | 15:18:05, 15:18:06 | N3 | 0 | 0 | - | yes | SHOWN |
| closing-b-scope | 323 | 15:18:32, 15:18:32 | 15:18:32, 15:18:32 | N3 | 0 | 0 | - | yes | SHOWN |
| closing-b-pins | 323 | 15:18:32, 15:18:32 | 15:18:32, 15:18:32 | N3 | 0 | 0 | - | yes | SHOWN |
| closing-c | 324 | 15:18:32, 15:18:33 | 15:18:32, 15:18:33 | N3 | 0 | 0 | - | yes | SHOWN |
| copy-n3 | 325 | 15:18:33, 15:18:33 | 15:18:33, 15:18:33 | N3 | 0 | 0 | - | yes | SHOWN |
| slot-n3 | 325 | 15:18:33, 15:18:33 | 15:18:33, 15:18:33 | none | - | none | - | yes | SHOWN |
| slot-n3b | 327 | 15:18:51, 15:19:11 | 15:18:51, 15:19:11 | none | - | none | - | yes | SHOWN |
| n3-build | 327 | 15:19:11, 15:19:59 | 15:19:11, 15:19:59 | N3/N3 | 0 | 0 | <an3>/n3 | yes | SHOWN |
| n3-fmt | 327 | 15:19:59, 15:20:01 | 15:19:59, 15:20:01 | N3/N3 | 0 | 0 | - | yes | SHOWN |
| n3-clippy | 327 | 15:20:01, 15:20:26 | 15:20:01, 15:20:26 | N3/N3 | 0 | 0 | <an3>/n3 | yes | SHOWN |
| n3-root | 327 | 15:20:26, 15:20:36 | 15:20:26, 15:20:36 | N3/N3 | 0 | 0 | - | yes | SHOWN |
| n3-test | 327 | 15:20:36, 15:25:01 | 15:20:36, 15:25:01 | N3/N3 | 0 | 0 | <an3>/n3 | yes | SHOWN |
| after-n3b | 327 | 15:25:01, 15:25:01 | 15:25:01, 15:25:01 | none | - | none | - | yes | SHOWN |
| final-push | 345 | 15:25:20, 15:25:24 | 15:25:20, 15:25:24 | N3 | 0 | 0 | - | yes | SHOWN |
| final-readback | 345 | 15:25:24, 15:25:26 | 15:25:24, 15:25:26 | N3 | 0 | 0 | - | yes | SHOWN |
| final-upstream | 345 | 15:25:26, 15:25:26 | 15:25:26, 15:25:26 | N3 | 0 | 128 | - | yes | SHOWN |

Every log's first and last `date` lines agree with its birth and last change to within 2 seconds; every log that names a commit names the right one; every `exit=` is there. Two rows read LOOK only because my script expected `T` where the step stood before `T`.

| Run the READY rests on | Commit | Start, end | By its log | Mark |
|---|---|---|---|---|
| `clean` | `T` | 14:52:10, 14:53:30 | 9 passed, compiled its own tree | SHOWN |
| `bm1b` | `T` | 15:09:19, 15:10:26 | red at `sv_work_folder.rs:106:9` | SHOWN |
| `bm3` | `T` | 15:16:21, 15:17:43 | red at `sv_end_restart.rs:455:5` | SHOWN |
| Closing (a) | `N3` | 15:19:11, 15:25:01 | five `exit=0`; 75 lines, 186/0/0 | SHOWN |
| fmt and clippy before `T` | `H` and the two test files | 14:49:45, 14:50:51 | `exit=0` each, porcelain the two files | SHOWN |

- **ADDENDUM-4's order:** both before-prints were logged before their helper ran (bm1b 15:08:48, helper 15:08:58; bm3 15:10:32, helper 15:10:39), each with no differing path and 3 links. That each was READ first is the lane's word.
- No two of its 13 cargo runs overlap (control fired). **Its times are believable:** the whole suite 265 s there, 281 s here; `bm1b` 67 s for one test file's build and run.
- Three times in its STATUS stand in no log as a `date` line: 14:52:49 (line 268, a file's own date), 14:54:21 (line 274), 15:11:00 (line 310). A Note. Line 280's, 15:08:32, is the heading time ADDENDUM-4 asked for.
- None of these runs is evidence here: each step was run again by this check at `N3`.

## (D) Scope
16:09:42 to 16:09:43, log `d_scope.log`. **Passes: every list, id, prefix and extraction as named, every control fired.**
- `H N3` is the seven paths; `H T` the two tests; `T W` the four words files; `W N3` `BACKLOG.md`.
- The only product lines changed: doc lines of `workfolder.rs` and `plan.rs`, and the one string of `UninstallError::Data`. Control: the same program over `M H` prints 531 code lines.
- 19 ids equal at `H` and `N3`; nine pinned items of `plan.rs` byte-equal; no `pub`, `unsafe`, `remove_` or process line added.
- Five of the seven files are `H`'s file with the order's blocks, byte for byte; the `BACKLOG.md` append is the order's block (2 076 bytes, blob c7477495c9be…); row e is the order's block but for fmt's layout of one assertion.

## (T1) The app's whole suite at `N3`
README block at `N3`, `apps/desktop/README.md:122-131` (lines 124-130 followed, `--offline` added), `Q/h`:

| Step | Start, end | Seconds | Exit |
|---|---|---|---|
| app build (empty target) | 16:03:37, 16:04:19 | 42 | 0 |
| root programs (empty target) | 16:04:19, 16:04:28 | 9 | 0 |
| build again, fmt, clippy `-D warnings`, root again | 16:10:06, 16:10:23 | 17 | 0 each |
| suite | 16:10:23, 16:15:04 | 281 | 0 |
| list | 16:15:04, 16:15:13 | 9 | 0 |

- **75 result lines, 186 passed, 0 failed, 0 ignored** (rule: every `test result:` line of the log). `Compiling coagent-app v0.0.1 (/private/tmp/qa2n/h/apps/desktop/src-tauri)` and `Compiling coagent-daemon v0.0.1 (/private/tmp/qa2n/h/crates/coagent-daemon)` are in the first builds' logs.
- Names: 185 at `H`, 186 at `N3`, none missing, one new, `sv_end_restart_over_a_program_not_ours`. Control fired.
- No `panicked at` line. One warning, known before this round: `unused workspace dependency `rand_core``, from the root programs' build.
- `ln_spawn_pc_console` and `pr_make_plugin_live` answer `ok` without running their body.
- `sv_end_restart` 7 of 7 ok: `sv_end_restart_of_a_held_program`, `…_over_a_program_not_ours`, `…_over_an_adoptable_program`, `…_over_nothing_or_silence`, `sv_page_adopts_a_repeat_that_became_adoptable`, `sv_start_keeps_the_not_ours_line`, `sv_unchecked_program_that_is_not_stopped`. `sv_work_folder` 2 of 2 ok: `sv_work_folder_at_the_starts`, `sv_work_folder_rule`. Row e prints `the program not ours was sent ["status"]`; the four new rows print `Some(Claude)`. Longest daemon socket path printed: 89 bytes, and 90 in the probe (the brief expected up to 93; the bound is 103).

## (M) Mutants
Each in its own unbuilt copy of `N3`, one edit by text, equal to `Q/ref` before and unlike it in that file alone after, its own empty target, the whole suite with `--no-fail-fast`.

| Mutant | Edit | Build; suite | Result (75 lines each) | Grade |
|---|---|---|---|---|
| BM-1 | the `.claude` name half out, `workfolder.rs:173` | 16:17:31; 16:17:55 to 16:22:24 | 185/1: `sv_work_folder_rule`, `sv_work_folder.rs:106:9`, `byname/.claude/w`, None / Some(Claude) | killed |
| BM-3 | the return after `found` out, `service/mod.rs:1505` | 16:22:45; 16:23:08 to 16:27:37 | 185/1: `sv_end_restart_over_a_program_not_ours`, `sv_end_restart.rs:455:5`, SessionOff / RunningOutsideUnchecked | killed |
| AB-1 | only the path as written, `checks.rs:272` | 16:27:58; 16:28:21 to 16:32:46 | 183/3: :106:9 at `bylink/w`; also `pr_refusals` (:212:22), `pr_writes_confined` (:153:5) | killed, its named row |
| AB-2 | letter case kept, `checks.rs:214` | 16:33:07; 16:33:41 to 16:38:04 | 184/2: :106:9 at `byname2/.CLAUDE/w`; also `pr_refusals` (:212:22) | killed, its named row |
| AB-3 | the last part skipped, `checks.rs:274` | 16:38:25; 16:39:14 to 16:43:37 | 185/1: :106:9 at `byname/.claude` | killed, its named row |
| QO1 (mine) | the name counts only for the folder itself or its direct parent, `workfolder.rs:173` | 17:20:52; 17:22:25 to 17:26:55 | 186/0 | survives: Note |
| QO2 (mine) | any name that begins `.claude` is refused, `checks.rs:274` | 17:27:17; 17:28:08 to 17:32:31 | 186/0 | survives: Note |
| QO3 (mine) | a program with the recorded pid is taken as the app's own with no other check, `service/mod.rs:1505` | 17:32:52; 17:33:39 to 17:38:15 | 186/0 | survives: Note |

The other reds under AB-1 and AB-2 are the add-on folder's own tests of the same function. There the folder is still refused, but for another reason (a link, a missing folder) than the `.claude` rule those tests ask for. Each was run again alone in its mutant's own tree and target (light, nothing compiled; both trees first compared with `Q/ref`: the one edited file and the six build-output paths), and each is red again at the same line:

| Run alone | Start, end | Result |
|---|---|---|
| AB-1, `pr_refusals` | 18:00:36, 18:00:49 | red at `pr_refusals.rs:212:22`, the link into `.claude`: `Link` instead of the `.claude` refusal |
| AB-1, `pr_writes_confined` | 18:00:49, 18:00:50 | red at `pr_writes_confined.rs:153:5`: `Link` |
| AB-2, `pr_refusals` | 18:00:50, 18:00:51 | red at `pr_refusals.rs:212:22`, `.CLAUDE`: `Missing` |

All three of mine were written down as "survives" before they ran. **The probes** (the file `Q/pf` ran at `N3`, byte-identical, in a copy of each mutant; built 17:38:37 to 17:57:42 behind the slot rule; `probecmp.log`):

| Copy | Run | Answers unlike `N3`'s |
|---|---|---|
| BM-1, the row probe | 17:48:13 to 17:48:18 | all four rows `None` where `N3` says `Some(Claude)`, so **each row holds BM-1 on its own**; 7 more `.claude` rows of mine too |
| QO1 | 17:48:18 to 17:48:20 | `.ClAuDe/a/b`, `.claude/a/b`, `.claude/a/b/c/d`: `None`, refused at `N3` |
| QO2 | 17:57:49 to 17:57:50 | `.claude-old/w`, `.claude.json/w`, `.claude-notes/w`: refused, accepted at `N3` |
| QO3 | 17:57:50 to 17:58:10 | the saved work folder changed between End's look and the restart's: `SessionOff` with the program held; `N3`: `RunningOutsideUnchecked`, none held |

None of the three is equivalent. `N3` answers rightly in each; what is missing is a test.

## (L) and (F) The launch file and the folder rules
Probe `Q/pf` (one added file, `zz_qa2.rs`), built 16:16:19 to 16:16:42, run 16:16:42 to 16:17:00; the launch-file rows 16:17:09 to 16:17:10 (`l_rows.log`). Every expected answer was in STATUS before. No row unlike expected; no control silent.

| Launch-file row | Exit | Words | Stand-in |
|---|---|---|---|
| base | 0 | none | ran in its folder |
| `sx`: a link at the path | 1 | the moved line | not run |
| `sx-real`: another real folder at the path | 0 | none | ran in the OTHER folder |
| nothing at the path | 1 | the shell's own `cd` message | not run |
| a folder ABOVE is now a link | 1 | the moved line | not run |
| a folder ABOVE is another real one | 0 | none | ran |
| control, the compare cut, a link | 0 | none | ran in the link's folder: fires |
| a bad name; `echo` a silent function | 1 | none | not run |
| a bad name; `echo` prints other text | 1 | that text | not run |
| a bad name; `echo` is `exit 0` | **0** | none | not run |
| the moved arm; `echo` silent, then `exit 0` | 1, then **0** | none | not run |
| `cd` a function that fails without a word | 1 | **none** | not run |
| `cd` a function that is `exit 0` | **0** | none | not run |
| `cd` a function that does nothing | 1 | the moved line | not run |

- **The locale doc**, on a copy without `LC_ALL=C `, one lone byte FF in a kept value, seven places in the shell's list: names listed before it are removed; names after it stay, the three in capitals excepted; `claudecode` in small letters after it stays. A valid two-byte letter in UTF-8, and byte E9 in an 8-bit locale, stop nothing. The file as emitted removed every planted name each time. The name whose OWN value holds the byte is removed here; the doc does not speak of it (a Note only).
- **The folder rule:** 26 rows, all as expected. `.claude-old`, `x.claude`, `.claude.json`, `.claude-notes` accepted; `.ClAuDe/a/b`, `.Claude/w`, four folders deep, the data disk's spelling, a link named `.claude`, and no `HOME` at all: refused as `Claude`. A project that holds a `.claude` is accepted.
- **A stranger met with no record on disk:** `RunningOutsideUnchecked`, nothing held, nothing started, only `status` sent.

## (W) The words
"The order's words" = equal to ADDENDUM-3's block byte for byte (by program). Nothing in the round's files is the lane's own wording but the three commit messages, and those are the order's too.

| # | Where | Sentence | Mode by mode | Judged |
|---|---|---|---|---|
| W1 | `workfolder.rs:24-28` | a swap is caught "when the folder's real path is no longer the saved one; another real folder put at the same path passes" | link at the path: `plan.rs:274-280`, refused (run); another real folder: passes (run); a link above: refused (run); nothing there: `cd` fails, exit 1 (run); after the compare: no line looks again (read) | true |
| W2 | `uninstall.rs:86` | "If COAGENT_APP_DATA_DIR names a data folder elsewhere, the folder kept is instead the one that holds that data folder" | unset, or under the usual parent: the usual folder (`client.rs:321-327`, run); elsewhere: that folder's parent (`daemon.rs:47-51`, run); the same folder by a link, other letters or `..`: refused by text at `uninstall.rs:182` though it is not elsewhere (run); `a/data`: the folder `a`, true and no help; `data` alone or `/`: no service, never reached (run); another `home` passed by a caller, and Windows: unverified | true where "elsewhere" is; silent on the same folder written another way |
| W3 | `plan.rs:214-217` | the names listed after the byte stay, the three in capitals excepted | `plan.rs:224`: before, after, capitals, small letters (run, seven places) | true |
| W3b | the same | "one byte above 0x7F in any value would stop the list" | lone byte in UTF-8: yes; a valid letter: no; an 8-bit locale: no (run) | **wider than the runs** |
| W4 | `README.md:81` | "any folder named `.claude`, in any letter case, and any folder inside one" | itself, inside at depth 1 to 4, letter case, through a link, a link so named: `checks.rs:274`, `workfolder.rs:173` (run) | true |
| W5 | `README.md:81` | "also compared by what they are on the disk, so the same folder written in another letter case, or reached through a link in a folder above it, is refused as well" | home, CoAgent's folder, `CLAUDE_CONFIG_DIR`, each both ways: `workfolder.rs:147-175` (run) | true |
| W6 | `README.md:87` | "Each refusal is one line …, with two exceptions" | folder gone, `echo` function: as said (run); **a function named `cd`: no words at all, a third exception** (run); a shell that takes no functions: not this Mac, unverified | **not complete** |
| W7 | `README.md:87` | an `echo` function "prints what it likes in that line's place, or nothing" | silent, other text (run); it can also end the file with exit 0 (run) | true; narrower than the runs |
| W8 | `sv_work_folder.rs:76-78` | refused "by its name … not by what it is" | BM-1 makes all four `None` (run) | true |
| W9 | `sv_end_restart.rs:389-391` | the front's doc | `:395-426` (read) | true |
| W10 | `sv_end_restart.rs:430-435` | nothing started, the line stands, the look reaches that program; the mutant turns e red | run at `N3`; BM-3 gives `SessionOff` (run) | true |
| W11 | `BACKLOG.md` (1) | the record is compared, not the program; a failed write is only logged | `service/mod.rs:920-922` (read) | true |
| W12 | (2) | legs no row reaches | the first check's reading; not looked for again | unverified here |
| W13 | (3) | the shell's own order | my rows list `anthropic_x` before `AAA_COAGENT_BYTES` and `ANTHROPIC_UP` after (run) | true |
| W14 | (4) to (10) | as listed there | `workfolder.rs:13-16`; `mod.rs:722, 754`; `workfolder.rs:36-48, 138-179`; `launch/mod.rs:377-381`; `uninstall.rs:18-19, 227, 237`; `state.rs:78`; `mod.rs:1366, 1388, 1835` (read; (3) to (10) laid against the code a second time after the order was read again) | true |
| W15 | the three messages | what each commit holds | (D) | true |

Universal words in the added lines: `only` (README:81) and `every` (README:87) are `H`'s own and true; "Nothing is started" is row e's and true; "No row reaches" is W12.

**Older sentences the round did not touch:**
- `plan.rs:219-221`, "for either the file prints one line and exits 1 before `exec`": false with a function named `echo` (no line; with `exit 0` also exit 0). "Before `exec`" held in every row. **Major**, below.
- `plan.rs:204-205`, "What the launch file prints when …": the same corner; counted with it.
- `README.md:91`, `plan.rs:246-250`, `launch/words.rs:25-27`: true. `workfolder.rs:16` and `state.rs:78`: already in `BACKLOG.md`.

## (G) Merge readiness
- 16:13:51: `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb; the same at 17:19:08. Merge base `M`. `main` brings 9 paths; only `BACKLOG.md` is shared.
- Trial join in a scratch repository (three tree ids equal to their sources): one conflict, `BACKLOG.md`, one hunk, 30 lines / 0 / 27. Resolved by program, main's lines first: every proof true, every control fails a proof; the result is main's bytes followed by the lane's append (473 674 bytes). The second seat proved the joined tree again.
- The lock step, `cargo metadata --locked --offline` on the app workspace: `N3` exit 0 (control, 17:27:18); **`main` alone exit 101** (17:27:36); the joined tree exit 101 (17:27:36): `error: cannot update the lock file … apps/desktop/Cargo.lock because --locked was passed to prevent this`. `main` made `coagent-scanner` a dependency of `coagent-daemon`, and `apps/desktop/Cargo.lock` at `main` does not name it. **A Note: `main`'s own fault, not the lane's.**
- So, as the brief orders, the joined tree's build and suite were not run.

## (N) Names
16:13:24. 69 needles in 150 forms over the 106 added lines and the three messages: 0 hits, 0 id or credential shapes. 3 mail addresses, each the tool's trailer (listed, not a finding). Text, binary and shape controls fired. 16 folder names were left out as common words, this project's own names, numbered folders or names under four letters (listed in STATUS).

## The first check's findings

| # | Finding | What ADDENDUM-3 asked | What my runs show | State |
|---|---|---|---|---|
| 1 | N4, `workfolder.rs:24-25` claims too much | the words, Item 3 (w1) | W1: true in every mode run | CLOSED |
| 2 | N2, the `.claude` name rule has no test | four rows, Item 1 | BM-1 red at the new row; AB-1 to AB-3 each red at another of the four | CLOSED |
| 3 | N2, End's restart over a program not the app's has no test | row e, Item 1 | BM-3 red at row e's line | CLOSED |
| 4 | Major, the uninstall's data words | a second sentence (w2) | W2 | CLOSED |
| 5 | Major, README:81 | (w4) | W4, W5: true | CLOSED |
| 6 | Major, README:87 | (w5) | W6, W7: the two named cases are true; a third exists | CLOSED as ordered; the third against the coordinator |
| 7 | Major, `plan.rs:215` | (w3) | W3 true; W3b too wide | CLOSED as ordered; W3b against the coordinator |
| - | Minor, three `remove_file` lines in tests | stand | unchanged (ids equal) | HELD AS RULED |
| - | Minor, "by the service's record" | `BACKLOG.md` (1) | in the append | OUT OF THE ROUND |
| - | the eight Notes, and words 25, 29, 39 | `BACKLOG.md` (2) to (10) | in the append, byte for byte | OUT OF THE ROUND |

## The points I was asked to weigh
- **(a) R1 to R7:** each is closed at `N3` by my runs, as the table above says.
- **(b) The three named mutants:** each is killed by a different row: the link row holds the resolved spelling, the capitals row holds letter case, the folder-itself row holds the last part. Each of the four rows also goes red under BM-1 on its own, by the row probe.
- **(c) The locale words:** the order's exception for the three names in capitals is true, and the first check's own fix words would have been false for them. The half before it is too wide.
- **(d) The `echo` corner:** false in the two modes the AFTER-BLIND named; "before `exec`" holds. Major, older than this round's base `H`.
- **(e) The uninstall modes:** true where the variable names another place. The same folder written another way is refused by text, and the words do not cover it. One expectation was wrong: `data` alone gives no service, not an empty folder name.
- **(f) The lane's record:** clean, better than its first round; nothing contradicted; three times without a log.
- **(g) The join and the lock:** the join is simple; the app's lock file is broken at `main` already and must be regenerated in the merge-in.

## Findings against the lane
No NO GO reason was found.

**Major**
1. `apps/desktop/src-tauri/src/launch/plan.rs:219-221`, `MAC_REMOVE`'s doc: "for either the file prints one line and exits 1 before `exec`". With a function named `echo` in the environment no line is printed, and if that function is `exit 0` the file exits 0. Claude Code is not started in either case. Older than `H`; not a stop, and the landing does not wait on it (RULED 5).
   - Reproduction: `/usr/bin/python3 -I -B /private/tmp/qa2n/prog/lfrun.py` (the rows `name, echo silent` and `name, echo exit 0`).
   - Fix in words: "for either the file refuses before `exec`, with one line unless a function named `echo` is in the environment".
   - BACKLOG line: `- [ ] desktop app: plan.rs MAC_REMOVE's doc says a refused name prints one line and exits 1; a function named echo in the environment takes the line away and can make the exit 0 (Where: apps/desktop/src-tauri/src/launch/plan.rs:219-221, and MAC_MOVED_LINE's doc at :204-205; Discovered: 2026-12-12, the second check of lane APP-NOTES)`

**Minor:** none.

**Notes**
- No test holds the `.claude` rule two or more folders deep (QO1). Input: a work folder `<x>/.claude/a/b`. Fix: one more row in `sv_work_folder_rule`, expected `Claude`.
- No test holds that a folder whose name only begins with `.claude` is accepted (QO2). Input: `<x>/.claude-notes/w`. Fix: one more row, expected `None`.
- No test holds End's restart over the app's own program when the saved settings have changed since End's look (QO3). Input: the probe `zz_end_other_settings`. Fix: one more row in `tests/sv_end_restart.rs`, expected the not-ours line and nothing held.
  These three are older code, for the next lane (RULED 3). Reproduction: `/usr/bin/python3 -B /private/tmp/qa2n/prog/probecmp.py`.
- Three times in the lane's STATUS are in no log as a `date` line: lines 268, 274 and 310.

## Findings against the coordinator
- README:87 (`RM87-NEW`): "two exceptions" leaves out a function named `cd`, which can end the window with no words at all over a folder that is there. Fix: "a function named `echo` or `cd`".
- `plan.rs:215` (`PL-NEW`): "one byte above 0x7F in any value would stop the list" is too wide. Fix: "a byte above 0x7F that is no valid letter in it can stop the list".
- `uninstall.rs:86` (`UN-NEW`): when the variable names the usual folder in another spelling, the data step refuses and the words do not say why. No product code calls the uninstall yet.
- Row e (`ER-APPEND`): `move_owner_off` has already set the not-ours line before End, so the row cannot tell a restart that went through `found` from one that returned at once. The file's own table (:7-20) got no row e, and its list of red controls (:22-23) does not name it.
- The four rows (`SW-B-NEW`) also enter the older link control (`sv_work_folder.rs:158-162`). Its text compare never knows the name rule, so they always count, and `fired > 0` can no longer fail if the older rows stop firing.
- AFTER-BLIND section 6, M-f: `data` alone gives no service; it does not give an empty folder name.
- ADDENDUM-3 line 404 asked for each row on its own by four runs; this pair used three mutants and one probe instead. They did show each of the four rows holding BM-1 on its own.
- ADDENDUM-3 line 405 cites the corner at 218-219, which is `H`'s numbering; at `N3` it is 220-221.
- ADDENDUM-3's figure for `sv_end_restart.rs` (464 lines) was before fmt; the lane's 467 lines are fmt's layout, which the order allowed.
- The pair's cargo lines were sent without having been run; they needed no correction.

## Merge readiness
Rests on `app-notes` = e87103bedca836c86cdde01270a19e0cfeabe861 and `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb, both read at 17:19:08.
- **First, for the merge-in:** regenerate `apps/desktop/Cargo.lock`. At `main` every app command with `--locked` is refused today, with or without this lane.
- Then the `BACKLOG.md` resolution, main's lines first, with its proofs.
- Then the app suite whole on the joined tree: `main` changes `crates/coagent-daemon`, whose program the app's tests run.
- **LANDING CONDITION, unchanged:** the owner's ONE real launch at the Mac after the merge-in, told first on the board that day (the first verdict, lines 516-518). This check did no part of it.

## For the owner, in plain words
What this round changed for you:
- Nothing in how the app behaves. Two protections that already worked now have tests that go red if someone breaks them: CoAgent refusing a work folder that is, or is inside, a folder named `.claude`; and CoAgent telling you that an unknown program is running, instead of saying the session is simply off.
- Five sentences in the notes and messages now say what really happens, including the limits.

What is still not protected:
- If someone puts a different real folder at exactly the same place between the check and the start, it is not noticed. The notes now say so.
- If your Mac's shell has been given its own versions of two basic commands, the start window can refuse without saying why. Claude Code is still not started in that case.

What nobody has seen yet:
- The real window, the menu-bar icon, any question box, the real Trash, and anything on a Windows PC.
- Your one real launch at the Mac is still to come, after this work is joined with the rest.

## What was NOT checked
- The owner's real launch; the window; the tray; any dialog; the real Trash; Windows (read only); licences.
- `ln_spawn_pc_console` and `pr_make_plugin_live` (their variables are never set here).
- The uninstall words when a caller passes another `home`, and on Windows.
- `BACKLOG.md` item (2) was not looked for again.
- The joined tree's build and tests: the app's lock file is refused at `main` alone.
- Anything landing on `main` after 17:19:08.
- Cut under RULED 1: nothing.

## Voids, stops and slips
- **Void:** `m_o1_build.log`, QO1's first build, cut when the terminal session ended (16:43:58, no `exit=`). Run again into a new target. No STOP was raised by either seat.
- First seat: two pairs of load reads stood 17 s and 9 s apart, not 20 (before the blind build and before (T1)), with loads of 2.96 to 4.25; its context was compacted just before the AFTER-BLIND was opened, and it read the brief again only after that file.
- Second seat:
  - **After its context was compacted it wrote STATUS (from QO1's result on) and a first text of this verdict BEFORE reading again what the brief's L202 names.** It then read all of it whole and corrected this text. That reading showed one step missing: the reds under AB-1 and AB-2 that their rows do not name had not been run again alone; they now are, with the same result. No grade changed.
  - The lock step of (G), light, ran at 17:27:18 to 17:27:37, while QO2's build was going: against "one run at a time".
  - It used `cd` twice, against "never `cd`": once to read, once into the evidence folder to check the manifest. It wrote some files by shell heredoc, against section 3.
  - One script failed on a syntax error (`e_lane2.log`) and ran again under a new log name.
  - After QO3's probe one `coagentd` of the probe's own was listed at 17:58:10; the probe had just sent it its stop, and the next listing showed nothing.

## Evidence, and what `Q` holds
- `gate_app_notes_2_tests/`: 145 files and `MANIFEST.sha256`: the logs, the tables and the programs (`s_*`) of both seats. Over 5 MB: none.
- Stored as `.hex`, with the sha256 of the raw bytes in `hex_sha256.txt`: `arrival.log` (user or host name); `g_conflicted_BACKLOG.hex` (git conflict markers). The two planted controls of (N) stay in `Q/plant`.
- `Q` = `/private/tmp/qa2n`, 17G. A restart empties it. The evidence folder keeps the logs; the trees, targets and scratch folders would have to be made again, so (T1), (M), (L), (F) and the lock step would need a re-run to be seen again.
- Targets in `Q` (`du -sh`): `th` 1.4G, `thr` 313M, `tm1` `tm3` `ta1` `ta2` `ta3` `to1r` `to2` `to3` 1.2G each, `tbm1p` `tp1` `tp2` `tp3` `tpf` 1.0G each, `to1` 292M (the cut build, used by nothing).
