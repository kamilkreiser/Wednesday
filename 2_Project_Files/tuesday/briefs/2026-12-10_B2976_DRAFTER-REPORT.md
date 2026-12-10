STARTABLE: YES for R448 after the stamp (`stamp_check.py` rc 0 in LAUNCH mode; 14 of 14 claims measured; no read list, so STAMP mode adds nothing).

# B2976 DRAFTER REPORT: kit R448 (records), Datasec / OXPd_2

Drafter B2976, Thu 2026-12-10. By `date`: 14:24:24 first read, 14:25:02 main by GET, 14:27:33 drafting, 14:31:33 sidecar measurements, 14:31:48 this report. Writes: the kit `2026-12-10_B2976A_SEAT-R448_oxpd-records-x421-x425-and-owed.md` (10235 B), its `.measured` (14 of 14, rc 0) and this report. Scratch: `/private/tmp/claude-501/s/886411044758/scratchpad/b2976/` (raw GETs at main in `main/`, `board.txt`, `card.txt`, `marker`).

**Read whole:** the commission; the template kit B2960C with its sidecar; drafter report B2960; R447 STATUS; VERDICT-X425-A and -B; VERDICT-X424-A and -B; X425 STATUS; X421 STATUS and ANSWER-1; B2968. **Ranges only:** X424 STATUS (FOR RECORDS :61-67); B2970 report (lines naming Universal Print); CLARIFICATIONS :4310-4326, :4384-4394; BACKLOG 303, 443, 450, 462-465. **Not read:** the X425 kit itself. Its folded set was taken from the X425 STATUS "Fixed:" line and VERDICT-X425-A's "Round 1's Minors" section.

## Facts re-measured (instrument; control)
- **Main by GET:** `46522dcb28021c1a1ffbdf882fd57670449430db`. This is PR 286, merged 2026-12-10T03:03:43Z. 0 open PRs.
- **Records files:** CLARIFICATIONS and BACKLOG hash exactly to R447's after-values (`6005034d...`, `fc1a5f3f...`). So nothing has been filed since R447. The next free numbers are C-382 and item 466.
- **Highest Jira key in BACKLOG:** OXPD2-116. Pattern counts: `OXPD2-11[7-9]` 0, while `OXPD2-12` matched 7 times, all of them older two-digit keys. Jira itself was NOT queried.
- **Lines read on raw GET at main:**
  - PPS :483, :681, :702, :704, :722, :797, :813, :825.
  - `HubFrame.cs:43`; `PanelAssets.cs` :12-15, :29-37.
  - `UniversalPrintLayout.cs:35`; `UniversalPrintRoutes.cs` :97, :163; `HeldJobsPage.cs` :60-67, :99.
  - `PanelSessions.cs:30`; Server README :63 and its 330 s lines; test lines PT:741 and MT:593.
- **Line widths** (awk length): PPS:483 130, Panel README:69 124, PSP:274 243, PSP:368 275, Hub README:44 217.
- **02_architecture.md** (working copy): :372 holds "not cookies" (count 1); :1321 holds "not built".

## FOUND (what shaped the kit)
1. **Overlap, so nothing is filed twice.**
   - B2968 gap 2 (no absolute cap) is already item 443's clause "an absolute panel lifetime" (OXPD2-100), so the default is a Note on 443 (Q-2).
   - B2968's stale README line (330 s against 180 s) is already item 462 (Jira none by its own choice), so the default is a Note on 462 (Q-3). Its README lines have moved to 364, 377 and 892-895.
   - Item 303 already holds the Universal Print row-and-ticks form. The commission's `job` defect is a different mechanism (the script drops the submitter), so it becomes new item 472 and 303 gets a Note.
2. **X424 Minors that X425 did not fold:** B m3 (the long doc lines) and the rest of A m1 (`formaction`, `formmethod`, `form=`). They are folded into items 471 and 469. B M1 is recorded as closed, quoting B2973B try 1.
3. **X421 FOR TUESDAY:** none of these becomes a new item.
   - 1 is answered by B2968.
   - 2 is fixed by PR 286; the retest belongs to X426.
   - 3: the button name is already at CLARIFICATIONS :4144.
   - 4-6 are operational.
4. **Card `datasec-oxpd-test2-signin-clicks-1210`:** ruled b, "Give our OXPd login the right". It carries no note, and its ruled_ts is 09:44:48.
   - The board row and the card label are byte-equal, and the label and detail appear verbatim in the frozen C-382.
   - I judged it a ruling for the records, in the same family as C-367 and C-369 (lab-tenant taps), and drafted C-382. Q-1 b drops it.
   - **For Tuesday:** option b widens the OXPd agent login's rights in the lab tenant. Workspace rule 4 says an agent never requests or restores broader rights. Kam's tap is the authority for this, but the kit records only the tap and does not say whether the role or permission was assigned.

## Plan in the kit
- **C-382.**
- **7 Jira creates** (466, 467, 468, 472, 474, 475, 476). The predicted keys are OXPD2-117 to OXPD2-123 (PREDICTED).
- **Items 466-476** (11 items).
- **Notes** on 303, 443 and 462.
- **Partition:** only CLARIFICATIONS, BACKLOG at the root, the lane and STATUS. A breach to "fix" 476 or 462 is a STOP.

## D-decisions
- D1 **Size:** 10235 B, inside 10 KB (10240) by 5 bytes. The 1 KB of frozen C-382 text forced cuts elsewhere.
- D2 **No launch line**, as in R447's kit after the D1 of report B2960. Tuesday writes one with `BRIEF_SEAT_LEVEL=opus` (OXPd CLAUDE.md line 7; models_latest opus = claude-opus-5-5).
- D3 **No REFUSE line on X425's READY.** The commission did not require it and main already holds PR 286.

## Deviations
- The commission names `fleet/decision_queue.sh`. That file does not exist; the tool is `2_Project_Files/tools/decision_queue.sh`. I read its header, then used `show` only.
- The board read used `KAM_READ_MARKER` pointed at scratch. Tuesday's `fleet/state/kam_read_tuesday` mtime stayed at 14:22.
- `stamp_check.py --init <kit>` (the commission's order) failed with rc 1 and wrote nothing. I re-ran it as `<kit> --init`, per the tool's docstring.
- Two hooks refused commands before they ran:
  - The zsh `=====` hook.
  - The no-rm hook, on an attempt to delete my own scratch copy `main/README.md`, which was overwritten by three same-named fetches. I refetched under distinct names. The stray copy is left in scratch and unused.

## UNMEASURED
- Jira: the label set OXPD2-108..116 is RELAYED from R447, and the phrase searches were not run.
- The pane list was not read.
- X419's owned paths were not re-read; the kit relies on the commission's partition.

## Outside the fences
None crossed:
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- No git verb, `.env` or `3_Access_Keys` was opened.
- No Jira, mail or board writes.
- Nothing was written under `!CODING`.

DRAFTER B2976: DONE
