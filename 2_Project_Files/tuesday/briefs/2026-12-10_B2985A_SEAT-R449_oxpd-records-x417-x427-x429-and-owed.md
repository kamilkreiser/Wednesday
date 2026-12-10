From Tuesday, Datasec / OXPd_2, commission B2985. **STATUS is your channel and wrap.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = printed by drafter B2985; **NEVER RUN** = every write and Jira request.

# BRIEF B2985A | SEAT-R449 (records), OXPd 2: PR 287/288, X417 Minors, panel design words, X427/X429

**Outcome.** In order: CLARIFICATIONS (C-383), Jira (1 create, 4 comments), BACKLOG (477-483; tick 454, 455, 460; Note 456). **NO CODE, TEST, README, CONTRACT OR DESIGN BYTE, NO GIT VERB, GitHub write, printer, Azure, tenant or history.md.** Per file as R448: `cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R448>/r448_prove.py`, head compare in Python, sha256 before/after.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `<lane>` = `<project>/.tools/b2985a-r449`; `<R448>` = `<project>/.tools/b2976a-r448`. CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md`. STATUS `<B>/2026-12-10_B2985A_R449_STATUS.md`. `<KM>` = `WED_AGENT=tuesday bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_msgs.sh`. Main = `748838dba921101192701f526f1c7b26a184d71e` (PR 288).

## READ WHOLE
This kit; `<project>/CLAUDE.md`; `<T>/2026-12-10_B2983_verify/VERDICT-X417-A.md`; `<T>/2026-12-10_B2983_verify/VERDICT-X417-B.md`.

## MEASURED AT DRAFTING (sha256 first 16; re-measure; a move is not a STOP)
- CLARIFICATIONS `c2e11b37ad5f4841` 4400 lines, last `## C-382` at :4396; BACKLOG `c48f887e03669a08` 3787 lines, top 476 (:3763) (R448's after-hashes). Top key OXPD2-123. 0 open PRs. `r448_prove.py` `d930ee38674759b7`, `r448_jira.py` `8294f5af6dfdceec`.
- **Landed:** PR 287 = e0ef74f4 (gated 1ddd66a4, same tree); PR 288 = 748838db (gated f0bc8a3d, same tree). BACKLOG `pull request 287` 0, `pull request 288` 0.
- **454** (:3585) met by its Fix shape's second branch (`Action/README.md:35-36`; N23 `ActionEndpointTests.cs:595`). **455** (:3593) met (`Oxpd1ActionEndpoint.cs:183-190`; P01). **456** (:3601) not met in full (B m1).
- **460** (:3634) is the Security normaliser defect (OXPD2-114), not the number match. Met at e0ef74f4: N01 (`SoapBodyNormaliserNamespaceTests.cs:85`); X419 gate `<T>/2026-12-10_B2977_verify/VERDICT-X419-A.md` lines 9, 25 (A and B GO).
- **X427** `<B>/2026-12-10_B2978A_X427_STATUS.md` READY `number none | printer signed in | L conn 10 | inbound peers 0`, "a short phone connection between reads would not be seen". **X429** `<B>/2026-12-10_B2981A_X429_STATUS.md` READY `number none | printer none | L conn 6 | inbound peers 1` (one tick); no FOR RECORDS.
- **Board** (`<KM> 40`, rc 0): his view=tuesday rows; C-383 quotes four verbatim (double spaces kept). CLARIFICATIONS `design language` 0, `cut down nav` 0, `app selector` 0 (control `datasec-rd` 20). C-95 playbook; C-260, C-281 fonts.

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET`. Clocks by `date` in the writing command.
0. `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2985A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-10_B2985A_R449_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK.** Grep CLARIFICATIONS, BACKLOG, history for R449/B2985 (0 expected). Read; re-measure MEASURED at main by GET.
2. **Partition (STOP-class).** `tmux list-panes -a -F '#{pane_id} #{pane_title}'` logged, again before each write; per S3.
3. **Board proof.** `<KM> 40` into `<lane>/tmp/`; Python byte-compare each quoted span of C-383 to his row of that clock. Unequal: STOP.
4. **C-383** after C-382, verbatim (blank line between paragraphs):
   `## C-383` / `The product owner's words on the look of the OXPd printer screens, on the live board on 2026-12-10 (view=tuesday), written by the records pass of 2026-12-10. At 15:38:25, with one attached image: "for the design, on the server printer apps, I like this design.  Naturally the initial screen will be simpler as its only icons but other pages should follow this design language.  I provided the fonts to you earlier". At 15:41:06, replying to the coordinator's reading of 15:39, which the last paragraph restates: "yes. thank you.  that is right.  You are right.  whichever flow is better / faster.  If you can use agents in parallel to redesign, please do so.  If it does not make sense, then stick to the original plan.". At 15:48:51, with one attached image: "The initial apps landing page should give you the option of which app.  Once a person chooses the app, every subsequent page should have the cut down nav bar on the left (just like HPSM - poc)". At 17:04:55, with one attached image: "maybe make the app selector landing page something like this".` / `The image of 17:04:55 is the product owner's screenshot, held by the coordinator at /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1210/1704/f-1e27b8959d85_Screenshot_2026-12-10_at_5.04.13_pm.png, not copied into this project. The coordinator's description, not his words: a 3 x 2 grid of bordered cards, each with a pale-blue icon tile, a bold title of a short abbreviation and a name, a one-line grey description and a small uppercase category tag.` / `The coordinator's reading, nothing wider: every printer page the server serves follows the playbook look (C-95); the first page is a landing page of icons to choose the app; every page inside an app carries the narrow navigation bar on the left; the font stays as C-281 rules until it is tried on the printer. Agents in parallel are the coordinator's choice under his words of 15:41:06. Nothing is sent to any person.`
