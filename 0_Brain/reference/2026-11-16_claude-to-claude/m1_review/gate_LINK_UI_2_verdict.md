VERDICT: GO WITH NOTES — head 179f738ecedeea0a91f71d7fccd19ce4f01688bc
Check: QA-LINK-UI-2, the second independent check of lane LINK-UI after its fix round. The fix round is `git diff H0 H` (H0 = `113217d39a05075a82efba41a4e833835ac74500`, H = `179f738ecedeea0a91f71d7fccd19ce4f01688bc`); the lane as it will land is `git diff M H` (M = `82617aeec08413eade5180d3596ca2eebd44e22b`). Judged against `<lb>` with `<a1>`–`<a4>`, under the brief `2026-12-12_coagent_QA-LINK-UI-2_check_brief.md` and its AFTER-BLIND.
- Seat log: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_LINK_UI_2.md`. It holds every run, gate read, wait and correction, with its time.
- Evidence: `gate_link_ui_2_tests/` beside this file (`MANIFEST.sha256` last).
- Nothing of the project was edited. There was no window, no app run, no dialog and no model run. Network: the two `ls-remote` reads only.
- Time: work 03:19–04:30 AEDT. Load waits of 41 min, not counted, are listed in STATUS; work time was about 35 min against the 90 min of RULED 1. Nothing was cut.

## BLUF
1. **Every way the first check found to leak the code is now caught.** Each of these turns a lane test red on its own check:
   - the Mac's press printing the code (R-2b);
   - the code put in the window title (R-3b);
   - the three loosenings of scan (iii) (R-11a, R-11b, R-11c).

   No run of mine found the code anywhere in the product. Two holes remain in the tests:
   - a code shown in a second page element through a template string (T-1);
   - a join outcome's scan whose result is thrown away (M3).

   Both are Majors, not NO GO, because the product itself is clean.
2. **The Mac no longer says "did not complete" or offers "Make a new code" on a link that is forming or made, for any status the daemon can give.** The first check's race now reads "finishing", then "answered". One case remains, chosen by the fix order itself: if the status READ fails at or after the code's 0 s, the code ends even if the PC joined in its last seconds. That is a Minor against the order (RULED 4), not against the lane.
3. **Each new test goes red on its own property.**
   - With H0's page, the race case and the wait-past-0 s case are each red, on their own lines.
   - F-1 to F-4 are each red on their expected line.
   - (A) and (B) each report on their own.
   - The `disabled` / `DISABLED` rules and the check-words count and control all go red.
   - No `did not fire` line at H.
4. **Scope is clean (no N1).**
   - 8 paths, all inside ADDENDUM-3's Scope.
   - The 7 named files are blob-equal at H0 and H.
   - BACKLOG is append-only.
   - Every `link.js` hunk serves `<a3>` item 4.
5. **Merge readiness.**
   - Tree A: main has not moved, so tree A is H itself, green in (T).
   - Tree B (H merged with `pair-harden` `fc59c31`): the only conflict is `BACKLOG.md`, resolved by program with both `cmp` proofs. It builds, and all five test files are green.

   The merge-in after `pair-harden` lands must run the four real-daemon tests again.

## Section 0 facts (TESTED, 03:19 AEDT)
- `ls-remote` at 03:19:21:
  - `link-ui` = H
  - `main` = M
  - `pair-harden` = P (`fc59c31c648cbfaf0d3c1846ca25af8904edc860`)
- `cat-file -t` prints `commit` for all four.
- `merge-base --is-ancestor H0 H` = 0, and `merge-base M H` = M.
- `H0..H` holds 4 commits, each with one parent: `aa27664`, `f2f9da6`, `c816a20`, `179f738`. They run from 2026-12-11 22:35:36 to 2026-12-12 00:32:34 +1100. There is no merge commit.
- `<ls>`'s last two lines are H, then `READY FOR QA LINK-UI`.
- The prefix count was 0 before `mkdir`, then 1 after (its control).
- `df -g`: 195 GiB on `/private/tmp` and 14 GiB on Laptop-DEV.
- 12 CPUs; load 6.00.
- Longest socket path a test can make: 100 bytes, within the limit of 103.

## BLIND LIST, times and comparison
- The blind list is in STATUS, `## BLIND LIST`. It holds BL-1 to BL-8, plus my mutants M1 to M6.
- Blind list complete: **2026-12-12 03:24:04 AEDT**.
- AFTER-BLIND first opened: **2026-12-12 03:24:08 AEDT**.

The fix round's files, by my own command, are all OWNED. Only one product file changed (`ui/link.js`):

| path | + | − |
|---|---|---|
| `BACKLOG.md` | 20 | 0 |
| `as_ipc_against_a_real_daemon.rs` | 30 | 1 |
| `as_join_blob_not_logged.rs` | 309 | 65 |
| `as_short_code_is_inert.rs` | 400 | 1 |
| `lk_page.rs` | 219 | 3 |
| `lk_support/mod.rs` | 18 | 0 |
| `lk_support/page.js` | 16 | 3 |
| `ui/link.js` | 28 | 12 |

