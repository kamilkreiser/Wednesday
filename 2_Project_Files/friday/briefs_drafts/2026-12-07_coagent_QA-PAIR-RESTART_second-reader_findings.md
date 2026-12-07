BLOCKERS 1, FIXES 6, NOTES 4

Second reader, 2026-12-07. The previews are in scratchpad/prq. I diffed them against the two drafts (RAN `diff`): the only differences are the program's edits. Lane code READ at local `pair-restart` = `981b3dd53dd746a171121f883dc5cc9bf86df389` (17:43:57). That is a 4th commit after `7d5bd12` and is NOT on origin yet (RAN `ls-remote`: main only). Lane STATUS READ: 66 lines, `## ADDENDUM-2` at line 53. Every brief line number below is in the preview. Edits to draft text outside Friday's edits need new entries in `BRIEF_EDITS`/`AB_EDITS`.

## BLOCKER

**B1. brief:67, a compaction during the blind part reopens ADDENDUM-2.** "re-read this file, every addendum" is read with the glob the order uses (`PAIR-RESTART_ADDENDUM*`), so it covers the lane's ADDENDUM-2. Rulings 1-2 (brief:72-73) do not amend line 67, and a seat coming back from a compaction re-reads line 67 first. This undoes Friday's closure. READ.
old: `- After a compaction: re-read this file, every addendum, your STATUS (after the blind part, AFTER-BLIND too); say so.`
new: `- After a compaction: re-read this file, the ORDER (R2 and ADDENDUM-1), every \`…QA-PAIR-RESTART_ADDENDUM*\` named at your prompt, and your STATUS; only after the blind list is in STATUS also AFTER-BLIND and the lane's ADDENDUM-2; say so.`

## FIXES

**F1. brief:20, commit subjects leak two answers before the blind part.** The facts step quotes `%s`. At `981b3dd` the subject is "the row 8 restart asserts the refusal names dead-codes.json; DAEMON.md says when a failed mark reaches the file". That points straight at AFTER-BLIND §1 site 4 and R-2. READ at 981b3dd.
old: `` `log --format='%h %p %ci %s' BASE..<HEAD>` ``
new: `` `log --format='%h %p %ci' BASE..<HEAD>` (subjects are read with the commit bodies, after the blind part) ``
and brief:35, old `the lane STATUS; commit bodies.` → new `the lane STATUS; commit subjects and bodies.`

**F2. brief:57 A-7 (NO GO) can trip on a correct lane.** D3 orders "the mailbox is burned". `fail_pairing_with` sends `MbOut::Burn` (engine.rs:2529), and link.rs:628-631 puts `ClientFrame::MailboxBurn` on the wire. Read literally, that is "a frame sent by the PC after a failed write". Blind item (c) (brief:30) sends the seat looking for exactly that path. The test's own sense of "frame" is narrower: impostor `got <kind>` (pc_code.rs:462). READ at 981b3dd.
old: `(A-7) a frame sent by the PC after a failed write at the mark;`
new: `(A-7) a pairing frame sent by the PC to the peer after a failed write at the mark (one the impostor logs as \`got <kind>\` other than \`got PakeMsg\`; the \`MailboxBurn\` to the relay that D3 orders is not one);`

**F3. brief:57 A-6 (NO GO) can trip on a correct lane.** The nameplate is part of the code. D2 stores it on purpose, and BASE already logs it (`nameplate {np}`, engine.rs:1934, :1998, :2059). A seat that greps the disk and logs for the code's first part would find it. READ at 981b3dd (lines in engine.rs at that commit).
old: `(A-6) the code, a word, the URL or the pin on disk or in a log;`
new: `(A-6) the code, a word, the URL or the pin on disk or in a log (the nameplate number alone is not the code: D2 stores it, and BASE already logs it);`

**F4. AB:69, ruling 2 gives the lane a Minor for Friday's order. That world is now the likely one.** The lane's STATUS (item 7) quotes `mailbox join failed: candidate 1: tcp connect` after the restart, which is the "nothing listens" world. As written, that is "Minor on the words" whatever the words say. That contradicts AB:31 (DAEMON.md "says which"), which makes it a words question, and the FOR-FRIDAY point 2. "The test cannot tell the two worlds apart" comes from R2 line 46, which ordered that assertion (L-4, AB:47). So it belongs against the coordinator. READ (STATUS); DAEMON.md wording at the head NOT READ.
old: `Green where the refusal comes from nothing listening: Minor on the words, and a Note that the row's test cannot tell the two worlds apart.`
new: `Green where the refusal comes from nothing listening: Minor on the words only if a lane sentence says the relay refused a used code (true words: no rating); that the row's test cannot tell the two worlds apart is a Note against the coordinator (L-4).`

