CHANGES 27, OPEN 5, UNVERIFIED 6

# QA-SERVICES-R6: reviser's notes (for Friday; not for the check seat before its blind list)

Finals: `2026-12-07_coagent_QA-SERVICES-R6_check_brief.md` and `2026-12-07_coagent_QA-SERVICES-R6_AFTER-BLIND.md` in this folder. The brief's first line points at the final AFTER-BLIND name. Code read at `b7182a39` and `f2c74c06` by `git show` into the session scratchpad; nothing built, run, fetched or pushed; no `cd`.

## Facts read
`git ls-remote origin services main`: `services` = `f2c74c06a79b027ea6180d8626cdb569d8ce2c7f`, `main` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`. Both match the brief to me. `cat-file -t` gives `commit` for `f2c74c06`, `4a64674e`, `b7182a39` and `fcfe303f`. `rev-list --count b7182a39..f2c74c06` = 2 (`4a64674`, then `f2c74c0`). `merge-base f2c74c06 fcfe303` = `6358137e…` (B). Merges in `B..f2c74c06` = 0. STATUS_SERVICES.md ends with `f2c74c06…` and then `READY FOR QA SERVICES R6`. `grep -c` finds that READY line once (control: the R5 READY line, also once). The earlier READY block for `4a64674` is gone. Nothing differs from what I was told.

## Changes against the drafts
Brief:
1. `{{HEAD}}` filled (the Fixed line and section 6, line 2). `{{MAIN}}` filled with `fcfe303…`. Added `A13=4a64674…` and `<bd>`.
2. Line 6 now reads "Five ended NO GO; a sixth goes to the owner" (slot 2 (a)).
3. "Ordered" now gives no reading. It names the order (ADDENDUM-13 as corrected by ADDENDUM-14) and says the round is two commits. It tells the seat to take the real diff itself and report any changed line no order asked for. The draft's list of ordered places is removed: it was a reading, and it predated ADDENDUM-14.
4. Fact 0.4: count = 2. `HEAD5` is an ancestor of `A13`, and `A13` an ancestor of `H6`.
5. Blind MAY-read covers `HEAD5`, `A13` and `H6`.
6. The blind list items no longer name functions. They are (a) changed functions, including "whether anything is started"; (b) callers of the changed functions; (c) a NEW item: every place that can start a daemon, with the probe before it; (d) the `set_line(` calls the diff adds or guards; (e) attacks.
7. Section 2 adds ADDENDUM-14 and its second reader's findings, and the STATUS to its end including `### ADDENDUM-14` ("read the LAST READY block"). It also adds `git diff $A13 $H6` and both commit messages. Conflict 8 is followed: the drafted lists are kept and ADDENDUM-14's pair is added the same way.
8. Item S now covers both commits and maps each hunk to ADDENDUM-13 or ADDENDUM-14, using FILES as ADDENDUM-14 supersedes it.
9. Item R is generic. It covers every row the orders add or change, and every new assert: can it pass emptily, and can it pass or fail by timing.
10. Item W follows the README sentence and `state.rs` to H6. It names the two FOR THE OWNER sentences and every sentence the orders name. Grading is sent to the AFTER-BLIND's RULED.
11. The suite slot is filled: the whole suite, once (slot 3 (a)). The list is compared with each difference named.
12. R6-C adds "a daemon is started while the probe gives no usable answer". It also says the paths carried in the AFTER-BLIND are not graded against the lane.
13. Section 6 names both orders under "against the coordinator". The status-line and line-1 convention is kept exactly as R5's (conflict 1).
14. RULED 2 (time) says: about 60 minutes as an aim; past 100, write what is left and go on; if over, cut "the one mutant the AFTER-BLIND names". The mutant's name stays out of the brief because of slot 4's "AFTER-BLIND only". RULED 3 says a sixth NO GO goes to the owner.
AFTER-BLIND:
15. Every line number was moved to H6 and checked by `sed -n` at H6. The header now says lines are at H6 unless `HEAD5`/`A13` is named. Main and the merge-base are filled.
16. Section 1: the order is ADDENDUM-13 as corrected by ADDENDUM-14, with both second readers and both FOR-FRIDAY notes. ADDENDUM-14's SUPERSEDES list is summarised. The short summary of what was asked now covers ADDENDUM-14's items 2-7.
17. NEW section 2 replaces the draft's A6 and A7. It states DEFECT 1 and DEFECT 2 and what ADDENDUM-14 ordered against each, then asks the check to attack the fix in four parts. F1 asks whether anything can still start over a silent holder: walk the two routes, then look for a third through all six `start_daemon(` calls (`:532`, `:951`, `:1237`, `:1461`, `:1507`, `:1514`; the definition `:763` is the control). F2 asks whether the end state after `died`'s arm is coherent, including a session that is live at that moment. F3 asks about `hs`/`ha`: the race note, the assert order, whether either can pass emptily, and whether the front really gives `NoAnswer`. F4 asks whether a line other than `NoAnswer` stands after End.
18. Section 3 adds (d). The check must say whether `mod.rs:11-13` and both FOR THE OWNER sentences are TRUE AS WORDED over the carried paths. It also checks the lane's STATUS `:1703` claim, "true now on every path", against path (ii)(a). Grading is RULED 5, carried or not.
19. README line shift: the "never sent anything" sentence is README:72 at `b7182a39` and README:73 at `A13` and H6, because round 6 added README:50. The lane's STATUS `:1575` cites it as "`README.md:72`" at `4a64674`. Stated in 3 (b).
20. A1b (the page's error arms) was dropped from the attacks. It is now carried, RULED 7 (i).
21. NEW in A2: after `stop_ours`'s new arm, Start session returns `NoAnswer`'s words at `mod.rs:1235`. The tray's other-`Err` arm (`tray.rs:172`) then sets `SessionNotStarted` over the `NoAnswer` line. That is a line other than `NoAnswer` after a probe that got no usable answer. Asked as an attack.
22. A5 gives the nine `stop_ours` callers at H6: `:641`, `:871`, `:1233`, `:1252`, `:1453`, `:1460`, `:1506`, `:1564`, `:1746` (`grep -c` = 9; control `fn stop_ours` = 1). A8 covers both lists of earlier copies. NEW A9: the suite list at H6 should differ from `list5.txt` by three `#[test]` names.
23. Section 5 lists the STATUS lines. There is one READY line. The six lines corrected in place are `:1384`, `:1439`, `:1440`, `:1461`, `:1538`, `:1576`.
24. Mutants (slot 4): the drafter's (b) set plus `m6d` and `m6el`, each with its expected red row here only. `m6pc`'s prediction is corrected (item 25). Anchors must be unique: `Probe::NoAnswer => {` occurs 3 times in `mod.rs` at H6 (`:924`, `:1051`, `:1409`).
25. `m6pc` correction: with the arm restricted to the Mac, `pep`'s End sends `end` to the front. The front drops it (the `real` socket is missing), so End returns `EndFailed::End` with a client error's text (`client.rs:192` by reading). The FIRST assert to fail is "pep: End" (the stranger test `:919-923`), not `others` 1 as the draft predicted.
26. RULED written in as Friday's rulings: slots 1-6 and the carried list (i)-(v), each with its lines at H6. RULED 1 quotes both orders' rulings verbatim. RULED 8 names `m6a` as the one cut.
27. Placeholder and slot counts in the two finals: `grep -c -F '{{'` = 0 and 0; `grep -c 'SLOT'` = 0 and 0. Positive controls on the drafts: `{{` = 2 and 2, `SLOT` = 3 and 3. The full H6 sha appears in the brief twice and in the AFTER-BLIND once. Card ids: `grep -c -i 'card\|wed-'` = 0 in both finals. The owner is quoted only by the words "One more short round, then a check of those lines".

## Mutants and expected red rows (AFTER-BLIND section 6)
- `m6r`: `page_ask`'s new set (`mod.rs:342-344`) is not run. Red at `pl`: the stranger test `:763` → `:147`, left `SessionNotStarted`.
- `m6s`: `stop_ours`'s `NoAnswer` arm (`:1051`) is not taken. Red at row `m`: the stop test `:316-319`, stops left 1, right 0.
- `m6e`: `session_end`'s `NoAnswer` arm (`:1409-1412`) is removed. Red at `pe`, "pe: End" (`:919-923`): the seal-failed words.
- `m6pc`: that arm runs on the Mac only. `pe` passes. Red at `pep`, "pep: End" (`:919-923`): a failed `end`'s words.
- `m6el`: End's `set_line(Line::NoAnswer)` (`:1410`) is removed. Red at `pe`, "pe: the line" (`:924`), left `Running`. `pep` is not reached: one `#[test]`, which runs `pe` first.
- `m6d`: `died`'s `NoAnswer` arm (`:923-932`) is removed. Red at `hs` (`:963-967`) AND `ha` (`:1002-1006`), "a start over the holder".
- `m6a`: app start's guard (`:502`) never sets the line. Red at `sv_relay_reaped.rs:62`. This is the one cut if over time: it re-proves the old branch, and the new not-ours branch has no row.
- `m6g`: read only, not run.

## OPEN for Friday
1. **Whose sentences RULED 5 grades as NO GO.** Your slot 5 (b) says "the owner's sentence". I wrote that as README:73, `mod.rs:11-13` and `state.rs:17-20` (the R5 meaning) PLUS the two FOR THE OWNER sentences (STATUS `:1542`, `:1757`). Your item 3 asks for "the owner sentence in the seat's STATUS" to be judged true as worded, and to be graded "carried or not". If you meant the FOR THE OWNER sentences to be Minor, as lane STATUS lines, change RULED 5. Note that ADDENDUM-14 dictated `:1757` verbatim. If it is false, the check will also name the coordinator.
2. **The mirrors of "never sent anything".** RULED 3 and RULED 5 extend slot 6's report-only reading to the same words in `mod.rs:11` ("never stopped or sent anything") and `state.rs:19` ("sent nothing"), as to the one status request only. Without that, the mirrors would be R6-W while README:73 is report-only. This is my extension.
3. **`mod.rs:869-870` (2b).** ADDENDUM-13 item 6 named these lines and told the lane "no STOP, no edit", and the lane says they are already untrue. Read literally, slot 5 (b) ("lines … that the orders name") would make them NO GO. I graded them as RULED 3 instead (report only, a finding against the coordinator), on slot 6's logic. Strike that sentence if you want them graded.
4. **`state.rs:99-100`.** ADDENDUM-14 cites these lines as its rule (2), then carries five places that break it. The started-daemon periodic probe (`watch_held` `:998`) leaves `Running` over a daemon that hangs. Graded literally, this is a near-certain NO GO on a path you carried. I put it under RULED 7 as report only. If you want it graded, move it into RULED 5's set.
5. **`m6el` and `pep`.** Your slot 4 names End's `set_line` with rows `pe`, `pep`. One mutant can be red only at `pe`, because the `#[test]` loops `pe` first. A second mutant (the set restricted to the Mac) would be red at `pep`. I did not add it: it fits "one mutant for each arm". Add it if you want `pep`'s line proved separately.

## UNVERIFIED
- U1. Every mutant prediction is by reading. `m6pc`'s exact left text depends on how the client reads the dropped `end` (`client.rs:243-267`; `Unreadable` is my reading).
- U2. That `StopFront::swap` to a missing `real` gives `NoAnswer` to every probe. Reasoned from `sv_support/mod.rs:493-495` and `daemon.rs:415-424`. The lane's runs show `pe`, `pep`, `hs` and `ha` green, which agrees with this.
- U3. That `strip_named.py` handles `mod.rs`. Not opened.
- U4. That `lane STATUS :1764`'s "64 passed" includes the three new names: not compared with `list5.txt`.
- U5. Whether a page check over the held daemon ever sets `Running` back after End's `NoAnswer` (F4). I read only `page_ask` and the watcher; no other setter was searched for this.
- U6. Socket path lengths under the check's `Q` for `hsx`/`hax`.

## What I read
**Whole:** the R6 brief draft, the R6 AFTER-BLIND draft and their FOR-FRIDAY notes; the R5 check brief and the R5 AFTER-BLIND; ADDENDUM-13 (issued); ADDENDUM-14 (issued), its FOR-FRIDAY and its second-reader findings; STATUS_SERVICES.md from `## ADDENDUM-13 (fix round 6)` (`:1516`) to its end (`:1815`); `git diff b7182a39 f2c74c06` for README, `src/` and the stop test.
**In part, at `f2c74c06`:** `mod.rs` 1-20, 286-372, 415-460, 470-570, 689-712, 760-1120, 1150-1260, 1380-1520, 1526-1575, 1676-1690, 1740-1750, plus greps of its functions, `start_daemon(`, `stop_ours(`, `set_line(`, `Probe::NoAnswer`; `tray.rs` 160-175; the stranger test 1-70, 145-155, 700-775, 880-1021; the stop test 284-334; `session.rs` 78-130; `sv_support/mod.rs` 141, 268, 400-500; `sv_relay_reaped.rs` 55-66 (unchanged by `diff --quiet`); `client.rs` (grep of its error texts); `state.rs` 15-22, 95-110; README 49-52, 70-74, 100-118. **At `b7182a39`:** README:72 and `mod.rs` (for counts). Lane brief `:272`. ADDENDUM-13's second-reader file NOT read (the AFTER-BLIND points the check at it; the brief lists it).
