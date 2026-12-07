OPEN CHOICES 5, CONFLICTS 8, UNVERIFIED 7

# ADDENDUM-13: for Friday (the drafter's notes; not for the lane seat)

Draft: `B/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder_DRAFT.md` (10398 bytes by `wc -c`, over the 9 KB aim: the three verbatim quotes of F1-F3 are 1295 bytes of it; the case tables the rest). Code read at `b7182a39` via `git show` into the session scratchpad; every line number below was opened.

## OPEN CHOICES (slots in the draft)

**[FRIDAY TO RULE 1] `stop_ours` after its probe gives `NoAnswer`** (`mod.rs:1021-1030` refuses only `Up` with another pid; on `NoAnswer` it goes on to `send_shutdown` `:1053` → `:1099`, then 4b's SIGTERM `:1066-1077`).
- (a) Return `Err(())` before anything is sent and before any signal; one fixed app.log line in the shape of `:1026`; owner, record and watcher unchanged; the caller's own arm then runs as now. Matches the brief's T4 row 4f ("the target is foreign | Never sent; nothing done", brief :99) and `stop_for_uninstall`'s `Probe::NoAnswer => return Err(E::LeftRunning)` (`mod.rs:1712`).
- (b) As (a), but keep 4b's SIGTERM to the held pid (`daemon::signal(pid, "TERM")`, `:1070`): that pid is the one the app started or adopted, which need not be the holder of the name. Against the ruling when the holder IS that pid (a hung daemon of ours): it is then a stop to the holder.
- (c) Return `Ok(())` as the non-Ours arm does (`:1017-1018`). Callers then act as if stopped: 8g (`:1201-1205`) would start a daemon over a silent holder (it cannot bind, brief W-3).
- Recommendation: (a). Cost: the app's own hung daemon is left running at 8h's last arm (`:1218-1222`) and in a probe race at the other eight callers; its record is kept. Quit already leaves it today (`:1501-1502`: `ours` is false on `NoAnswer`, so no `stop_ours`).

**[FRIDAY TO RULE 2] End's refusal words over a holder with no usable answer** (draft item 4(b)). "No new owner-visible words" was ADDENDUM-12's rule (:9).
- (a) `Line::NoAnswer.text()` = "CoAgent's program: does not answer" (`state.rs:83`), as Start session 8b answers (`mod.rs:1160`). True for every holder, ours or not.
- (b) `END_NOT_OURS` (`mod.rs:1739`: "CoAgent's program was not started by this app, …"): matches "counts as NOT OURS", but is FALSE when the holder is the app's own hung daemon (brief §9 N8: a committed sentence the code contradicts).
- (c) Today's Mac words, `seal_failed_words_no_session` (`session.rs:41-42`: "The log could not be filed away (…), so the session was NOT ended."), on both systems: false on the PC, which files nothing.
- Recommendation: (a).

**[FRIDAY TO RULE 3] A row for End's new arm.** Friday's instruction was ONE new red-first row (F1's). Row `m`'s change is forced (below) and is red-first in `m13_1`; End's arm has no row.
- (a) No row: the seat lists C1 as UNTESTED with why (brief §7(d)); the verdict also left it READ (W-N1, K7, :264).
- (b) One row: `r.pc()` exists (`sv_support/mod.rs:164-169`, `mac: false`), and the front counts `end` in `others` (`sv_support/mod.rs:480-482`); a silent holder at the name, End → refused, `others` 0. I did not read how `sv_lifecycle_against_real_daemons.rs` row 7 makes its silent holder (:152-156 only).
- Recommendation: (a) by your one-row instruction; (b) is the only way the PC `end` change is ever seen running. Your call.

**[FRIDAY TO RULE 4] The earlier mutant copies.** ADDENDUM-8 ("THEN: the whole suite with every red control") was superseded "for this round only" by ADDENDUM-11:11 and "for this round too" by ADDENDUM-12:21. Without a ruling it binds round 6. The verdict's finding 7 (:292): 15 earlier copies re-run by no one in rounds 4-5.
- (a) Supersede again. (b) Re-run all. (c) Re-run only the copies whose mutated lines lie in a function this round changes (`stop_ours`, `session_end`, `page_ask`, `start`), plus `mse`.
- Recommendation: (c): `stop_ours` is this round's riskiest change. I did not list the 15 copies (UNVERIFIED U7).

**[FRIDAY TO RULE 5] What the round rests on.** R5 AFTER-BLIND RULED 4 (`2026-12-07_coagent_QA-SERVICES-R5_AFTER-BLIND.md:84`): "A fifth NO GO goes to the owner." Your brief to me gives no owner ruling for round 6. ADDENDUM-11 and 12 each quoted the owner's ruling verbatim at their head. Fill it with his words, or state on what authority the round runs.

## CONFLICTS (order vs brief, addenda, code)

1. RULED 4 above vs launching round 6 without the owner: slot 5.
2. Merge of main. R5 AFTER-BLIND :84 "ADDENDUM-10's merge round comes after this check"; ADDENDUM-11:15 "after your FIFTH check". Your instruction: no merge of main. The draft writes SUPERSEDES ADDENDUM-11's words and moves it after the sixth check. Confirm.
3. ADDENDUM-12 item 1(c) (:9) "the status line is not rewritten" vs F1: SUPERSEDES written; the retraction covers that clause only, and the repeat's other parts (no log, same words, adoption) are kept, as the verdict's coordinator finding 1 (:286) judged them sound.
4. F3's verdict words for STATUS :1461 describe the code at `b7182a3` ("PC: `end` is sent"), which item 4 changes. Quoted verbatim, they would become false at the new head. The draft adds one sentence: the correction says "at `b7182a3`" and cites item 4. That sentence is mine, not the verdict's.
5. Scope. ADDENDUM-12's FILES (:23) allowed `tray.rs` only for `live`/`refresh_seal`, and only `sv_stranger_never_running.rs` among the tests. F1 needs `tray.rs:164-174`. The ruling forces `sv_one_stop_request.rs`: row `m` asserts `M_STOPS` = 1 (`:316-319`, `:329`), a stop sent after a probe with no usable answer (doc `:324-328`: "8h's probe got no usable answer, and `stop_ours` sends its one request to whatever holds the name"). Unchanged, the suite goes red. Both are inside the brief's owned list (§5: `tray.rs` whole; new `sv_*.rs`). ADDENDUM-8 item 3 (:10) "If the correct number is 0, say so plainly and show that the red control counts 1" is met by `m13_1` (old code: count 1).
6. ADDENDUM-12 item 1 (:11) "no other doc change in `mod.rs`" was for round 5. The draft allows `stop_ours`'s doc (`:1012-1013`, comment `:1020`) and `session_end`'s doc (`:1360`) to be corrected, only if this round makes them false: the ruling changes the code they describe. That permission is mine.
7. "STILL BINDING" follows ADDENDUM-12:25's list (sections 4, 5, 6). It does not name brief §7, whose (c) (README "Build and test" from a fresh target) neither round 4 nor 5 named and the verdict marks NOT CHECKED (:294, :311). Left as the earlier addenda left it; say if round 6 must do 7(c).
8. Owner and line in C1/C3. The draft keeps owner and line unchanged after End's and `stop_ours`'s refusals over a silent holder: it applies "counts as NOT OURS" to what is sent only. Setting owner `Foreign` and line `RunningOutsideUnchecked` would be false for the app's own hung daemon (that line's text says "this app did not start", `state.rs:74`). It would also bump `gen`, disarming `died`'s restart (`mod.rs:897`). If you meant more than "nothing sent", say so.

## Is the ruling buildable as stated, and what it breaks

Buildable: "no usable answer" is one code value, `Probe::NoAnswer` (`daemon.rs:390-391`; `probe` `:415-424` maps an unreadable reply, a timeout `client.rs:256-258`, a refusal and a closed connection to it). The stop and `end` sites: `send_shutdown`'s two callers (`stop_ours` `:1053`, `logout_daemon` `:1603`, the latter only after `Up`) and `end_sequence` (`session.rs:124`), whose one caller in `src/` is `session_end` (`mod.rs:1389`; `git grep -c 'end_sequence('`: mod.rs 1, session.rs 8, its unit tests). `self.stop_ours(st)` call sites: 9 (`/usr/bin/grep -c`; control: the definition `fn stop_ours` counted 1).

States of the app's OWN daemon that give no usable answer:
- 2g, started but silent for 15 s (`mod.rs:837-845`): owner Ours, watched, line `NoAnswer`. Today: 8b refuses (`:1160`), Quit sends nothing (`:1502`), End on the Mac sends 2 status and fails the seal (`session.rs:91`, `:116`), on the PC sends `end` (`:124`). After: End refuses at once on both; `stop_ours` sends it nothing.
- Held and busy past `ANSWER_TIMEOUT` (5 s). Today, on the Mac, End's second probe (`session.rs:91`) may get an answer, and End then seals and ends; on the PC `end` goes and may work. After: End is refused and the owner presses it again. This is an owner-visible change.
- Adopted and silent: three missed probes → `died` (`mod.rs:978-983`); no stop either way.
- Mid-start before the socket is bound: `NotRunning` (`daemon.rs:388-389`), not covered by the ruling. After bind, before ready: `start_daemon`'s loop only probes (`:807-836`); unchanged.
- Side effect, REASONED: today a Mac End with `NoAnswer` clears the failed-filing mark (`mod.rs:1394-1395`, `session == 0`); the early return leaves the mark. The mark acts only on the same non-zero session within 10 minutes (`:1381-1385`).

Tests it breaks: row `m` (above; changed in the draft). By `git grep` at `b7182a39`, the other `StopFront` variants (`garbled` `sv_one_stop_request.rs:145`, `slow` `:220`, `ahead` `:261`) pass `status` to a live daemon (`sv_support/mod.rs:493-499`). So their `stop_ours` probe answers `Up`. Not run.

## UNVERIFIED (statements in the draft I could not verify at source)
- U1. Row `m`'s `stop_ours` probe gets `NoAnswer`. Reasoned from the front dropping the connection when its daemon is dead (`sv_support/mod.rs:493-495`), `probe` (`daemon.rs:415-424`) and the row's own doc (`:288-289`, `:326`). Not run.
- U2. No test other than row `m` goes red under the ruling (grep and reading only).
- U3. `m13_1` fails at `pl` with line `SessionNotStarted`. Reasoned from `mod.rs:336-342` and `:1539-1541`.
- U4. The seat's B is `/private/tmp/sv-42f31e/`. Taken from its STATUS (`pgrep -fl '/private/tmp/sv-42f31e/'`, round 5) and ADDENDUM-11/12's Compiling lines; I did not `ls` it.
- U5. Table A rows A5, A6 (adoption on a page check; the `Between::Stopped` stop). Taken from the verdict's (d) table (:100-101) and `mod.rs:617-640`. No row drives them (verdict :208).
- U6. The tray guard compares and then sets the line outside the service lock (`tray.rs:166-172` runs on its own thread). A setter in between could race it: REASONED, not run (the tray cannot be run in this lane).
- U7. The list of the 15 earlier mutant copies (slot 4).

## The pointer line to type to the seat
New file from Friday: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_SERVICES_ADDENDUM-13_line-says-so-and-silent-holder.md