**In the AFTER-BLIND, not in my blind list:**
- the re-attacks of the first check's own mutants and scenario;
- F-1 to F-4;
- the plant that only (B) can see;
- S-1 (`disabled/`);
- D-1's odd-life scenario;
- R-11d;
- the order's own race as a scenario;
- the leftover scratch files;
- `pair-harden` sharing only `BACKLOG.md` with the lane.

**In my blind list, not in the AFTER-BLIND:**
- (M3) a scan's result discarded while its call count stays 11;
- (M2) the failed-read rule's `linkLast === null` branch;
- the stale error line;
- a `<fieldset disabled>` ancestor (M5) and a glued `id="x"disabled` (M4);
- the word-alone check's whole-word loosening;
- leftover processes of (iv)'s Mac `Service`;
- (M6) `same_words`' result discarded.

**(M) set (6):**
- the AFTER-BLIND's R-11d, T-1, S-1 and D-1 (T-1 is the same edit as my blind M1);
- my M2 and M3.

M4, M5 and M6 were not run, cut by the count of 6.

## (D) Scope (TESTED 03:25:41–03:25:54, 13 s): no finding (two Notes)
| check | result | control |
|---|---|---|
| 8 paths filtered by `<a3>` Scope | prints nothing | `M..H0` prints 9 |
| blob-equal at H0 and H: `index.html`, `app.js`, `wz_words.rs`, `link.rs`, `client.rs`, `commands.rs`, `lib.rs` | all equal | `link.js` reported different |
| `BACKLOG.md` H0 (434,176 B) a byte prefix of H (437,516 B) | `cmp` 0; 0 `-` lines | a flipped byte is caught (`cmp` 1, char 1001) |
| `link.js`: 10 hunks | each serves `<a3>` item 4 | — |
| `M..H`: 22 paths against `<lb>` scope + A.2 + D.2 | prints nothing | WIZARD: 19 |
| `M..H` forbidden-set form | prints only `wz_words.rs` and `app.js` | 18 |

What each `link.js` hunk serves:
- the state variables `linkExpired` and `linkLast`;
- the reset on each press;
- at 0 s: clear the code, stop the countdown, make the read;
- `if (due)`;
- the failed-read rule;
- `linkLast` "waiting" and "finishing".

Hunks `-40/+43,2` and `+81,6` are comment only (Note D-n1).

