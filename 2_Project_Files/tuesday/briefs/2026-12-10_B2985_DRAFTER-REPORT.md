STARTABLE: YES for R449 after the stamp (`stamp_check.py` rc 0, 9 of 9 claims measured; read list 50519 B by its count, LAUNCH mode).

# B2985 DRAFTER REPORT: kit R449 (records), Datasec / OXPd_2

Drafter B2985, Thu 2026-12-10. Clocks by `date`: 17:04:57 first read, 17:05:10 main read, 17:06:26 board read, 17:08:19 panes, 17:12:58 sidecar measurements. Writes: the kit `2026-12-10_B2985A_SEAT-R449_oxpd-records-x417-x427-x429-and-owed.md` (10236 B), its `.measured` (9 of 9, rc 0) and this report. Scratch: `/private/tmp/claude-501/s/712819971477/scratchpad/b2985/` (`kam.txt`, raw GETs at main in `main/`). B2984's files were not touched.

## BLUF
- **Commission item 3 premise is wrong:** BACKLOG 460 / OXPD2-114 is the Security normaliser defect (`BACKLOG.md:3634`), NOT the number match. It IS met at e0ef74f4 (PR 287) by normaliser cell N01, and the X419 gate's VERDICT-X419-A I2 says the records pass "should cite N01". So the kit closes 460 on N01 and PR 287 only. Kam's retest words (15:33:46, 15:41:19) do not belong on 460. They go into item 482 (the phone-path measurement gap), where they show the login worked while lsof saw 0 inbound peers. No BACKLOG item for the number-match defect itself exists (`pull request 286` is on 26 lines, all R448's follow-ups), so there is nothing to close for it.
- **PR 288 versus 454/455/456 (Tuesday's handover says all MET):**
  - 455 is met.
  - 454 is met only by its Fix shape's second branch ("or a cell pins the two echoes"). N20's name stays untrue (A Minor 1), so it becomes item 477.
  - **456 is NOT met in full.** B m1: N24 pins the answers, not the parse, and 456's Fix shape asks that "the parse was never reached". Default: 456 stays open with a Note, and OXPD2-110 gets a comment (Q-1).
- **Six X417 Minors:** five new items (477, 478, 479, 480, 481) plus the Note on 456. **One ticket only: 480** (B m2). It is the only one whose verdict describes wrong behaviour ("the status says the device sent a bad request when the agent failed"). The others are wording, test strength or the LIMIT class (B m3: "not a device-reachable hole").
- **C-383** holds Kam's 15:38:25, 15:41:06 (the first), 15:48:51 and 17:04:55 rows verbatim.
  - **ADDITION (17:07) handled:** the 17:04:55 row and its screenshot (by path only, with Tuesday's description) join the same C-383 (Q-3 a).
  - The description's "ABBR · Name" became "a bold title of a short abbreviation and a name", because U+00B7 is non-ASCII and the records scan refuses non-ASCII.
- **Other items:** 482 is X427's measurement gap, with X429's single peer folded in (X429 has no FOR RECORDS; its READY gets no item of its own). 483 is the Security README:40-43 sentence (B2977A I1).

## Facts re-measured (instrument; control)
- **Main** by `gh api -X GET`: `748838dba921101192701f526f1c7b26a184d71e` (PR 288, merged 05:43:29Z = 16:43 AEDT); 0 open PRs. PR 288 head f0bc8a3d and main have the same tree `3be7d6c9`. PR 287 head 1ddd66a4 and e0ef74f4 have the same tree `18d32238`. So the gated commits are what landed. Local `git ls-remote origin` failed: `2_Project_Files` is the repo, and `origin` is not a remote of the outer folder.
- **Records:** CLARIFICATIONS `c2e11b37...` (4400 lines) and BACKLOG `c48f887e...` (3787 lines) both equal R448's after-hashes. Next free numbers are C-383 and item 477; the top key in BACKLOG is OXPD2-123.
- **Duplicate greps on BACKLOG** (`grep -o -i -c -F`): `pull request 287` 0, `pull request 288` 0, `e0ef74f4` 0, `748838db` 0, `inbound peer` 0, `Oxpd1ActionTypes` 0, `N24` 0. The `ActionRoute.cs` 1, `P01` 1 and `lsof` 1 hits are unrelated (455's Where, probe P07, item at :1045).
- **Duplicate greps on CLARIFICATIONS:** `design language` 0, `cut down nav` 0, `app selector` 0, `HPSM - poc` 0, `agents in parallel` 0 (control `datasec-rd` 20). The playbook look is C-95 (:1270); the fonts are C-260 (:3320) and C-281 (:3512).
- **Lines at main (raw GET):**
  - Action README:35-36 and :52.
  - ActionEndpointTests N20 :549, N23 :595, N24 :634.
  - Oxpd1ActionEndpoint :13-14, :48-50, :183-190.
  - PayloadWriteTests P01 :20 and :38.
  - ActionRoute :80-85.
  - Operations :17-19, :21, :35.
  - Types :121.
  - Security/README :40-43.
  - SoapBodyNormaliserNamespaceTests N01 :85.
- **Board:** `kam_msgs.sh 40`, rc 0. Each frozen quote in C-383 was byte-compared by Python to its row: True for all four (216, 206, 192 and 60 chars).
- **The 15:41:06 reply's context:** Tuesday's own 15:39:17 board message (read from `0_Brain/dashboard/data/chat_tuesday.json`). C-383 paraphrases it as "the coordinator's reading of 15:39" and restates it in its reading paragraph; it is not quoted.
- **Prototype scan of the frozen C-383** with R448's own FORBID list (copied from `<R448>/r448_records.py:27-29`, the project lane's scanner, not mine): 0 hits and 0 non-ASCII; the control string fired 6 of 6. The screenshot path passes because `f-1e27b8959d85_` ends in a word character.
- **Panes** at 17:08: %0 Tuesday, %1519, %1520. X431 is not yet up.

## D-decisions
- D1 **Size** is 10236 B, 4 B under 10240, after cutting from 12248. The frozen C-383 is 1.9 KB.
- D2 **No launch line**, as in R448's kit. Tuesday writes it with `BRIEF_SEAT_LEVEL=opus`: OXPd `CLAUDE.md` line 7 (C-56, "newest Opus", grep 1), and models_latest gives opus = claude-opus-5-5.
- D3 **Item texts are not frozen.** Only C-383 is. The seat composes items in 463's form, as R448 did.
- D4 **Jira:** 1 create (480) and 4 comments (108, 109 and 114 met; 110 still open), with no transitions. The precedent is OXPD2-25: "one comment ... the ticket is not moved". `r449_jira.py` needs a comment path and LABEL_EXPECT set to 108..123. Both are left to the seat, with a fake-Jira selftest.
- D5 **X431 is written into PARTITION as two-sided and into the S3 label.** The template's beside list is S3 (PANES), not S4, so that is where I put it.

## Chain inputs (step: inputs, each from an earlier step or BASE)
| Step | Inputs |
|---|---|
| 0 | the stamped kit, R448 STATUS, main by GET (BASE) |
| 1 | the READ WHOLE files (BASE) |
| 3 | `kam_msgs.sh` (BASE), C-383 text (kit) |
| 4 | step 3 PASS, CLARIFICATIONS (BASE) |
| 5 | `r448_jira.py` (BASE), the 480 text built in the lane |
| 6 | the step 5 key, BACKLOG (BASE) |
| 7 | steps 0 to 6 |

## Questions for Tuesday (defaults)
- **Q-1** 456: (a) it stays open with a Note on B m1 (mHoist); (b) tick it and make B m1 a new item.
- **Q-2** Met tickets: (a) comment only; (b) also transition them to Done.
- **Q-3** C-383: (a) one entry for all four rows, including 17:04:55; (b) 17:04:55 gets its own entry.
- **Q-4** history.md: (a) none.
- **Q-5** (report only) The commission's item 3, Kam's retest words on 460. Default: they are not cited on 460; they sit in 482. Alternative: one Note on 466 (number match) quoting them.
- **Q-6** (report only) Ticketing. Default: a ticket for 480 only. Alternative: also 481 (B m3) and 477-479. Per the commission, those are wording or test gaps.

## UNMEASURED
- Jira was not queried. The label set 108..123 is RELAYED: R448's check found 108..116, and R448 created 117..123 with the label. The phrase search was not run.
- Main's hosted CI and CodeQL at 748838db and e0ef74f4: RELAYED from the verdicts and Tuesday ("green").
- What the three earlier attachments show (15:38, 15:48, 15:33): not fetched.

## Outside the fences
None crossed:
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- One `git ls-remote` (a read verb), which failed with no write.
- No `.env` or `3_Access_Keys` opened.
- No Jira, mail, board or card writes; nothing written under `!CODING`.
- Two hooks refused commands before they ran: the zsh `=====` separator and one stray `cd`. Each was re-issued without it.

DRAFTER B2985: DONE
