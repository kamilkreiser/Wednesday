STARTABLE: YES — kit B2665A (seat R421) records C-303 to C-306, ticks 339 and 344, notes 274, files owed items 354 to 360, writes one history entry and, under JIRA WRITE, attaches the new 02 Word and PDF to OXPD2-55 with one comment; selftest 113/0 in 4 prototype lanes; stamp_check 95/95, rc 0; WRITE-DATE is 2026-12-06 (Q7).

# B2665A DRAFTER REPORT (commission B2665, Tuesday s429)

Drafted from 23:47:10 on 2026-12-05 to about 00:04 AEDT on 2026-12-06 by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s429/d2665a/` (`<d>`). Tuesday's mid-task addition (gate B2664 done; F1 and F4 as owed items) is folded in.

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2665A_SEAT-R421_oxpd2-records-loganalytics-prs-196-197-vm.md`, 80661 bytes, 400 lines, sha256 `31733a62a6a7d9d55b61ff2a8f00eede8b9cb40bdf0215c90bc0f7ad0aa651f5`, last line `READ-WHOLE-BY-TUESDAY: ____`. Sidecar `<kit>.measured` beside it (95 lines).
- Tool: `<d>seat-tools/b2665a.py`, 1664 lines, sha256 `36e2e8e72aa224de4451cefa497d69723cb04af93242be65c7bfba3eea8d13b3` (built from R420's b2656a.py: 4 C-entries, 2 ticks, 1 note, 7 new items, his words and the 7 rulings checked against saved prints, both PRs checked by GET, Jira fence unchanged except that the selftest saves its fake answers under `<lane>/selftest/`, which closes R420's tool observation for this tool).
- Order: CLAR (C-303 rulings, C-304 documents pass, C-305 PR 196, C-306 PR 197), BACK (note 274; tick 339 and 344 with Closed lines; new 354 to 360), HIST (one entry), then JIRA (2 uploads + 1 comment, JIRA WRITE only).
- 9 Stamp slots + READ-WHOLE: `grep -c -E '_{4}'` = 10.
- Size: one seat; R420's same-shape run took about 2 minutes of tool time. No split proposed.

## Facts re-measured (instrument, at the time)
- Records pins (`shasum -a 256` 23:48:21): CLAR `d6510847...`, BACKLOG `268827ef...`, history `d778d3bf...` = R420's after-hashes. n 302, m 353, X 160 (the tool).
- **His words**: `kam_rulings_today.sh 2026-12-05` (rc 0, 27 lines) -> 20:39 and 21:01 messages, and the seven `Decision ...` rows at 21:01 and 21:02. The reader joins white space (`" ".join(...split())`, line 142), so the B2661 commission's double spaces cannot be confirmed from it (Q8).
- **Cards** (`decision_queue.sh show <exact id>`, each into `<d>cards/`): `datasec-oxpd-loganalytics-scope-1205` a 21:03:08; `-extra-1205` a 21:03:05; `-user-1205` a 21:02:38; `-names-1205` b 21:02:35; `-platform-1205` a 21:01:41; `-timing-1205` a 21:02:02; `-time-1205` a 21:01:59, `delivered_artefact: Jira RD-1082`. The card times run to 21:03:08, while the board prints show 21:01 and 21:02 and the commission says 21:01 to 21:02:45. C-303 gives the card times.
- **X281** (STATUS read whole): diffs at source 02 `377c377 1455a1456,1457`, 03 `297c297 363c363 922a923,924`; `pdfinfo` 135 pages; Word 185881 / PDF 2708950 at 23:25:39; sha256 = its manifest; `.pre-1205b` x4 = the before-hashes; 03 Word and PDF still 2026-12-02 11:28:41. Its manifest `0b1c9010` is a sha256 of a manifest file, not a commit. Its FOR RECORDS confirms Kam's words and rulings are owed to this pass.
- **PR 196**: merged 22:14:19 AEDT as `3d313ea2`, head `0bb1e160`, the tree is equal to the head's, and 7 of 7 check-runs at the squash are success. Gate B2662 GO WITH FINDINGS (M1: seven rows, five re-plant candidates; I1). Owed item 339's Why-deferred is met (Q5).
- **PR 197**: merged 23:06:25 AEDT as `1dd593c6` onto `3d313ea2`, 7 files, 7 of 7 check-runs success. Gate B2663 GO WITH FINDINGS (M1: eight README sentences, not the four X279 named). I read all eight at 1dd593c6 with gh raw. main = `1dd593c6`.
- **X237**: READY last line; FOR RECORDS 23:31 to 23:40; the `entra/client-secret` record has no delete verb. **Its first line still reads `PROGRESS B2659B-X237: PENDING`** (Q9). Gate B2664 (VERDICT read 66 to 88): GO WITH FINDINGS, Minor 1 (F1) and Info 8 (F4 among them).
- **R422**: RD-1082 created at 23:03, read back. **R420**: the selftest-into-jira note is its FOR TUESDAY bullet. **X238**: the UNMEASURED az-files item is its line 114.
- **OXPD2-55** (GET 23:50:10): 14 attachments (24000 and 24001 are R420's), comments 41468, 41627 and 41769 (the 41769 text sha `66e75277` = R420's STATUS). The control `OXPD2-99999` answered 404.
- **BACKLOG searches** (grep -c -i -F, control OXPd 709): every one of the seven new items is unheld. Detail is in the kit's RECORDED THROUGH; the hits for README.md:14 (3), not available (1), entra/client-secret (1) and azure-oxpd2-sp (3) were each read and are other subjects.

