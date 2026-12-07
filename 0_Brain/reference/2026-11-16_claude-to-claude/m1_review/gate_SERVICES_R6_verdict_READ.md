# READ of gate_SERVICES_R6_verdict.md (381 lines), for Friday, 2026-12-07
Read whole: the verdict, the check brief, its AFTER-BLIND file, STATUS_QA_SERVICES_R6.md. "Lnn" = verdict line. "by the check" = its claim; "read by me" = I verified it by git read at H6 or by grep.

## 1. VERDICT
- L1 `GO WITH NOTES`; L2 `head 4251016467f0450fba3331be6d929be202536e69` (H6).
- L8-15, its reason: "**GO WITH NOTES.** No section-5 reason was found: **R6-C: none.** On every path round 6 changed, a program the app does not hold (one that answers, or a silent holder) is sent only the status request. ... **R6-W: none.** Every graded sentence is true at H6 as worded ... with the status-request exception. **R6-S: none.** Item S passes; the suite passes once (64 passed, 0 failed, the list +3 names exactly)."
- L17-20: "one Minor against the lane (M1 ...) and seven Notes (N1-N7). Against the coordinator, report only: README "never sent anything" left standing; `state.rs:99-100` false on the five carried paths, so a running line CAN stand over a program that does not answer; 2b's sentence (`mod.rs:869-870`) false when the stop is refused."

## 2. NO GO CRITERIA (brief section 5)
- R6-C, nothing more than the status request sent to a program not held: MET (no breach) L9, L300 (`stop_ours` arm returns before shutdown and signal).
- R6-C, no start while the probe gives no usable answer, outside carried paths: MET L10, L254, L259-268 (six `start_daemon(` calls walked, "no third route").
- R6-C, a page refusal of a stranger leaves the not-ours line: MET L11, L110 (row `pl`), mutant m6r red L131.
- R6-C, tray Start session and app start keep that line: MET L12 (tray READ only, L366; app start B5 by m6a L137; B4 branch has no row L140).
- R6-C, every mutant red as ruled: MET L13, L127 (seven of seven; m6g not run as ruled L141).
- R6-W, graded sentences true at H6: MET L14, L145-166, L256.
- R6-S, scope and suite: MET L15, L63-98, L210-217.

