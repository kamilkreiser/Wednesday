From Tuesday, Datasec / OXPd_2, commission B3006. **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = by drafter B3006; **RELAYED** = a STATUS, verdict, report or handover.

# BRIEF B3006A | SEAT-R453 (records), OXPd 2: PR 291 landed (progress, no tick), X437 round-1 verdicts, item 466's status

**Outcome.** BACKLOG in ONE write: Note lines on 132, 169, 193, 202, 437, 462, 463, 466; new item 496. **No CLARIFICATIONS write** (the board words of 20:16:41 are C-386, MEASURED). **No tick.** Jira per S7. **NO CODE/TEST/README/CONTRACT/DESIGN BYTE, NO GIT VERB but `ls-remote`, NO GitHub write, printer, Azure or history.md.** Per file as R452 (`cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R452>/r452_prove.py`).

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `<lane>` = `<project>/.tools/b3006a-r453`; `<R452>` = `<project>/.tools/b3001a-r452`; `<R449>` = `<project>/.tools/b2985a-r449`. CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md`. STATUS `<B>/2026-12-10_B3006A_R453_STATUS.md`. Verdicts (Python substring checks only): V8A = `<T>/2026-12-10_B3002_verify/VERDICT-X438-A.md`; V7A, V7B = `<T>/2026-12-10_B3003_verify/VERDICT-X437-A.md`, `-B.md`. `<M>` = main `087be3f3ba9b8251d806ed97f546a18bd657afbf`; `<H>` = X437's unlanded head `a76762cd833206c7e8e7a7d1845348774310b921`. At `<M>`: MF `src/Datasec.Suite.OneDrive/MyDriveFiles.cs`, MB `.../MyDriveBrowser.cs`, ODR `.../README.md`; SB `src/Datasec.Suite.SharePoint/SharePointBrowser.cs`, SPR its README; TR `src/Datasec.Suite.Teams/README.md`; FT, ST, TU = `tests/Datasec.Suite.OneDrive.Tests/FileTests.cs`, `tests/Datasec.Suite.SharePoint.Tests/SharePointTests.cs`, `tests/Datasec.Suite.Teams.Tests/TeamsUploadTests.cs`; PP, PL = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, `PhoneLink.cs`; AH `.../AgentHandlers.cs`.

## READ WHOLE (`wc -c` at drafting, see report)
This kit; `<project>/CLAUDE.md`; `<B>/2026-12-10_B3001A_R452_STATUS.md`.

## MEASURED AT DRAFTING 23:27-23:30 (sha256 first 16; re-measure; a move STOPs only per REFUSE)
- CLARIFICATIONS `45fd536852ae9667` 4442 lines, top C-388; BACKLOG `05754489b219a6b9` 3955 lines, top 495 (R452's after-hashes). R452's last line starts `READY B3001A-R452: C-388 | items 492 to 495 | ticked 385 426 477 478 479 480 481 | 461 updated | jira none`. `r452_prove.py` `d930ee38674759b7`.
- GET pull request 291: closed, merged true, 2026-12-10T11:17:57Z, merge `<M>`, head 73a0af43; `<M>` one parent f66bed94, tree f3f997b8 = 73a0af43's; check-runs 7 of 7 success; main = `<M>`; open PRs 0. Branch b2994a at 23:30 = 277a23b9 (the fix round's commit on `<H>`, 2 paths; not landed).
- At `<M>` by raw GET: MF:141 `if (entry.Size != length)`, MF:99 and ODR:77-78 (no size refused); MF:187 the download still takes a sizeless item; ODR:47-48, SPR:141-142, TR:147-148 (429/503 not sent again); MB:12-14 four forms = MB:267-275; ODR:5 "Nothing else."; SB:158 IsNullOrWhiteSpace; SPR:44-45; SB:131-133 still "absent or empty"; cells FT:138-140 F07 nosize, FT:320 F15, ST:146-148 S06 absentweb/blankweb, ST:449 S17, ST:464 S18, TU:244 U12. AH:85 `FromSeconds(330)`. PP:37-42 MaxSpent 16, PP:262 counts Away and Matching only, PP:35 MaxHeld 32; PL:346-359 time-outs end Expired; PL:244-247 TryHold returns the state unchecked once not Away.
- In the records (`grep -o -i -F`, CLAR/BACKLOG): `Build as much of the apps` 1/0 (C-386, CLAR:4428); `MaxSpent`, `TooManyPending`, `pull request 291`, `087be3f3`, `a76762cd` each 0/0; `r453|b3006` 0/0.

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Clocks by `date`. Jira only through the project's own credentials by NAME (never print or copy a value).
0. `date`; REFUSE AT ONCE; STATUS line 1 `RECORDS B3006A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-10_B3006A_R453_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK.** Grep CLARIFICATIONS, BACKLOG, history.md for `r453|b3006` (0 expected); re-measure MEASURED incl. pull request 291 and main (moved: name the PR in STATUS; Notes still cite `<M>`). If S7 WRITE: search Jira OXPD2 first.
2. **Partition (STOP-class).** `tmux list-panes -a` logged before each write; per S3.
3. **Proof.** Python: each frozen span below found once in its verdict; each Note's cited file:line re-read by raw GET at `<M>` (or `<H>` where named) and recorded. A failed check: drop that clause, say why.
4. **No C-entry.** Re-run `Build as much of the apps` in CLARIFICATIONS (expect 1, at C-386) with control `keep going with the OXPd build` (expect 1); a 0: STOP q.
5. **BACKLOG**, ONE write. Notes in 437's form (`    - Note: added by the records pass of 2026-12-10 (this item is not ticked): ... This item's clause is not met at main; it stays open`), after the item's last line. Spans frozen; prose the seat's.
   - **169** PR 291 met the upload half (MF:141, MF:99, ODR:77-78; F07 nosize FT:138-140). Open (V8A "Still open: the download half"): MF:187 and the rest of the item.
   - **202** met for the upload-session POSTs and SharePoint's fields PATCH (F15 FT:320, S17 ST:449, S18 ST:464, U12 TU:244; ODR:47-48, SPR:141-142, TR:147-148). Open (V8A "Still open: the identity store's card-collection PATCH"), and item 201.
   - **193** met: no cell for an absent address (S06 absentweb ST:146) and white space (SB:158, SPR:44-45, blankweb ST:147). Open: "a stored answer with two size members is read by its last one", dot ids (C-122), pointers to 180, 186, 169. SB:131-133 still says "absent or empty" (V8A "The sentence is still true, but it is now narrower than the code."): "comment fix in flight (Lane H part 2)". No new item for it.
   - **132** met: MB:12-14 names the four forms (= MB:267-275). Open (V8A "Still open: the README opening's narrow"): ODR:5, next-link bound, repeat check, query options, dot ids, the old branch.
   - **462** (V7A "It is half-met (comment and README)."): AH:85 still 330 s at `<M>`; at `<H>` the comment names the lab's 180 s, value unchanged; the README half is in the fix round. Not landed.
   - **463** (V7A "The code is met, but the item reads"): `<H>` reads the state once in Pick; no cell pins it. Not landed.
   - **437** (V7B, measured at `<H>`, not landed): "The key check at S/PhoneLink.cs:256 is skipped once a link is not Away"; at `<M>` a racing callback without the key cookie is shown the number; at `<H>` an empty 400, the guard "makes that harmless".
   - **466** one Note: "awaiting the product owner's ruling". No option text, no tick, Jira untouched.
   - **496** (new, 495's form: Where, Symptom, Why deferred, Fix shape, Source, Jira, Discovered): phone sign-in: expired phone links keep their pending Entra sign-in, so the phone table can hold 32, not 16. Where PP:37-42, PP:262, PL:346-359 at `<M>`. Spans (V7B): "The phone table's bound on started Microsoft sign-ins is not 16.", "starving the agent's sign-in (TooManyPending)", "no printer page polling, so low". Pre-existing, low. Source "the gate of the phone sign-in server's fix round 1, reader B's m1". Fix shape: count spent links until their pending sign-in ends, or cancel it at Expired. See also 448.
   - **Not filed (why, in STATUS):** the SB:131-133 Minor (no item, above); V7A Minor-1 and Info-1 (the fix round's); V7B i2-i9 (no owed work); nothing of X437 ticked (not landed).
6. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B3006A-R453: no C-entry | item 496 | notes 132 169 193 202 437 462 463 466 | ticked none | jira <none or keys> | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B3006A: ...`.
7. **Context** 70%: no new step; 75%: `<B>/..._B3006A_R453_HANDOVER.md`.

