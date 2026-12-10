From Tuesday, Datasec / OXPd_2, commission B3028. **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = by drafter B3028; **RELAYED** = a STATUS, verdict, report or handover.

# BRIEF B3028A | SEAT-R455 (records), OXPd 2: pull requests 292 and 293 landed; sweep and lane notes

**Outcome.** BACKLOG in ONE write: ticks 433, 437, 438, 464, 202, 203, 205; Notes on 17, 20, 50, 132, 169, 191, 193, 246, 252, 266, 415, 456, 462, 463, 483. **No new item. No CLARIFICATIONS write. No Jira write** (S7). **NO CODE/TEST/README/DESIGN/RUNBOOK BYTE, GIT VERB, GitHub write, printer, Azure or history.md.** As R454: `cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R454>/r454_prove.py`.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `<lane>` = `<project>/.tools/b3028a-r455`; `<R454>` = `<project>/.tools/b3027a-r454`; `<R449>` = `<project>/.tools/b2985a-r449`. BACKLOG = `<project>/BACKLOG.md`. STATUS `<B>/2026-12-11_B3028A_R455_STATUS.md`. Verdicts (Python substring checks only): V37A, V37B = `<T>/2026-12-10_B3003_verify/VERDICT-X437-A.md`, `-B.md`; V43 = `<T>/2026-12-10_B3007_verify/VERDICT-X443.md`; V42A, V42B = `<T>/2026-12-10_B3008_verify/VERDICT-X442-A.md`, `-B.md`; V44 = `<T>/2026-12-11_B3014_verify/VERDICT-X444.md`; SW = `<T>/2026-12-10_B3010_OXPD-LANE-SWEEP.md`; R13, R19 = `<T>/2026-12-11_B3013_DRAFTER-REPORT.md`, `_B3019_`. `<M>` = main `244ec064bad2632746f70645023d2b939e1177c8`.

## READ WHOLE (`wc -c` at drafting, see report)
This kit; `<project>/CLAUDE.md`; `<B>/2026-12-11_B3027A_R454_STATUS.md`.