## What I ran
- Prototype lanes (`B2665A_PROTO` set, copies of the live records):
  - proto0 (WRITE/WRITE): the full sequence: selftest, check, jira-check (real GETs), build, write CLAR, check, build, write BACK, check, build, write HIST, check, build, jira (refused by code), manifest.
  - proto-none (WRITE/NONE): CJ-NONE is in C-304 once and H-JIRA-NONE is in history once; jira printed `STOP: jira refused: slot JIRA is NONE`.
  - proto-hold (HOLD/WRITE): every write was refused with `slot RECORDS is HOLD`.
  - proto-final (the final kit): the same sequence; the CLAR and BACK results are cmp-equal to proto0.
  - Every lane printed `SELFTEST: 113 cases, 0 FAIL`.
- Build: CLAR probe `91a8f978cc19` (NONE `fe7f47f3c947`), BACK `5cbe02f2236c`, history `862590d0c25e` (NONE `f509d2782bbb`); 91 record lines scanned 0.
- BACKLOG hunks: `2121a2122 2636c2637 2642a2644 2672c2674 2678a2681 2742a2746,2794`. C-303 to C-306 are at lines 3734, 3744, 3750 and 3760.
- STOP-severity checks fired on the prototype in the selftest: quote, ruling and card changes; misplaced Closed lines and the misplaced note; 274 ticked; new items ticked; an item already ticked; the BACKLOG search plants; PRIOR plants; card id and IPv4 in the scanner; state and order; fence refusals; the jira-check extras; and `<lane>/jira` left untouched.
- `stamp_check.py --init`, then I filled the sidecar, then `stamp_check.py <kit>`: **95 claims, 95 measured, rc 0**.