**F5. AB:74, ruling 7 leaves two of the W cases with no rating.** The section 4 W vocabulary is true / wider / false. The ruling rates only "false, more protection" (Major) and "wider, safe side" (Minor). "False on the safe side" (R-2's old sentence was exactly that) and "wider, promising more protection" have no rating, so a seat must guess.
old: `false on the side that promises more protection than the code gives is a Major; wider on the safe side is a Minor.`
new: `false or wider on the side that promises more protection than the code gives is a Major; false or wider on the safe side is a Minor.`

**F6. brief:77, ruling 6 says "A second NO GO of this lane".** This is the lane's first check. A memoryless seat cannot tell which NO GO would be the second, or what changes for it.
old: `6. A second NO GO of this lane goes to the owner; say in the verdict whether its fix list is one short round.`
new: `6. On NO GO, say in the verdict whether its fix list is one short round (a NO GO at the re-check after that round goes to the owner).`

## NOTES

**N1. AB:67, "On the six points above" sits over seven rulings.** Ruling 7 has no drafter point.
old: `On the six points above, by number. These bind.` → new `On the six points above, by number, and a seventh. These bind.`

**N2. AB:73, "section 6 (A)" can be read as the brief's section 6 (the verdict).** The target exists: AB:52 heading, (A) at AB:56.
old: `section 6 (A) settled it.` → new `this file's section 6 (A) settled it.`

**N3. AB §6 (AB:52-56) never says ADDENDUM-2 joins the ORDER.** The W grading (row 8's DAEMON.md sentence, changed by ADDENDUM-2 item 4) needs it. Append to AB:55 after `tested like any claim.`: ` From here ADDENDUM-2 is part of the ORDER, as corrected by its own (A) and (B).`

**N4. mk_qa_pair_restart.py:110, `ls-remote origin pair-restart` matches any ref ending `/pair-restart`.** Line 114 takes the first line only. Proposed: `"refs/heads/pair-restart"`. READ only.

## Answers to the six questions, briefly
1. Leaks: B1 and F1. Brief rulings 1-6 and the ORDER/MAY-NOT lines point at no fault. Ruling 5 names the section 3 sentence (near R-7), but that is containment the drafter already disclosed (choice 11): no change. The code's own comments at the head (pc_code.rs:1406 `Q-A …`) are product, and the blind part is meant to read them. READ.
2. Contradictions and traps: F2, F3, F4, F5. Each of the seven rulings maps to a rating in section 5 (A-3; A-1/Minor/Note; Minor; Note/Minor; Minor; ungraded; Major/Minor). Ruling 1 is feasible on a correct lane: the lane's own mutant (`Some(abort_frame())` at engine.rs:2616) went red at pc_code.rs:1391 with :1386/:1387 green, per STATUS item 1. READ, not RAN.
3. Closing ADDENDUM-2 hides nothing the blind part needs to grade. The worktrees grant (B) and the Q-A ruling (A) affect only ratings, and AB §6 plus ruling 6 bind after the blind part. Blind entries on them are only list items. With N3 applied, nothing is mis-graded.
4. Names: both addendum files exist (RAN `ls -d`). `STOP Q-REG` follows the `STOP Q-DISK` shape (brief:42). L-5 is at AB:48. `## ADDENDUM-2` is at lane STATUS:53. "section 6 (A)" exists (see N2).
5. Program: READ, never run. Every edit is checked to occur once before any write, and refuses otherwise. `<HEAD>` is replaced everywhere after a count of at least 1. In final mode it refuses on `<HEAD>`, `DRAFT` or `{{` left in, and both destinations are checked before either is written (`open(...,"x")`). The capital word DRAFT occurs 0 times in each preview and `{{` 0 times (RAN grep). `<HEAD>` occurs 23 times in the brief and 6 in AFTER-BLIND.
6. See F2/F3. Also, the head has moved past the readings: Q-A sites are now 14 (STATUS), and site 4 has its mark (pc_code.rs:1406) and stderr assertion (:1415). AB §6 covers this.

## NOT CHECKED
- DAEMON.md row 14 / §2 words at 981b3dd, and whether the lane's sentence names the "nothing listens" world (bears on F4).
- Whether `Q/home` and `Q/tools/tmp` need creating, whether the `rustup` symlink is written through to `<proj>/tools`, and offline registry coverage. Nothing was built or run.
- Whether the head named at READY will be 981b3dd. The lane is still running its suites ("Next: whole daemon suite twice").
- AFTER-BLIND §1-§5 readings against the head, apart from the lines cited above.