## MEASURED AT DRAFTING 07:04-07:08 (sha256 first 16; re-measure; a move STOPs only per REFUSE)
- CLARIFICATIONS `45fd536852ae9667` 4442 lines, top C-388; BACKLOG `3bc5031778ebf091` 4003 lines, top 498 (R454's after-hashes). `r454_prove.py` `d930ee38674759b7` (= r453's). `r449_records.py` `60e550f23b789615`.
- GET: pulls 292, 293 merged true, merges 70711e0b (2026-12-10T12:59:17Z), 6ca09c66 (13:32:43Z); main = `<M>`; open PRs 0; check-runs at `<M>` 7 of 7 success. PR 292's body has NO Records line; PR 293's reads "Records: meets points of BACKLOG items 169, 193, 132, 202, 203, 205 and 191".
- In BACKLOG (`grep -c -i`): `pull request 292` 0, `pull request 293` 0, `70711e0b` 0, `6ca09c66` 0, `r455|b3028` 0 (control `OXPD2-55` 21). Items 19, 22, 23 ticked; 20, 21 open.
- At `<M>` by raw GET (S = `src/Datasec.Suite.Server/Oxpd1/`): PL = S/PhoneLink.cs :239 three-argument TryHold, :245 the `took` form, :275 `took = true`; PR = S/PhoneLinkRoutes.cs :155-160 Matching and not took: 400; PS = S/PanelPhoneSignIn.cs :171 one Pick read, :172-174 Waiting; ES = Entra `EntraSignIn.cs` :145 the check, :147 Cancel; AH = S/AgentHandlers.cs :84 names 180 s, :86 still 330; server README :364, :895-896 both panel-session paths. Cells: C27, C28 `PanelPhoneSignInCellTests.cs:849`, :864; PL11, PL12 `PhoneLinkRouteCellTests.cs:433`, :464; M14 `PanelPhoneMatchCellTests.cs:436`; E30 `EntraTests.cs:173`.
- MF = OneDrive `MyDriveFiles.cs` :180-183 sizeless refused, :192; ODR = OneDrive README :5, :47-49, :82-84, :111; SPR = SharePoint README :143-144; SB = `SharePointBrowser.cs:132-133`; IR = Identity README :66-67; UPR = UniversalPrint README :82-83, :100-102, :103, :104, :105, :106, :107-108; E13 `EnrolTests.cs:170`, D12 `DeviceTokenMessagesTests.cs:285`, F11 nosize `FileTests.cs:201`. MB:12-13 names the four forms.
- 456: N13, N24 (`ActionEndpointTests.cs:427`, :634) assert 401, seam saw verify only; no cell sees the static parse (`Oxpd1ActionEndpoint.cs:112`). 483: Security README :40-43 names no Envelope attribute value; the code checks it (`Oxpd1SoapBodyNormaliser.cs:69`).
- 17: `build/repo_rules.py` :56-57 R7 (NUL); :456 the R5 hash half NOT RUN note. 20, 50: `<project>/SETUP_RUNBOOK.md` names no squash_scan, line 75 "owed line 20".
- 246: `ScanRoutes.cs:472-483` TryOpen Ended when not live (`PanelRoutes.cs:395-396`); :22-24 the 413 "left as it is". 252(6): `GraphClient.cs:536-551` token-source failure is Unauthorized; `PanelRoutes.cs:527-529` 503. 266: N24 `PanelSignOutDeviceTests.cs:215`. 415: DO01-DO05 `PanelDeviceOptionsReaderTests.cs:53-133`; no Open caller of PanelJobDrafts (R19, RELAYED).

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Clocks by `date`.
0. `date`; REFUSE AT ONCE; STATUS line 1 `RECORDS B3028A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-11_B3028A_R455_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK.** Grep BACKLOG, CLARIFICATIONS, history.md for `r455|b3028` (0 expected); re-measure MEASURED incl. main (moved: name the PR in STATUS; text still cites `<M>`).
2. **Partition.** `tmux list-panes -a` logged before the write; per S3.
3. **Proof.** Python: each quoted span below found once in its verdict; each cited file:line re-read by raw GET at `<M>`. A failed check: drop that clause, say why.
4. **BACKLOG**, ONE write. Ticks: `- [ ]` to `- [x]`, then `    - Closed: ticked in place by the records pass of 2026-12-11: ...` after the item's last line. Notes: `    - Note: added by the records pass of 2026-12-11 (this item is not ticked): ...`. Prove in two stages (before -> ticks-only, ticks-only -> after; R454's DEVIATIONS), prover unedited. Spans frozen; prose the seat's.
   - **433, 437, 438, 464 Closed** (pull request 292, 70711e0b): 433 C27, C28 (V37A "433: closes."); 437 PL:245-275, PR:155-160, PL11 ("437: closes."); 438 PL12 ("438: closes."); 464 ES:145-147 on both routes, M14, E30 ("464: closes.").
   - **462 Note**: comment AH:84 and README :364, :895-896 met; value AH:86 still 330 (V37A "462: does NOT close"; V43 "Round 1's records notes stand: 462 does not close by its own text (value still 330 s), 463 has no cell."). **463 Note**: PS:171 one read; no cell (V37A "463: does NOT close."; PR 292's body: the cell "needs a seam").
   - **202, 203 Closed** (pull request 293, 6ca09c66): 202 IR:66-67, E13 (V42A "202: the last module point"); 203 UPR:100-102, D12 (V42A "203: its own clause is").
   - **205 Closed** (S2 Q-1): each named limit of its line 1586 written at `<M>`: UPR:82-83, 103, 104, 105, 106 (V42A "every named limit of its line 1585 is now written"; 1585 then, 1586 now). The Not built list stays the later slices' (outside its close).
   - **169, 193, 191, 132 Notes** (V42A "Met in part (stays open):"): 169 MF, ODR:82-84, 111, F11 met; time-out, allocation, host, header open. 193 SPR, SB met; dot ids, pointers 180, 186 open. 191 UPR:107-108 met. 132 ODR:5, 47-49 met (V42A Info 2 already met, MB:12-13); plus V44 "Info 1: a query value's case is also requested once more by the code and is not named".
   - **456 Note** (SW DONE-BUT-OPEN, NOT met at source): no cell reads the parse; N13, N24 as MEASURED; OXPD2-110 untouched. **483 Note** (SW DONE-BUT-OPEN, NOT met): no README line names an Envelope's own attribute value.
   - **17, 20, 50 Notes** (R13): 17 R7 landed, no build owed; the R5 hash half stays off runners (C-3, C-11). 20 runbook line 75 and the flagged-message decision open. 50 items 19, 22, 23 ticked, 20, 21 open; runbook line owed.
   - **246, 252, 266, 415 Notes** (R19 Q3 a): 246 (1) answered, (3) by design, (2), (4), (5) open. 252 (6) broker half refuted by reading; zeroing, (1), (4) open. 266 (3) met by N24; (1) device run. 415 cells landed; F4 to F6 owed.
   - **Not filed (why, in STATUS):** other Infos of V37B, V42A/B, V44 (no owed work); V37B m1 is item 496.
5. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B3028A-R455: no C-entry | no new item | ticked <list> | notes <list> | jira none | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B3028A: ...`.
6. **Context** 70%: no new step; 75%: `<B>/..._B3028A_R455_HANDOVER.md`.