## SCAN (every added text, before the write)
FORBID of `<R449>/r449_records.py` lines 27-29 plus `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires); added bytes ASCII 32-126 and newline. A hit: STOP. No seat id (X/R numbers) and no branch name in the records.

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`; S6/S7 neither HOLD nor WRITE.
- R452 STATUS last line not `READY B3001A-R452:`...; CLARIFICATIONS or BACKLOG sha256 not S8's; BACKLOG holds `496.`; a `<B>`/`.tools` name with b3006a or r453 (case-blind); pull request 291 not merged true; past S5; a pane S3 does not allow. NOT a refusal: main moving past `<M>`.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-10_B3006A_R453_*`, BACKLOG; Jira if S7 WRITE. CLARIFICATIONS read only. **Beside (two-sided; neither writes 1_Project_Definition text or BACKLOG):** Datasec/OXPd2-X443 (X437 fix round: Server README and Oxpd1/PhoneLinkRoutes.cs on b2994a), Datasec/OXPd2-X442 (Lane H part 2: OneDrive, SharePoint, Identity, AdminApi/UniversalPrint src, READMEs, tests). Not yours: `src/`, `tests/`, READMEs, `contracts/`, `Design/**`, history.md, GitHub, board, mail. **Foreseeable breach: fixing 496 or SB:131-133, ticking any item. Any other edit: STOP.** Temp beside target, `os.replace`; prefix check to before-copy in Python. Never open `3_Access_Keys/` or `.env`.