5. **Jira (WRITE).** `r449_jira.py` from `r448_jira.py`: login in-process BY NAME (`JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`) from `<project>/4_Credentials/.env`, never printed or on argv; fake-Jira selftest first (with comment cases); every JQL `project = OXPD2 AND ( ... )`. Label search = exactly OXPD2-108 to OXPD2-123; phrase search for 480's summary 0; else STOP. Create ONCE for 480 (Task, label `oxpd-gate-findings-2026-12`, nothing else). ONE comment each on OXPD2-108, -109, -114 (met: PR, sha) and -110 (open: B m1). No transition. GET back EQUAL. Failure: no retry, HANDOVER.
6. **BACKLOG**: ONE write after Jira, 463's sub-line form (Where at main; Symptom quotes the verdict line; Source "the gate's verdicts of 2026-12-10 on the Action route reply write (pull request 288)").
   - **Tick in place** with a `    - Closed:` line: **454** at 748838db by its Fix shape's "or a cell pins the two echoes" (N01, N02, N23); N20's name untrue (477); **455** at 748838db (catch, P01); **460** at e0ef74f4 (pull request 287), normaliser cell N01 (13 rows), not a K12 row.
   - **Note on 456** (not ticked): B m1 (mHoist); OXPD2-110 stays open.
   - **477** N20's name overclaims (A Minor 1). Jira none. **478** `Oxpd1ActionEndpoint.cs:13-14`, :48-50 overclaim (A Minor 2). Jira none. **479** P01's no-signature assertion vacuous (`ActionPayloadWriteTests.cs:38`, A Minor 3). Jira none.
   - **480** an exception outside the catch list (B m2) reaches `ActionRoute.cs:80-85`: 400, no body, logged `none 400`. Jira 1 create.
   - **481** `Operation`'s check holds at construction only (`Oxpd1ActionTypes.cs:121`, live payload; B m3). Jira none.
   - **482** phone-path measurement gap: 3-minute lsof reads saw inbound peers 0 in the 15:30 window (his 15:33:46, 15:41:19 words: login worked), 1 at one tick at 16:30; the log has no peer address. Fix: log each peer. Jira none.
   - **483** `Security/README.md:40-43` names only the Body's nodes; since e0ef74f4 the code also refuses `xmlns` in Envelope or Body attribute values (X419 gate I1). Jira none.
   - X429's READY: in 482, no item. **Tick nothing else.**
7. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, JIRA, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B2985A-R449: C-383 | items 477 to 483 | ticked 454 455 460 | note 456 | jira <key> + comments 108 109 110 114 | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B2985A: ...`.
8. **Context** ~70%: no new step; ~75%: `<B>/2026-12-10_B2985A_R449_HANDOVER.md`.

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not beginning `READ-WHOLE-BY-TUESDAY: DONE`; S6 or S7 neither HOLD nor WRITE.
- R448 STATUS last line not `READY B2976A-R448:`...; main not `748838db`; CLARIFICATIONS holds `## C-383`, or BACKLOG `477.`; `<lane>` exists; a `<B>` or `.tools` name with b2985a or r449 (case-blind); past S5; a pane S3 does not allow.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-10_B2985A_R449_*`, CLARIFICATIONS, BACKLOG, the Jira writes above. **Beside, not yours (two-sided):** X431 (pane Datasec/OXPd2-X431; clone `<project>/.tools/b2979a-x428`, branch `b2979a/x428-oxpd1-panel-playbook-restyle`, code paths, `<B>/2026-12-10_B2984A_X431_*`). Also not yours: `src/`, `tests/`, every README, `1_Project_Definition/Design/**`, history.md, GitHub, board, mail, tenant. **Foreseeable breach: editing `Security/README.md` (483), an Action file (477-481) or 02/03 (C-383). Any edit outside CLARIFICATIONS, BACKLOG, `<lane>` and STATUS: STOP.** Build and encode the whole content first, temp beside target, `os.replace`; ADDED bytes ASCII. Never open `3_Access_Keys/`; quarantine, never delete.

## Questions with defaults
- **Q-1** 456: a = open, Note; b = tick, B m1 a new item. **Q-2** met tickets: a = comment, no transition; b = also Done. **Q-3** C-383: a = one entry; b = 17:04:55 its own. **Q-4** history.md: a = none.

## Stamp
- (S1) STAMP: Tuesday s532 17:14. Read whole by Tuesday. Tuesday's commission item 3 premise was WRONG (it called 460 the number match); the drafter's correction is accepted: Tuesday read BACKLOG.md:3634 at source, 460 is the Security normaliser defect (OXPD2-114), closed on N01 at e0ef74f4 as Step 6 says. Re-read by Tuesday at the stamp: 456 text (:3601, the verify-before-parse gap), CLARIFICATIONS has no '## C-383' (control '## C-382' = 1), <lane> absent, R448 STATUS last line READY B2976A-R448, main 748838db by GET.
- (S2) Q-ANSWERS (Q-1 to Q-4): Q-1 a (456 stays open with the Note; OXPD2-110 comment). Q-2 a (comment only, no transition). Q-3 a (one C-383 entry, all four rows). Q-4 a (no history.md). Tuesday's rulings, the drafter's defaults.
- (S3) PANES (live OXPd panes allowed beside; X431 allowed): Read by Tuesday at the stamp: %0 (Tuesday), %1519 and %1520 (unnamed shells). Allowed beside: those three plus Datasec/OXPd2-X431 (planned; clone .tools/b2979a-x428, code paths only). Any other OXPd2 pane: STOP.
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): claude-opus-5-5 (opus level; models_latest.json; OXPd CLAUDE.md line 7 C-56 newest Opus, per the drafter's D2).
- (S5) LATEST START AND HARD STOP (AEDT, absolute): LATEST START 18:15 AEDT 2026-12-10; HARD STOP 20:30 AEDT 2026-12-10.
- (S6) RECORDS (HOLD or WRITE): WRITE
- (S7) JIRA (HOLD or WRITE): WRITE (1 create for 480, 4 comments 108 109 110 114, no transition; records inside commissioned work, Tuesday's under protocol v1.3).
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r448_prove.py`, `r448_jira.py`), main by GET: Tuesday's shasum -a 256 at the stamp: CLARIFICATIONS c2e11b37ad5f4841, BACKLOG c48f887e03669a08, r448_prove.py d930ee38674759b7, r448_jira.py 8294f5af6dfdceec (all equal to MEASURED); main 748838dba921101192701f526f1c7b26a184d71e by gh api GET.

READ-WHOLE-BY-TUESDAY: DONE 17:14 by Tuesday s532