## SCAN (every added text, before the write)
FORBID of `<R449>/r449_records.py` lines 27-29 plus `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires); added bytes ASCII 32-126 and newline. A hit: STOP. No seat id and no branch name in the records.

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`; S6 neither HOLD nor WRITE; S7 not HOLD.
- CLARIFICATIONS or BACKLOG sha256 not S8's; BACKLOG holds `499.`; a `<B>`/`.tools` name with b3028a or r455 (case-blind); past S5; a pane S3 does not allow. NOT a refusal: main moving past `<M>`.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-11_B3028A_R455_*`, BACKLOG. CLARIFICATIONS, SETUP_RUNBOOK and Jira read only. **Beside:** Datasec/OXPd2-X449 (Lane S: `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `.../Composition/StoreCertificate.cs`, `src/Datasec.Suite.Server/README.md`, `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs`); **never tick or note 173 or 364.** Not yours: `src/`, `tests/`, READMEs, `contracts/`, `Design/**`, history.md, GitHub, board. **Foreseeable breach: any Jira write, a runbook line, a new item. Any other edit: STOP.** Never open `3_Access_Keys/` or `.env` by hand.

## Questions with defaults
- **Q-1** 205: a = tick (every named limit written); b = Note. **Q-2** 456, 483 (sweep said done, source says not): a = Note; b = tick. **Q-3** Jira named by 456 (OXPD2-110), 463 (-115), 464 (-116), 20 (-21), 50 (-20 to -24): a = no Jira write; b = one comment each. **Q-4** history.md: a = none.

## Stamp
- (S1) STAMP: 07:11 by Tuesday s542. Read whole with the Read tool: this kit and the B3028 report. Checked at source by Tuesday: items 433, 437, 438, 464, 202, 203, 205, 456, 483 open; item 205 starts at BACKLOG:1584 and its Symptom is line 1586 (the line this kit cites); '^499\.' 0 lines, '^498\.' 1 (control); no b3028a/r455 name in .tools. 456 and 483 as Notes, not ticks: the drafter measured their close conditions NOT met at source, against the sweep's word (Q-2 a). Who decided: 205's tick is Tuesday's rule (a) on the drafter's source check of every named limit; no product-owner decision is cited. REFUSE's last-line rule is met by this stamp.
- (S2) Q-ANSWERS (Q-1 to Q-4): Q-1 a (tick 205); Q-2 a (456 and 483 Notes); Q-3 a (no Jira write); Q-4 a (no history.md). All approved by Tuesday.
- (S3) PANES (OXPd panes allowed beside: Datasec/OXPd2-X449): fleet:0 at 07:11:09 (Tuesday s542 list): %0 Tuesday and %2218 Datasec/OXPd2-X449 (titled 'B3019A server panel routes'). Allowed beside: X449 only.
- (S4) MODEL (`<project>/CLAUDE.md`; level opus): claude-opus-5-5, level opus.
- (S5) LATEST START AND HARD STOP (AEDT, absolute): latest start 2026-12-11 07:45 AEDT; HARD STOP 09:45 AEDT.
- (S6) RECORDS (HOLD or WRITE): WRITE
- (S7) JIRA (HOLD): HOLD
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r454_prove.py`, `r449_records.py`), main by GET: re-read by Tuesday s542 by shasum (first 16), just before the 07:11:09 GET: CLARIFICATIONS (1_Project_Definition/CLARIFICATIONS.md) 45fd536852ae9667; BACKLOG 3bc5031778ebf091; r454_prove.py d930ee38674759b7; r449_records.py 60e550f23b789615. Main by GET at 07:11:09: 244ec064bad2632746f70645023d2b939e1177c8.

READ-WHOLE-BY-TUESDAY: DONE
