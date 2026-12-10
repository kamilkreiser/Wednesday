From Tuesday, Datasec / OXPd_2, commission B2987. **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = printed by drafter B2987; **RELAYED** = a seat's STATUS or Tuesday's handover; **NEVER RUN** = every write.

# BRIEF B2987A | SEAT-R450 (records), OXPd 2: restyle X431/X432, rulings, restyle-test ruling, done-but-open

**Outcome.** CLARIFICATIONS (C-384, C-385), then BACKLOG (484-487; ticks only per 5a). Jira per S7 (default HOLD). **NO CODE, TEST, README, CONTRACT OR DESIGN BYTE, NO GIT VERB but `ls-remote`, NO GitHub write, printer, Azure or history.md.** Per file as R449 (`cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove by a byte copy of `<R449>/r449_prove.py`).

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `<lane>` = `<project>/.tools/b2987a-r450`; `<R449>` = `<project>/.tools/b2985a-r449`. CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md`. STATUS `<B>/2026-12-10_B2987A_R450_STATUS.md`. `<KM>` = `WED_AGENT=tuesday bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_msgs.sh`. Main = `748838dba921101192701f526f1c7b26a184d71e`. Branch = `b2979a/x428-oxpd1-panel-playbook-restyle` at `98575609ccac8e340eb7e6f6c1068edbb103a0c5`.

## READ WHOLE (`wc -c` at drafting: 51461 B)
This kit; `<project>/CLAUDE.md`; `<T>/2026-12-10_B2984A_X431_ANSWER-2.md`; `<T>/2026-12-10_B2984A_X431_ANSWER-3.md`; `<T>/2026-12-10_B2986A_X432_ANSWER-1.md`; `<B>/2026-12-10_B2986A_X432_STATUS.md`.

## MEASURED AT DRAFTING (sha256 first 16; re-measure; a move STOPs only per REFUSE)
- CLARIFICATIONS `417aa304243137df` 4408 lines, `## C-383` :4402; BACKLOG (project root; none in `1_Project_Definition`) `f3ca32d9a2c84fc1` 3847 lines, top 483 (:3823), top key OXPD2-124. `r449_prove.py` `d930ee38674759b7`, `r449_records.py` `60e550f23b789615`.
- `git ls-remote` origin: main 748838db, Branch 98575609 (parent 748838db); open PRs 0, PRs from Branch 0 (GET).
- Not in the records (`grep -o -i -F`, CLAR/BACKLOG): `98575609` 0/0, `PB01` 0/0, `test tonight` 0/0, `ANSWER-4` 0/0 (control `restyle` 13/6).
- The README 1.8.4.1 Minor is ALREADY item 458 (:3621, open): file nothing new.
- X431 handed over at 68%, no READY; its FOR RECORDS (:122-127) is copied in X432's (:154-166). X432 READY `98575609...`, hosted PASS 4 of 4. No ANSWER-4 to X431 exists (`ls <T>`; X432 R1 agrees).
- Board (`<KM> 40`, rc 0): 18:04:42 77 chars; 18:28:43 92 chars, option a (one non-ASCII dash: ASCII span only). PDF on the board 19:33:11, by email RELAYED.

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Clocks by `date` in the writing command.
0. `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2987A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-10_B2987A_R450_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK.** Grep CLARIFICATIONS, BACKLOG, history.md for `r450|b2987` (0 expected); re-measure MEASURED.
2. **Partition (STOP-class).** `tmux list-panes -a -F '#{pane_id} #{pane_title}'` logged before each write; per S3.
3. **Proof.** `<KM> 40` into `<lane>/tmp/`. Python: each double-quoted span of C-385 is a byte substring of his row of that clock, of C-384 of the answer file it cites. Unequal: STOP.
4. **C-384 and C-385** after C-383, verbatim (blank line between paragraphs; `/` marks a paragraph break):
   `## C-384` / `The coordinator's rulings to the panel restyle's build seats on 2026-12-10, written by the records pass of 2026-12-10. They are the coordinator's rulings, not the product owner's. To the first seat's stop on the render fit check (the error page at 480x272, the Mailflow compose page at 800x600): "fix the three fit defects you named, in `src/Datasec.Suite.Panel/PanelStyle.cs` ONLY (owned), by program".` / `To the same seat's stop on the Mailflow compose width: "add width rules for `.p-s .rl-on .col2a`, `.p-s .rl-on .col2b` and the Large pair `.p-l .rl-on .col2a`, `.p-l .rl-on .col2b` only" and "widen PB01 GeometryFindings to accept `width` ONLY on those four selectors", "NOT the LIMIT (a compose page that scrolls on the printer is the defect the fit check exists to catch)".` / `To the seat that resumed, on two word-check hits: the doc comment at `src/Datasec.Suite.Panel/PanelStyle.cs:396` became "(the playbook's design language)", "Comment text only; no other byte of the file changes", and the commit message now says "agreed design system".` / `What the seats measured, nothing wider: both pages now fit (OVERFLOW 0, no inner scroll); the Compact launcher's offset was a 500 px crop artefact (centred, 8 px each side), so no rule changed for it; cells PB08 to PB10 pin the widened check. The first seat had no fourth answer. The work is one commit on the branch `b2979a/x428-oxpd1-panel-playbook-restyle` at 98575609 on main 748838db, hosted checks passed: branch ready, awaiting the product owner's approval of the look; not merged, no pull request.`
   `## C-385` / `The product owner's words on testing the restyle, on the live board on 2026-12-10 (view=tuesday), written by the records pass of 2026-12-10. At 18:04:42, replying to the coordinator's line of 17:18 on the PDF to approve: "fantastic.  I look forward to seeing it.  I can also test tonight if you like". At 18:28:43 he ruled on the coordinator's card, option a: "PDF tonight, printer test tomorrow morning".` / `The coordinator's reading, nothing wider: the restyle's PDF (71 pages) went to him on the board and by email that evening; the printer test waits for his approval of the look, then the gate, the pull request and the lab redeploy (item 484).`
5a. **Done-but-open check** (a sweep classed these met from titles only): **424** (:3351), **456** (:3603; left open today on B m1), **457** (:3612), **458** (:3621), **483** (:3823; filed today at this main). Read each item's FULL text and every file:line it cites at main (raw GET). Tick in place (`    - Closed:` line, file:line at 748838db) ONLY if the code meets its Fix shape in full; else a one-line reason in STATUS, item untouched.
5. **BACKLOG**: ONE write with 5a's ticks, 483's form (Where at main or Branch; Symptom quotes the seat; Source "the panel restyle's build seats of 2026-12-10").
   - **484** printer test of the restyle after the product owner approves the look: G1 gate, pull request, lab redeploy, device test. Branch ready at 98575609. Also before landing: his approval of the 10 new launcher strings (`PanelStrings.cs`); MN04's summary (`tests/Datasec.Suite.Panel.Mailflow.Tests/MailflowFollowUpTests.cs:58` at Branch) now inexact; Large compose measured on a derived page only.
   - **485** the four signed-out state pages: frame rl-on, no rail, an empty 64 px left strip (X431 STATUS :105, `awk NR==105`).
   - **486** all-apps launcher draws Universal Print as an off tile (`lt-off`); pre-existing, RELAYED.
   - **487** at 800x600 a 40 px empty band below the frame (ends y=560); pre-existing, RELAYED.
   - **Not filed (why, in STATUS):** PB01, launcher offset (C-384); MessageDialog no caller (no owed work); `clippedInScroller=7` (not a pass rule); phone poll 404 (mock, no back end); README 1.8.4.1 (458). **Tick nothing but 5a's.**
6. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, 5a TABLE, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B2987A-R450: C-384 C-385 | items 484 to 487 | ticked <list or none> | jira none | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B2987A: ...`.
7. **Context** ~70%: no new step; ~75%: `<B>/2026-12-10_B2987A_R450_HANDOVER.md`.

## SCAN (every added text, before each write)
FORBID copied from `<R449>/r449_records.py` lines 27-29 (the drafter ran THAT list), plus underscore-aware `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires). ADDED bytes ASCII 32-126 and newline. Any hit: STOP.

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`...; S6 or S7 neither HOLD nor WRITE.
- R449 STATUS last line not `READY B2985A-R449:`...; main not 748838db; Branch not 98575609 by `ls-remote`, or a pull request from it; CLARIFICATIONS holds `## C-384`, or BACKLOG `484.`; `<lane>` or a `<B>`/`.tools` name with b2987a or r450 (case-blind) exists; past S5; a pane S3 does not allow.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-10_B2987A_R450_*`, CLARIFICATIONS, BACKLOG; Jira only if S7 WRITE. **Beside, not yours (two-sided; none writes `1_Project_Definition` or BACKLOG):** Datasec/OXPd2-X433 (restyle fix, clone `<project>/.tools/b2979a-x428`), Datasec/OXPd2-X434 (Action+Security agents), Datasec/OXPd2-X435 (build/CI python), each own code paths and `<B>/*_X43[345]_*`; read-only sweeps. Also not yours: `src/`, `tests/`, every README, `contracts/`, `Design/**`, 02/03 text, history.md, GitHub, board, mail. **Foreseeable breach: fixing MN04 or a CSS rule (484-487), or editing 02/03 for C-384/C-385. Any edit outside CLARIFICATIONS, BACKLOG, `<lane>` and STATUS: STOP.** Build and encode the whole content first, temp beside target, `os.replace`; `cmp` the prefix against the before-copy. Never open `3_Access_Keys/` or `.env`; quarantine, never delete.