## What I did NOT run
- No Jira POST; `cmd_jira` was never run against Jira (the kit marks it UNMEASURED and quotes R420's real print of the same code).
- No az command. Nothing opened under `.tools/b2570b-x237/` or `.tools/b2656a-r420/`. No write in any project, GitHub or Jira; no NexusAI write.
- No `decision_queue.sh` verb but `show` (x7). No seat-lane run and no tmux seat commands.

## D-decisions
- D1: no card ids in any record text. Rulings are cited by name, time, option and label (fence 7).
- D2: one history entry in the house form, covering both the documents pass and the VM move (Q4).
- D3: tick 339 (Q5) and tick 344 (Q2); a note only on 274.
- D4: seven separate new items, 354 to 360 (Q6).
- D5: WRITE-DATE is 2026-12-06 and the tool refuses any other date (Q7).
- D6: the selftest's fake Jira answers go under `<lane>/selftest/`, with a case that proves this.

## Q-questions for Tuesday (each default assumed in the kit)
- Q1: C-303 without card ids, although the commission asked for them. Default: name, time, option and label.
- Q2: tick 344 as part of "its landing recorded". Default: TICK.
- Q3 STOP-CLASS: the JIRA slot. Default: WRITE.
- Q4: one history entry instead of two. Default: one (the house form).
- Q5: tick 339, with I1 and the block-extent limit in its Closed line. Default: TICK.
- Q6: seven separate items. Default: yes.
- Q7 STOP-CLASS: WRITE-DATE 2026-12-06. Default: yes; HARD-STOP no later than 2026-12-06 23:30.
- Q8: Kam's white space as the reader prints it. Default: the reader's print, and C-303 says so.
- Q9: X237's STATUS first line reads PENDING. Default: pin it as it stands; a rewrite before R421 runs is a STOP at check and needs an ADDENDUM.

**9 Qs (2 STOP-class).**

## The closed list, verdicts
1. Rulings: **C-303**. The coordinator's gap and NOTES calls are marked as Tuesday's. RD-1082 is recorded in the same entry.
2. X281: **C-304** and the one history entry. 03 is not rendered: owed item 226.
3. OXPD2-55: **2 uploads + 1 comment** under JIRA WRITE.
4. RD-1082: **in C-303 and the history entry**.
5. PR 196: **C-305; tick 339** (Closed line with the LIMITs); **new item 354** (M1, with the five measured candidate spellings inline; the gate's evidence path is not written into the records because the scanner refuses coordinator paths); **note under 274** (the E08 reads at 2e356dc0).
6. PR 197: **C-306; new item 355** (eight README sentences, read at 1dd593c6); **tick 344** (Q2).
7. X237: **one history entry** citing gate B2664; **new items 356** (no delete verb), **357** (F1) and **358** (F4).
8. **New items 359** (R420's selftest folder) **and 360** (X238's az files). Neither was held.

## Chain inputs
The table is printed in the kit (### Chain step inputs). Each step's inputs are produced by an earlier step or exist at BASE. Step 4d needs writes.json holding CLAR, BACK and HIST, plus the slot JIRA WRITE.

## UNMEASURED
- `cmd_jira` against real Jira.
- The seat pane and `$TMUX_PANE`.
- Whether main moves before R421 runs (a NOTE only).
- Kam's raw white space (Q8).
- The tool's `pr_facts` assumes exactly 7 check-runs at each squash; a re-run adding runs would STOP.

## Candidates (outside the closed list; not in the kit)
- X281's siblings 02:128 (F63), 02:809 (section 7.4), 03:32 and 03:202: a later documents pass, possibly as an owed item.
- A note under owed item 225: the VM move made the vault secret's staging and the import on the host (225's 2026-12-05 note says these are still owed).
- B2664's F3, F5 (partly in 356), F6 (Docker Desktop left running on the Mac) and F7 to F9: none recorded.
- OXPD2-92 stays open (C-306 says so); no Jira comment by this pass.

## Outside-the-fences disclosure
- I wrote the kit by `cp -n` from my scratch-assembled `<d>kit_final.md` (cmp rc 0), not with the Write tool, because the file is 80 KB. I wrote the sidecar with Write after `--init`, and corrected one line with Edit (a count of 1, not 2). This report was written with Write.
- `kam_rulings_today.sh 2026-12-05` was run once as the commission directs. Per its header it advances the coordinator's read marker for the rows it showed.
- The project `.env` was read only in-process by key name (`<d>jira_get.py`). No credential was printed.
- The B2662, B2663 and B2664 verdicts and the NexusAI R422 STATUS were read only. There was no other read outside the named sources, apart from six READMEs at 1dd593c6 via `gh api -X GET`.