## Questions with defaults
- **Q-1** Jira: a = none; b = a comment on OXPD2-115 (463) naming the Note. **Q-2** 437's Note: a = file it now (measured at `<H>`); b = wait for landing. **Q-3** history.md: a = none.

## Stamp
- (S1) STAMP: Tuesday s537 at 23:32 (Opus 5.5). Kit and B3006 report read whole with the Read tool. Who-decided: no product-owner claim beyond C-386 (his board words, already filed) and item 466's 'awaiting the product owner's ruling'. Re-measured by Tuesday: C-386 at CLARIFICATIONS:4428 holds the 20:16:41 words (grep -F 'Build as much of the apps' 1 hit), so no C-entry is right. Main 087be3f3 unchanged; X442 and X443 are not landed and nothing of theirs is ticked. 193's Note says 'comment fix in flight (Lane H part 2)', as Tuesday's commission ruled.
- (S2) Q-ANSWERS (Q-1 to Q-3): Q-1 a (Jira none). Q-2 a (file 437's Note now, measured at <H>, marked not landed). Q-3 a (no history.md).
- (S3) PANES (OXPd panes allowed beside: Datasec/OXPd2-X443, -X442): Allowed beside: Datasec/OXPd2-X443 (pane %2185) and Datasec/OXPd2-X442 (pane %2188); both told by ANSWER-1 (tuesday/briefs/2026-12-10_B3005A_X443_ANSWER-1.md, ..._B3004A_X442_ANSWER-1.md, taps rc 0) that R453 is allowed beside them. Host-titled shells (bash, no OXPd2 name) are not OXPd panes. Any other OXPd2 pane: STOP q.
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): claude-opus-5-5 at opus level (models_latest.json 2026-12-10 23:19:28); 7d gauge 57%.
- (S5) LATEST START AND HARD STOP (AEDT, absolute): latest start 00:30 AEDT 2026-12-11; hard stop 01:45 AEDT 2026-12-11.
- (S6) RECORDS (HOLD or WRITE): WRITE (BACKLOG only, one write, as THE WORK Step 5).
- (S7) JIRA (HOLD or WRITE): HOLD.
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r452_prove.py`), main and pull request 291 by GET: re-read by Tuesday at the stamp: CLARIFICATIONS 45fd536852ae9667, BACKLOG 05754489b219a6b9, r452_prove.py d930ee38674759b7 (= MEASURED); main 087be3f3ba9b8251d806ed97f546a18bd657afbf and pull request 291 merged true, merge 087be3f3 (gh GET).

READ-WHOLE-BY-TUESDAY: DONE