## Questions with defaults
- **Q-1** Jira: a = none; b = a Task for 484. **Q-2** 485-487: a = items; b = Notes on 484. **Q-3** history.md: a = none. **Q-4** 5a: a = tick if met in full; b = report only.

## Stamp
- (S1) STAMP: Tuesday s533 19:48; kit and drafter report read whole with the Read tool; the six quoted spans of C-384 each found once by grep -F in the answer file they cite (ANSWER-2 1, ANSWER-3 2, X432 ANSWER-1 3); C-385 spans are proved by the seat's Step 3; Q-5: 'G1 gate' is Tuesday's name for its two-reader gate, kept
- (S2) Q-ANSWERS (Q-1 to Q-4): Q-1 a (Jira none), Q-2 a (separate items 485-487), Q-3 a (history.md none), Q-4 a (tick only if met in full): Tuesday's rulings, the drafter's defaults
- (S3) PANES (live OXPd panes allowed beside; Datasec/OXPd2-X433, -X434, -X435 allowed): %0 is Tuesday; %1519 and %1520 are bash shells, not seats; Datasec/OXPd2-X433, Datasec/OXPd2-X434, Datasec/OXPd2-X435 allowed beside; any other OXPd pane: STOP
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): BRIEF_SEAT_LEVEL=opus, claude-opus-5-5 (records of a design Kam reads; Tuesday's choice)
- (S5) LATEST START AND HARD STOP (AEDT, absolute): latest start 20:45 AEDT Thu 2026-12-10; HARD STOP 22:45 AEDT Thu 2026-12-10
- (S6) RECORDS (HOLD or WRITE): WRITE
- (S7) JIRA (HOLD or WRITE): HOLD
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r449_prove.py`), main and Branch by GET: taken by Tuesday 19:48: CLARIFICATIONS 417aa304243137df, BACKLOG f3ca32d9a2c84fc1, r449_prove.py d930ee38674759b7 (all equal to MEASURED); ls-remote main 748838dba921101192701f526f1c7b26a184d71e, Branch 98575609ccac8e340eb7e6f6c1068edbb103a0c5; .tools/b2987a-r450 absent; R449 STATUS last line starts READY B2985A-R449

READ-WHOLE-BY-TUESDAY: DONE