## 3. FINDINGS
Against the LANE (L317-326; "No Major" L318):
- M1 Minor (L208, L319): lane STATUS :1575 cites "`README.md:72`" at `4a64674`; it is :73 at A13 and H6. Fix in place: "`README.md:73` (`:72` at `b7182a3`)". Wrong pointer only.
- N1 Note (L320, L172): README:50 "(a program this app does not hold is refused, with the line)" true in its sentence but readable as covering a silent holder. Edit offered: "(a program that answers and that this app does not hold is refused, with the line)".
- N2 Note (L321, L173-176): `page_ask` repeat arm keys on owner `Foreign` (`mod.rs:341`, doc `:323-325`), so a second stranger gets the refusal with no app.log line. Fix if wanted: keep the Foreign pid, send a different pid through `found`.
- N3 Note (L322, L166, L289): "does not answer" (`:1062`, `:1415`, `:933`) stays after the held daemon answers again, until an action; tray Start session puts `SessionNotStarted` over `NoAnswer` (`tray.rs:172`). No fix; "a plainer owner line would say so" (L343).
- N4 Note (L323, L278-279): after `died`'s new arm (`:929-936`) with a session live, the relay keeps listening on 7443 with no daemon held; only Quit or logout stops it. "worth a line under 'For the owner'".
- N5 Note (L324, L58): `:1189-1191`, pre-existing, unreached: second 8b probe that ADOPTS still returns the not-ours words; tray then keeps `Running`. Fix if wanted: `Err` only when `found` gives false.
- N6 Note (L325; graded "Minor N6" at L295, see section 8): the repeat's set replaces `FileRefused` (`:1157`) and `quit_timed_out`'s `FileRefused`/`NoAnswer` (`:1690`, `:1701`) at the next page check. Works as ordered; see C-4.
- N7 Note (L326, L61): after `stop_ours`'s arm a STARTED daemon's later exit is never noticed (`asked` set `:1057-1059`, watcher counts no misses `:1003`); the next action recovers. Same as 4b's tail at HEAD5.
Against the COORDINATOR (L328-344):
- C-1 (L329): README:73 "never sent anything" (also `mod.rs:11`, `state.rs:19`) false as to the one status request; orders left it. Wording offered: "it is never stopped and never sent anything but the one status request each check makes".
- C-2 (L330): `state.rs:99-100` false on five carried paths (8b `:1197`, page error arms `:333-339`, started daemon's probe `:1003`, reload `:1523`, File away `:313`); a running line can stand over a program that does not answer.
- C-3 (L331, L189): 2b's "never left running without its check or its log" and the log's "; stopped" false when `stop_ours` returns `Err`; report only.
- C-4 (L332): ADDENDUM-13 item 1 did not weigh which lines must outlive a repeat (Note N6). Small effect.
- C-7 (L335): rows sound, but two gaps: no row drives the tray guard, the app-start not-ours branch or an adoptable repeat; no mutant proves `pep`'s line.
- Sound, no defect: C-5 (L333), C-6 (L334), C-8 (L336), C-9 (L337, its first "governs every path" was false, as ADDENDUM-15 says), C-10 (L338-342), C-11 (L343, true as worded), C-12 (L344, citations fit).

## 4. FOR THE OWNER (L346-363, verbatim)
> In plain words:
> - **What round 6 fixed.** When a CoAgent program that this app did not start is running, the app's line now says so every time the window checks, even after another message was shown. The tray's Start session no longer covers that line, and app start no longer covers it with the meeting-point message.
> - **A program that holds CoAgent's connection but does not answer** is now treated as not the app's: The app sends it no stop request and no signal. End is refused with "CoAgent's program: does not answer". If the app's own program dies while such a holder is there, the app does not start a second program over it.
> - **What the app sends a program it does not hold:** one status request each time it checks, and nothing else. The README's "never sent anything" is not literally true for that one request; the round left that sentence as it was.
> - **The cost you accepted** (RULED 2). If the app's own program hangs, the app now leaves it running: it is sent no stop and no signal, and End is refused until the program answers again. If the app started that program itself, the app will not notice if it later dies, until your next Start session or similar action.
> - **A "running" line over a program that does not answer.** Yes, this can still happen at H6, by the carried paths: A program the app started that hangs (its periodic check never changes the line). A page check, Start session from the window, or File away that meets a silent holder; none of them changes the line. The tray's own Start session replaces the line with "Session: could not start".
> - **A second program started over a silent holder.** This can still happen in two narrow races, now written down in the code and in BACKLOG, not fixed: Something takes CoAgent's connection during Start session's meeting-point start while the app holds no program. Something takes it in the moment between the app's last check and a start.
> - **If your program dies during a session while a silent holder is there,** the meeting point keeps listening on your home network until you Quit. End is refused, and the line says CoAgent's program does not answer.
> - **"Does not answer" can stay on screen** after the program answers again, until your next action changes the line.
(Sub-bullets of L350-352 and L356-361 joined into their parent lines here; words unchanged.)
Answers to the brief's three questions:
- (a) the module sentence (at H6 `mod.rs:7-18`; the "no answer, never started over it" clause was replaced by ADDENDUM-15's wording): L150 "**TRUE at H6** as worded (RULED 3 aside)"; L157 "finds **no start over a holder with no usable answer that the sentence does not name.**"; L256 "TRUE AS WORDED at H6".
- (b) the owner sentence README:73: L145 "**TRUE at H6** as worded, apart from the one status request (RULED 3, reported below)". Both FOR THE OWNER sentences: L159 "**TRUE.**", L161 "**TRUE as worded.**"
- Running line over a silent program: L253 "A running line stands over a STARTED daemon that hangs (its watcher sets no line), and after a page check, a page Start session (8b returns without `set_line`), a reload or a File away that met no usable answer." Also L355-358 above.

## 5. WHAT RAN AND WHAT DID NOT
- Suite once (L210-217), by the check: 212.2 s; build, fmt, clippy, test, list and four `cargo deny` licence targets all exit 0; 38 binaries ok, 64 passed, 0 failed; 66 red controls fired; one NOT RUN (`pr_make_plugin_live`, opt-in); list 60 -> 63, exactly the three new test names.
- Mutants (L125-141): seven cut, seven red, each at its named row only; NO survivors. m6r red at `pl` L131; m6s at row `m` L132; m6e at `pe` L133; m6pc at `pep` (pe passed) L134; m6el at "pe: the line" L135; m6d at `hs` and `ha` L136; m6a at `sv_relay_reaped.rs:62` L137. m6g not run as ruled (L141, L369).
- Red-first re-proofs: the lane's `m13_1`, `m14_1` and its RE-RUN lists taken as CLAIMS, checked only against function names (L123, L309-314); `m8_24` not re-run, judged acceptable (L313).
- Not checked (L22, L365-373): the README "Build and test" block as written ("I did NOT run", L373, L243); the window; the tray menu (`tray.rs:171` READ only); a real Tauri command; the PC (`pep` runs PC rules on the Mac); real `ipconfig`; Start at login; any model or Claude session. Untested by any row: adoptable repeat, app-start not-ours branch (B4), A5/A6. No mutant for `pep`'s line. Not established: a second `coagentd` at a held name; the lane's folder B not opened.
- Time: check 20:16 to about 20:35 (L5), about 19 minutes against the brief's aim of about 60 minutes for the whole check (brief RULED 2; no separate aim for the blind part). Blind part: STATUS start 20:16:39, blind list written 20:20:11, AFTER-BLIND opened 20:20:15 (L36; STATUS :5, :67).
- Own limits (L29-34): a zsh slip (exit 129) and a strip-script run that compared two empty outputs "equal"; both redone with controls. "Directory loop" diff noise from symlinks, same in every copy.

## 6. THE SIX POINTS
1. README "never sent anything" untrue as written: CONFIRMS. L238-240, L329 (C-1), L353.
2. App's own non-answering program left running: CONFIRMS, as the accepted cost. L159, L221, L235, L354.
3. A STARTED program that hangs still shows running: CONFIRMS. L233, L253, L330 (C-2), L356.
4. After a refused End, "does not answer" can stand after the program answers again, until the next action: CONFIRMS. L288-289, L322 (N3), L363.
5. Two start paths can still start a second program over a silent holder: CONFIRMS (called "two narrow races", recorded in code and BACKLOG, not fixed). L254, L359-361. Note: the verdict calls them carried/recorded, not "old".
6. End's restart can start a program while an ADOPTABLE one answers: SILENT on that case as worded. The verdict names End's restart only as race (ii)(b), a start right after `stop_ours` returned `Ok` with no probe between, over a holder with no usable answer (L254, L265); and after `stop_ours`'s `NoAnswer` arm End does no restart (L224). It says nothing about an adoptable program answering.

## 7. BEFORE LANDING
- Lane: M1, fix the STATUS :1575 pointer in place (L208, L319). Notes N1, N2, N5 carry optional fixes "if wanted" (L320, L321, L324); none ordered.
- Coordinator: C-1 smallest true wording for README:73 (L329); C-2 and C-3 sentences stand false, report only (L330-331); N4 "worth a line under 'For the owner'" (L323); N3 "a plainer owner line would say so" (L343).
- Tests owed by the check's own gaps (C-7 L335, L367-368): rows for the tray guard, the app-start not-ours branch (B4), an adoptable repeat; a mutant for `pep`'s line.
- BACKLOG: the ADDENDUM-15 entry is true, every cite checked (L190-192); the verdict asks for no new BACKLOG line.
- Merging main: the verdict says nothing about the merge-in round. It records only the facts: main `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`, merge-base `6358137e…`, three commits HEAD5..H6, no merges in B..H6 (L25-26). Read by me: `rev-list --count` = 3, merge-base = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d`. The brief put merging main out of scope (brief :11, RULED 4).

## 8. MISMATCHES
- N6's grade: body L295 "**Judged:** Minor N6"; findings list L325 and BLUF L17 grade it a Note ("one Minor ... and seven Notes"). If L295 holds there are two Minors.
- BLUF L17-20 names three coordinator items (C-1, C-2, C-3); the body also has C-4 (an order that did not weigh replaced lines, L332) and C-7 (two test gaps, L335), not in the summary.
- L197 says `grep -n 'Corrected in fix round 6'` "gives 7 lines", then lists nine line numbers (:1384, :1439, :1440, :1461, :1538, :1576, :1703, plus :1531 and :1857). Read by me in the lane STATUS (1891 lines, last line still the READY at :1891, so unchanged since the check): `grep -c` = 10 lines; the verdict omits :1704 (a describing line) and :1576 holds two marks. Count wrong; the marks it judges are all present.
- L5 says line numbers are at H6, but the 2b sentence is cited `mod.rs:869-870` (L20, L189, L308, L331). Read by me at H6: the comment "2b: never left running without its check or its log." and the "; stopped" log are at `:874-875`; :869-870 is A14 numbering (as the AFTER-BLIND gives it). Wrong pointer only.
- The check's STATUS :107 gives the arm's gen bump at `mod.rs:1066`; the verdict (L122, L300) says `:1061`. Read by me: `st.gen += 1` in the arm is :1061. Verdict right, STATUS slip.
- Verified true, read by me at H6: rev-list count 3 and merge-base; RULED 10 counts (`start_daemon(` 7, `set_line(` 43, `self.stop_ours(st)` 9, `fn stop_ours` 1, `Probe::NoAnswer => {` 4, `self.set_line(Line::NoAnswer);` 6, the guard 2); README:73 sentence (README:72 at HEAD5, :73 at A13); README:49-50; `mod.rs:7-18`; repeat set `:347-349`; app-start guard `:507`; `died` arm `:928-936`; `stop_ours` arm `:1054-1064`; End arm `:1414-1416`; `start_daemon(` calls at :537, :956, :1242, :1466, :1512, :1519, definition :768; `tray.rs:170-172`; `state.rs:17-20`, `:99-100`; the BACKLOG entry and its cites. Scratch copies in /private/tmp/claude-501/s/555194132078/scratchpad/reader_s6/.