## (T) The lane's tests at H (TESTED 03:21:07–03:23:31, 144 s; second run 03:25:12–03:25:46, 34 s): no N6
- Every STEP exited 0: root, build, fmt, clippy and test.
- `Compiling coagent-app v0.0.1 (/private/tmp/ql2-179f738/h/apps/desktop/src-tauri)` appears at `t1.log:430`, `:627` and `:661`.
- Toolchain: cargo from `tools/cargo/bin`, rustc 1.100.0, node v26.8.1.
- 11 `Running` lines and 20 `test result: ok` lines: one per binary, plus 9 printed by `as_join_blob_not_logged`'s children. 0 failed, 0 ignored.
- Passed (the counting rule: the sum of "N passed" over each file's `test result:` lines):

  | file | passed |
  |---|---|
  | six_commands | 1 |
  | handler_list | 1 |
  | as_ipc | 1 |
  | as_join_blob | 13 (4 + 9 child) |
  | short_code | 2 |
  | web_view_rules | 1 |
  | lk_address | 5 |
  | lk_invite_view | 6 |
  | lk_join_words | 5 |
  | lk_page | 13 |
  | lk_words | 1 |

- Every test the fix round added or changed is ok: `lk_page_mac_race_at_0s`, `lk_page_mac_waits_past_0s`, `lk_page_mac_failed_reads`, `lk_page_mac_failed_and_expired`, `as_short_code_routes_in_link_js`, `as_short_code_is_inert`, `as_join_code_not_logged` (prints "output checks 11, file checks 10, as counted") and `as_ipc_against_a_real_daemon`.
- Controls:
  - Rule B (`control.*fired`, any case) gives 87 in all, and 38 by Rule A.
  - Per file, these equal the lane's figures (section (N)). `did not fire`: 0.
- `panicked at`: 0.
- Warnings: `rand_core` unused workspace dependency ×1, and "generated 1 warning" ×1. Both are root carry-overs, not the lane's.
- No skipped test. The 3 lines holding "not run" are the daemon's own activity-row text (`t1.log:716-718`).
- Leftover processes: none.
- No-thread-flag run of the four real-daemon files (`Q/t2.log`): as_ipc 1, as_join_blob 10 result lines, lk_invite_view 6, lk_join_words 5. All ok, exit 0.

## (F) Re-attacks (TESTED; driver `Q/f/drive.log`)
Every run followed the same steps:
- a gate of two load reads under 8;
- `cp` from `Q/mu` and `cmp` 0;
- `diff -r -x gen` showing the one hunk;
- `Compiling coagent-app` from its copy;
- `cp` back, `cmp` 0, and `diff` printing nothing on stdout.

On the `diff` result: stderr prints 4 "Directory loop detected" lines for symlinks that are the same in both trees (literal corrected, see below).

| id | start–end (s) | first red | grade |
|---|---|---|---|
| R-2b | 03:33:26–03:34:01 (35) | `as_join_blob_not_logged.rs:456:49` "(iv): secret 0 is in the child's output" | (a) closed |
| R-3b | 03:45:04–03:46:13 (69) | `as_short_code_is_inert.rs:704:5`; `(A) on link.js: ["(1) the property code read outside the Mac's field: document.title = v.code;", …]` and `(B) on link.js: ["(B) link.js names \"document.title\"", "(B) link.js names \".title=\""]`, both non-empty; lk_page 13 ok | (a) closed; no N4 |
| R-11a | 03:57:15–03:58:01 (46) | `:405:10` "CONTROL: a planted output line with the code is found" | (a) closed |
| R-11b | 04:09:03–04:09:20 (17) | `:545:5` "output checks made", left 10, right 11 | (a) closed |
| R-11c | 04:09:40–04:09:43 (3) | `:447:10` "CONTROL: (iii)'s output check finds the inviter child's planted print" | (a) closed |
| R-10a | 04:10:03–04:10:11 (8) | `as_ipc_against_a_real_daemon.rs:198:5`, left 1, right 2 | (a) closed |
| R-10b | 04:10:32–04:10:37 (5) | `:196:33` "RED CONTROL 1 (two different word lists) did not fire" | (a) closed |
| R-9b | 04:10:59–04:11:05 (6) | `as_short_code_is_inert.rs:333:15` "button code-link is disabled" | (a) closed |
| R-9c | 04:11:26–04:11:30 (4) | `:333:15` "code-entry is disabled: … DISABLED>" | (a) closed |
| R-race-2 (whole-file swap to H0's `link.js`) | 04:11:51–04:11:59 (8) | `lk_page_mac_race_at_0s` `lk_page.rs:441:5` and `lk_page_mac_waits_past_0s` `:491:5`, each `["", "The link did not complete. Make a new code."]`. The other 11 are ok, `lk_page_mac_failed_reads` included | (a) closed; each test red on its own: no N4 |
| R-race-1 (scenario, no edit) | in (P), 04:23:12–04:23:22 | `code-result` texts `['', FIN×4, ANS]`; `code-new` `hiddens` never `false`; no `cmd_end`; 1 `cmd_invite_code`. Control: FIN×5, then ANS | (a) closed |

**`failed_reads` green with H0's page:** confirmed by the run. By reading, H0 ends the code at 0 s without reading, and two of the failed-read cases expect that ending anyway. The before-0 s case is the same at H0. The rule-(3) case reaches 0 s with `linkFinishingSince` set, and H0 skips the deadline then. F-1 to F-4 below supply the proofs it lacked.

## (N) The new tests, each on its own property (TESTED and READ): no N4
- **Counts beside the lane's (Rule B per file):**

  | file | mine | lane's |
  |---|---|---|
  | as_join_blob | 5 | 5 |
  | short_code | 33 | 33 |
  | lk_page | 6 | 6 |
  | as_ipc | 1 | 1 |

  Passed: as_join_blob 13 (lane's 13, with 10 result lines), short_code 2, lk_page 13. All equal.
- **Controls, each read against the function it guards (quoted from `t1.log`):**
  - as_ipc `red control 1 (two different word lists) fired`: it calls `same_words` (`:196`), the very function of the real pair (`:192`). Yes.
  - as_join_blob, `control (planted output line, marker child)` / `(inviter child with a planted print, (iii)'s check)` / `(press child with a planted print)`: each calls `output_clean` (`:404`, `:446`, `:461`), the function of (i) to (viii). Yes.
  - as_join_blob, `control (planted file with the code)` / `(planted file with one word alone)`: each calls `files_clean` (`:408`, `:429`). Yes.
  - **The join outcomes (v) to (viii)** (closure `:470-487`) have no planted control of their own: a JOIN child runs through no control. Their call is guarded by the counts 11 and 10 (`:546`, `:550`). Whether the result is USED is guarded by nothing (M3, below).
  - short_code, `red control 13…17` (disabled on code-start, code-new, code-link, verify-start; `DISABLED` on code-entry): each runs `check(m)` (`:457`), the function of `:333`. Yes.
  - short_code, `red control A1…A6`: each runs `positive_rule` (`:746`). `B1…B8` run `route_needles` (`:765`, `:774`), and `X-3b (A)` / `(B)` run both (`:785`). Yes.
  - lk_page: the four new or changed cases carry no control of their own. Their reds are shown by R-race-2 and F-1 to F-4.
- **F-1 to F-4** (copy `Q/xu`, `ui/link.js`):

  | id | edit | start–end (s) | red | grade |
  |---|---|---|---|---|
  | F-1 | `:114` → `if (false) linkFailed();` | 04:12:19–04:12:27 (8) | `lk_page.rs:562:5` | no finding |
  | F-2 | `:114` → `if (linkExpired) linkFailed();` | 04:12:47–04:12:55 (8) | `:593:5` | no finding |
  | F-3 | `:132` → `linkLast = "waiting";` | 04:13:16–04:13:24 (8) | `:593:5` | no finding |
  | F-4 | `:114` → `if (linkLast !== "finishing") linkFailed();` | 04:13:45–04:13:52 (7) | `:546:5` `texts(&out, "code-result").contains(&"STATUS READ FAILED"…)` | no finding |

- **(A) alone, (B) alone** (N-B, `document.title = "x";` after `:70`), 04:14:12–04:14:16 (4 s):
  - `(A) on link.js: []`
  - `(B) on link.js: ["(B) link.js names \"document.title\"", "(B) link.js names \".title=\""]`
  - red at `:704:5`

  No finding.
- **The `hiddens` history** (`lk_support/page.js:47-50`): `hiddens` records only values the page SETS. The start value comes from the scenario's `hidden` list (`page.js:30`), not from `index.html`. So `!hiddens(&out,"code-new").contains(&false)` guards "the page never SHOWS code-new". It would not see a `code-new` that starts visible (for example, `index.html:81` losing `hidden`), and no harness case reads `index.html`'s attributes. Note N-n1 (by reading).

## (P) The page, by scenarios (TESTED 04:23:12–04:23:22, 10 s; 29 harness runs, all exit 0; `Q/bin/pgen.py`, `Q/bin/prun.sh`, `Q/p/summary.txt`)
Setup for every row:
- `expires_in_s` 600; the status is waiting until the switch.
- At the switch, the status read at that moment is the case.
- Then `connected` true at +10 s, where the case allows it.
- Moments: before = T+100, at = T+600 (0 s), after = T+604.

The labels below stand for these page lines:
- FIN = "The PC is finishing the link. Wait here."
- ANS = "The PC answered. Now compare the check words on both screens."
- FAIL = "The link did not complete. Make a new code."
- The stand-in's error text is "STATUS READ FAILED".

| case (status given) | producible at M? (reading, `engine.rs` at M) | before 0 s | at 0 s | after 0 s | forming/made link ends in FAIL / "Make a new code" / `cmd_end`? | grade |
|---|---|---|---|---|---|---|
| waiting (`pairing.state` "waiting") | yes (`:1491-1501`, pending invite) | no line, reading on, then ANS | the same; code and countdown cleared | the same | no | as ordered |
| not waiting, live session, not connected | yes (inviter: `self.sess = Some` `:2776` before `PendState::Done` `:2781`) | FIN ×5, then ANS | the same | the same | no | as ordered |
| connected | yes | ANS; reading stops | the same | the same | no | as ordered |
| neither (no pairing, no live session) | yes (time-out `:3291` → `fail_pairing_with`; or the session ended) | FAIL + "Make a new code"; reading stops | the same | the same | no link is forming or made | as ordered (rule 4) |
| a read that FAILS (last status waiting) | NOT ESTABLISHED (below) | "STATUS READ FAILED", reading on, then ANS | FAIL + "Make a new code"; reading stops; the later `connected` never read | the same as at 0 s | **yes, if the PC was in fact finishing** | **RULED 4: Minor against the coordinator** |
| the order's own race (waiting to T+598, read at T+600 fails, then finishing, then connected) | as the row above | — | FAIL, "Make a new code" shown; 0 reads after (with H0's page: the same) | — | yes | RULED 4 (counted once with the row above) |
| a read that fails under rule (3) after 0 s | as above | — | — | the error line, reading on | no | as ordered |
| every read fails from the press (`linkLast` null) | as above | "STATUS READ FAILED" each read | FAIL + "Make a new code" | — | (no status ever read) | as ordered (BACKLOG Note 2) |
| waiting past 0 s (to T+700) | only after a sleep (monotonic `:3291` vs `Date.now()`) | — | code empty, countdown empty | no line, no button; reading goes on | no | as ordered; Note against the coordinator (no owner sentence) |
| stale error (a read fails at T+100, then waiting) | as above | "STATUS READ FAILED" stays beside the live code (`code-left` 8:10) until another line is written | — | — | no | Note L-n4 |
| odd life (`expires_in_s` 7), then "neither" | page input only; M always answers 600 (`PAIRING_TIMEOUT` `:74`) | — | the 0 s read at T+7 → FAIL | — | no | as ordered |

- No `cmd_end` was sent in any scenario. The last step of R-race-1 clicks a hidden `code-new` and sends nothing.
- **Can a Mac `cmd_status` fail at T+600 on a real daemon?** I read the inviter's completion: `engine.rs@M:2740-2789`. It does only a channel `send().await`. I found no line that holds the engine past the client's 5 s bound. **NOT ESTABLISHED either way.** The grade stays (RULED 4).
- **What the owner sees after 0 s:** listed in "For the owner".

## (M) Mutants (TESTED; RULED 3)
| id | copy, file:line, edit | property | start–end (s) | result | grade |
|---|---|---|---|---|---|
| R-11d | `Q/xt` `as_join_blob_not_logged.rs:379` → `output_clean("(iii)", "", &secret).unwrap();` | (iii)'s output scanned | 04:14:37–04:14:41 (4) | survives: 10 result lines ok, "output checks 11" | **Note** (RULED 1, disclosed by the lane) |
| T-1 (= my blind M1) | `Q/xu` `ui/link.js` after `:70`: `` say("code-result", `${v.code}`); `` | the code only in `code-show` | 04:15:02–04:15:11 (9) | **survives**: `(A) on link.js: []`, `(B) on link.js: []`; lk_page 13, web_view_rules, lk_words all ok. Scenario `T1mut-T1`: `code-result` = the code (at H: empty) | **Major** L-M1 + coordinator C-3 |
| S-1 | `Q/xu` `ui/index.html:85` → `… spellcheck="false" disabled/>` | `code-entry` usable | 04:20:52–04:21:02 (10) | `check(&t).unwrap()` (`:333`) PASSED on the mutant. The test then panicked at `as_scan/mod.rs:74:5` "mutation of ui/index.html changed nothing", because red control 9's anchor (`:400-405`) is the text S-1 changed: **red by crash**. lk_page, web_view_rules, lk_words ok. **Survives** | **Minor** L-m1 (S-1's row) |
| D-1 | `Q/xu` `ui/link.js:93` `due = true;` → `due = due;` | the read due at 0 s is made | 04:21:23–04:21:31 (8) | survives: lk_page 13 ok. Odd-life scenario: at H the 0 s read is at T+7 (FAIL at T+7); with D-1 at T+8. **Not equivalent** (one outcome moves by 1 s, for a life M never gives) | **Minor** L-m2 |
| M2 (mine) | `Q/xu` `ui/link.js:114` → `if (linkExpired && linkLast === "waiting") linkFailed();` | failed reads with no status ever read | 04:21:52–04:22:00 (8) | survives: lk_page 13 ok. Scenario `M2mut-null-allfail`: the page shows "STATUS READ FAILED" for ever, and the code never ends (at H: FAIL at 0 s) | **Minor** L-m3 |
| M3 (mine) | `Q/xt` `as_join_blob_not_logged.rs:486` `output_clean(what, &o, secrets).unwrap();` → `let _ = output_clean(what, &o, secrets);` | outcomes (v)–(viii)' output scanned | 04:22:21–04:22:27 (6) | **survives**: 10 result lines ok, "output checks 11". A code printed by a JOIN child would pass | **Major** L-M2 + coordinator C-4 |

**Grade of T-1.** It is the drafter's mutant (AFTER-BLIND section 6) and also my own blind-list M1, written at 03:24:04, before the AFTER-BLIND was opened. I graded it under RULED 3's row for "the seat's OWN new mutants on the secret's tests while the product is clean": a Major. If the coordinator rules T-1 the drafter's alone, it falls to "any other survivor": a Minor. Either way there is no NO GO: no probe of mine finds the code on a route at H.

## (W) The words (READ)
| # | where (H) | sentence (verbatim; … marks a cut) | against the code at H | grade |
|---|---|---|---|---|
| W1 | `BACKLOG.md` (Minor 7) | "the check-words button (`verify-start`) can be pressed before any link exists … the daemon refuses it and the page shows the refusal" | true (`index.html:110`; `link.js` only unhides) | — |
| W2 | `BACKLOG.md` (Minor 8) | "an unknown pairing state word with NO session on record reads as failure on the Mac … not producible by the daemon at the lane's base" | true (`engine.rs@M:2776` before `:2781`) | — |
| W3 | `BACKLOG.md` (Minor 9) | "two PC sentences are wider than what happened … `PC_CODE_REFUSED` … `state_not_saved`" | true (`link.rs:376-383`) | — |
| W4 | `BACKLOG.md` (Notes) | "when every status read fails, the Mac's countdown still ends in "The link did not complete. Make a new code."" | true (`link.js:114`; scenario P-null-allfail) | — |
| W5 | `BACKLOG.md` (Notes) | "the code also lives in `linkJoin`'s local `code` across the `await` and in the `invoke` payload" | true (`link.js:167`, `:175`) | — |
| W6 | `lk_page.rs:13-17` (module doc) | "at 0 s the code is cleared and the countdown stops, and nothing else; the failure line and "Make a new code" come only from a status read that says no pairing and no session, or from a read that fails after 0 s while the code waited" | true (`link.js:90-96`, `:114`, `:143`) | — |
| W7 | `as_short_code_is_inert.rs:50` (module doc) | "(A) reads names, not values: a copy made by a route that names neither `code` nor `v` (none exists in `link.js` today) is outside it" | **claims more than the code**: a route that DOES name `v.code`, inside a template string's `${…}`, is outside (A) too (T-1 survived) | **Minor** L-m4 |
| W8 | `as_join_blob_not_logged.rs:23`, `:544` | "(so a dropped call is seen)" | true as worded; a call whose result is thrown away is not "dropped" (M3) | — |
| W9 | `as_ipc_against_a_real_daemon.rs:7-8` | "compared by one function (`same_words`) with a red control … and a count of its calls asserted" | true | — |
| W10 | `ui/link.js:83-85` (code comment; neither the docs nor a user carry it) | "A link the PC finishes in the code's last seconds therefore still reads as finishing, then answered." | wider: true only when the reads at and after 0 s succeed (P, the order's race) | Note L-n3 |
| — | strings `link.js` writes | the fix round added or changed none (its hunks are state, control flow and comments) | — | — |

**The owner's sentences (verbatim from H; NOT graded):**
- (i) `PC_CODE_REFUSED` (`apps/desktop/src-tauri/src/link.rs:84`, chosen at `:380`): "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one."
- (ii) The `state_not_saved` line follows this chain:
  1. `join_words` (`link.rs:382`): `Err(e) => Err(e.to_string())`
  2. `ClientError::Refused`'s `Display` (`src/client.rs:224`): `write!(f, "CoAgent's program refused this ({code})")`
  3. `failed` (`ui/app.js:9`; my early notes said `:8`, corrected by reading at H): `const failed = (e) => (typeof e === "string" ? e : "Something went wrong");`, which returns a string unchanged
  4. `link.js:178`: `say("code-result", failed(e))`

  On the PC this shows: **"CoAgent's program refused this (state_not_saved)"**. After it, `link.js:181` shows Link again.

## (G) Merge readiness (TESTED; RULED 5)
- Step 1: `ls-remote` at 03:29:08: `main` = M (MG = M); `pair-harden` = P (PG = P).
- Step 2:
  - Tree A is H: "main has not moved: tree A is `H`; its tests are (T)'s".
  - P has not landed (`--is-ancestor P M` = 1), and M is an ancestor of P, so tree B = H merged with P.
- Step 3: `M..P` has 11 paths and `M..H` has 22. They share only `BACKLOG.md`, so I expected a conflict there.
- Step 4: `Q/mg` has no remote. The tree proofs are equal:
  - `master^{tree}` `cd70427` = `M^{tree}`
  - `h^{tree}` `2254c68` = `H^{tree}`
  - `p^{tree}` `73cbfea` = `P^{tree}`

  `merge --no-ff --no-edit p` on `hp` reported: "CONFLICT (content): Merge conflict in BACKLOG.md". That was the only unmerged path.
- Step 5:
  - The result is P's file, then H's 8,519 B block.
  - P's file is a byte prefix of the result (`cmp` 0), and H's block is a byte suffix (`cmp` 0).
  - Commit `737a19a`, exported to `Q/gb`.
- Step 6, tree B (04:24:10–04:25:57, 107 s; gate {7.62…} / {7.38…}; targets `Q/tgbr` and `Q/tgb`, new):
  - The root build compiled P's crypto: `Compiling coagent-crypto v0.0.1 (/private/tmp/ql2-179f738/gb/crates/coagent-crypto)` (`gb.log:103`). STEP root 0.
  - `Compiling coagent-app v0.0.1 (/private/tmp/ql2-179f738/gb/apps/desktop/src-tauri)` (`gb.log:428`, `:438`). STEP build 0, and STEP test 0.
  - Results: as_ipc 1, as_join_blob 4 + 9 child, lk_invite_view 6, lk_join_words 5, lk_page 13. All ok, equal to (T).
- **Grade:** tree A: no finding. Tree B: a conflict in `BACKLOG.md` only, resolved with both proofs, and all builds and tests green: no finding.
- **The merge-in after P lands must run** `as_ipc_against_a_real_daemon`, `as_join_blob_not_logged`, `lk_invite_view` and `lk_join_words` again. They start a `coagentd` built on P's `coagent-crypto` and `coagent-proto`.

## (N8) Names (TESTED 03:28, under 5 s): no N8
- I scanned the added lines of `git diff H0 H` (1,040 lines starting `+` but not `+++`, 33 of them blank) and the 17 lines of commit messages.
- Needles: 14, given on the command line only.
- Result: 0 hits, and 0 code-shaped tokens (`[0-9]{1,8}(-[a-z]{1,32}){3}`).
- The planted control (one needle and one code-shaped token) fired on both.

## VOID runs and STOPs
None. No run was VOID, and no STOP was raised. Every `cmp-in` and `cmp-back` was 0, and every `diff-after` was empty.

The S-1 red is "red by crash", graded by what is left: it survives.

## Judgement of the AFTER-BLIND section 9
- **(a) The secret.** R-2b, R-3b, R-11a, R-11b and R-11c are each closed (a). Two mutants on the secret's tests survive:
  - T-1 would let the Mac's page show the code in `code-result` (a second element) with every lane test green.
  - M3 would let a code printed by a JOIN child in outcomes (v) to (viii) pass, with the call count still 11.
  - R-11d (disclosed) would let (iii)'s output be replaced by "".

  The product at H leaks nowhere any run of mine looked.
- **(b) The screen at 0 s.**
  - R-race-1 and R-race-2 are closed, and both race-type tests are red with H0's page.
  - F-1 to F-4 are each red on their own line.
  - The (P) table shows no false failure line for any status the daemon at M produces.
  - The order's own race is shown (P-order-race), and graded by RULED 4.
- **(c) The fields and buttons.**
  - R-9b and R-9c are closed.
  - S-1 survives: `disabled/` is unseen, and the test is red only by crash, on control 9's anchor.
- **(d) The counts.** All equal to the lane's (section (N)). The lane's passed count of 13 for `as_join_blob` matches my 4 + 9.
- **(e) Merge readiness.** Tree A is H: green. Tree B: one `BACKLOG.md` conflict, resolved, and green. The merge-in must run the four real-daemon tests again on P's crypto.

## Findings against the lane
No Blocker.

### Major
**L-M1: the page's routes rule cannot see the code shown through a template string.**
- Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs:553` (`positive_rule` reads `split_js`'s `bare` view, `:468`, where the inside of `` `…` `` is blanked, `${…}` included). `route_needles` (`:685`) has no needle for it. No `lk_page` case asserts that only `code-show` holds the code.
- Reproduction: in a copy of H, add `` say("code-result", `${v.code}`); `` after `ui/link.js:70`. Then run `cargo test --manifest-path <copy>/apps/desktop/Cargo.toml --locked --offline --test as_short_code_is_inert --test lk_page -- --test-threads=1 --nocapture`: all green, with `(A) on link.js: []` and `(B) on link.js: []`. Evidence: `f/T-1.log`, `p/T1mut-T1.out`.
- Fix in words:
  - In `split_js`'s `bare` view, keep the text inside `${…}` as code, so (A) reads names there. Or ban `` ` `` and `${` in `link.js`, with a red control.
  - Add a `lk_page` assertion that, after the Mac's press, no element but `code-show` has the code in any of its `texts` or `values`.

**L-M2: the join outcomes' output scan can be ignored without any test noticing.**
- Where: `apps/desktop/src-tauri/tests/as_join_blob_not_logged.rs:486`. `OUTPUT_CHECKS` (`:258`, `:263`) counts calls, not results that were used.
- Reproduction: in a copy, change `:486` to `let _ = output_clean(what, &o, secrets);`, then run `cargo test … --test as_join_blob_not_logged -- --test-threads=1 --nocapture`: all green, "output checks 11". Evidence: `f/M3.log`.
- Fix in words: one of these.
  - Count FAILURES as well as calls, and assert at the end that the only failures were the controls'.
  - Or give the outcomes closure a planted control: a JOIN child with `AS_CODE_CHILD_PLANT` run through `outcome`, which must fail.

### Minor
**L-m1: `disabled/` on a field or button is unseen, and the test fails by crash, not by check.**
- Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs:128-132` (`has_attr`) and the red control 9 anchor at `:400-405`.
- Reproduction: S-1, the `code-entry` tag at `ui/index.html:85` ending `disabled/>`. Evidence: `f/S-1.log` (`check` passes; the panic is at `as_scan/mod.rs:74:5`).
- Fix in words:
  - Strip a trailing `/` from each attribute word before comparing (`has_attr` already accepts `disabled=…`).
  - Anchor the controls on the element's `id` rather than its whole tag text.
  - Add a `disabled/` control.

**L-m2: `due = true` at 0 s is pinned only for even lives.**
- Where: `apps/desktop/ui/link.js:93`; every `lk_page` case uses 600 or 6.
- Reproduction: D-1; evidence `f/D-1.log` and `p/P-odd7-N.out` against `p/D1mut-odd7-N.out` (the 0 s read moves from T+7 to T+8).
- Fix in words: an `lk_page` case with `expires_in_s` 7 asserting a status read at T+7.

**L-m3: the failed-read rule's no-status-yet branch is unpinned.**
- Where: `apps/desktop/ui/link.js:114`, with `linkLast` null.
- Reproduction: M2 (`linkLast === "waiting"`); evidence `f/M2.log` and `p/M2mut-null-allfail.out` (the page never ends the code).
- Fix in words: an `lk_page` case where every status read fails from the press, asserting the failure line and `code-new` shown at 0 s.

**L-m4: the module doc of `as_short_code_is_inert.rs` claims more than (A) checks.**
- Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs:50` (W7).
- Reproduction: as L-M1.
- Fix in words: say that template-string interiors are outside (A), or close L-M1.

### Note
- **L-n1:** R-11d survives (`as_join_blob_not_logged.rs:379` with `""`). This is disclosed by the lane (`<ls>`, "What no control can see"). Fix as L-M2: a check that the scanned output is the child's.
- **L-n2 (RULED 7):** files left in the test scratch beside the run folder: `jc0-code`, `jc0-code.dir`, `jc0-planted`, `jc0-planted-word` (`Q/it`, `Q/it2`). Reproduction: `ls /private/tmp/ql2-179f738/it`. Fix: put them inside the run folder or quarantine them at the end.
- **L-n3:** a `link.js` comment is wider than the code (`ui/link.js:83-85`; W10).
- **L-n4:** a stale "STATUS READ FAILED" line stays beside the live code through later "waiting" reads (`ui/link.js:114` else-branch; nothing clears `code-result` on a waiting read). Reproduction: `p/P-stale-error.out`. Fix: clear the line on the next successful read. The owner's wording is untouched.
- **L-n5:** the `hiddens` history guards only values the page SETS (`tests/lk_support/page.js:30`, `:47-50`). A `code-new` visible from the start is unseen (N-n1).
- **L-n6:** two `link.js` hunks are comment only (D-n1).

## Findings against the coordinator (kept apart)
- **C-1 (Minor, RULED 4): the order's own race.**
  - `<a3>` item 4's failed-read clause ends the code when a status read fails at or after 0 s while the last status said waiting, even if the PC joined in the code's last seconds.
  - Shown by `p/P-order-race.out` (H0's page: the same).
  - Whether a Mac `cmd_status` can fail then on a real daemon is NOT ESTABLISHED (`engine.rs@M:2740-2789`).
- **C-2 (Note): a state the owner sees with no sentence.** After 0 s while a status still says waiting (after a sleep), the Mac shows no code, no countdown, no line and no button, and keeps reading (`<a3>` item 4; `p/P-wait-past.out`).
- **C-3 (with L-M1).** `<a3>` item 2 (a) asked (A) to run "with strings and comments set aside". That leaves template-string interiors unseen, and no order line asked the page test to check other elements for the code.
- **C-4 (with L-M2).** `<a3>` item 5 asked for a call count ("a DROPPED call is seen") and for the lane to name the loosenings no control sees. A result that is discarded was not named by the order or by the lane.
- **C-5 (Note): `disabled/` not named.** `<a3>` item 6 named `DISABLED` as the only other form to control; `disabled/` (S-1) was not named.
- **C-6 (Note): one item, two names.** `<a3>` numbers its items 1–7 and 10, and the lane renumbered 10 as 8.
- **C-7 (Note): needles match inside strings.** `<a3>` item 2 (b)'s needles are matched with strings kept. A future owner sentence holding "history" or "location" would turn the test red with no leak.
- **C-8: literals corrected (each once, said in STATUS):**
  - `diff -r -x gen Q/h <copy>` is not silent: 4 "Directory loop detected" lines on stderr, the same in both trees. I judged stdout and the exit status.
  - (G) step 4's `base^{tree}`: `base` is a commit message, not a ref. I used `master^{tree}`.
  - The AFTER-BLIND's S-1 expectation ("survives every lane test") holds only as "red by crash" (control 9's anchor is the text S-1 changes).
  - T-1 is both the drafter's mutant and my blind one, and RULED 3's rows do not settle which row applies (see (M)).
- **My own process faults:**
  - One `cd` in my own shell early on (only `ls`, `grep` and `sed` ran).
  - After a compaction at about 04:09 I wrote STATUS twice before re-reading the brief set. I re-read it whole at 04:26–04:28, and no grade changed.

## For the owner, in plain words
- **On the Mac at the end of the code's time.** At 0 s the code disappears and the countdown stops. Nothing else changes, and the page keeps asking the program for news every 2 s:
  - If the PC is still finishing, you see "The PC is finishing the link. Wait here.", then "The PC answered. Now compare the check words on both screens."
  - If no one joined, you see "The link did not complete. Make a new code." with a button for a new code.
  - If the Mac slept and the program still waits, you see an empty code box and nothing else until the program decides.
- **One case can still mislead.** If the Mac's own question to its program fails at the very second the code ends (or later, while it was still waiting), you get "did not complete" even if the PC was joining. The fix order chose this; whether it can happen on a real Mac is not known.
- **The two PC sentences you will meet, as the product shows them:**
  - "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one."
  - "CoAgent's program refused this (state_not_saved)"
- **What no one has seen:** the page in a real window, the PC, a home network, the firewall dialog, a real 10-minute join and a real sleep.
- **What I would not sign:** that the tests would catch the code shown a second time on the Mac's page through a template string, or a join's scan result being ignored. The product does neither today, but no test would notice if it started.

## What was NOT checked
- A real window and the real web view: only the node harness ran the page.
- **The PC (Windows) and every `cfg(windows)` line: UNSEEN by this check.**
- A home-network address, and the macOS firewall or local-network dialog.
- A live 610 s join, and the 60 s wait measured.
- A real sleep of the machine: only the harness's clock moved.
- The whole app suite and the four licence runs: the coordinator's run (`coagent_app_check.sh`), not run by me.
- Anything landing on `main` after (G)'s read at 03:29:08.
- PAIR-HARDEN's own code (P), beyond building and running the lane's five test files on it.
- Mutants M4 (a glued `id="code-link"disabled`), M5 (a `<fieldset disabled>` ancestor) and M6 (`let _ = same_words(..)`): cut by the count of 6.
- Whether a Mac `cmd_status` can fail at T+600 on a real daemon (NOT ESTABLISHED).
- `B`'s logs: not read.

## `Q` and a restart
- `du -sh /private/tmp/ql2-179f738` = 6.1G at 04:27. It holds the trees `h`, `xr`, `xu`, `xt` and `gb`, the targets, `mg`, the scratch, the homes and the logs.
- Every log, hunk, scenario, output and table I graded is copied to `gate_link_ui_2_tests/`. No output was over 5 MB.
- A restart that empties `/private/tmp` loses only the trees, the targets and `Q/mg`. No result here depends on them after the copy.
- To reproduce a run, these would be re-made, each from empty:
  - (T): `Q/h`, `Q/troot` and `Q/th`.
  - Each (F)/(N)/(M) job: its copy and target.
  - (P): `Q/h` only, since the harness needs no build.
  - (G) tree B: `Q/mg` and `Q/gb`, with its two targets.
