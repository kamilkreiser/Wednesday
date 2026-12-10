From Tuesday, Datasec / OXPd_2, commission B3001. **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = by drafter B3001; **RELAYED** = a STATUS, verdict, report or handover.

# BRIEF B3001A | SEAT-R452 (records), OXPd 2: PR 290 landed (ticks), round-2 gate Infos, the evening's words

**Outcome.** CLARIFICATIONS (C-388), then BACKLOG in ONE write: ticks 477-481 (each if Step 3 holds), an Evidence line on 461, items 492-495, relayed 426, 178, 385 ticked only if met. Jira per S7. **NO CODE/TEST/README/CONTRACT/DESIGN BYTE, NO GIT VERB but `ls-remote`, NO GitHub write, printer, Azure or history.md.** Per file as R451 (`cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R451>/r451_prove.py`).

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `<lane>` = `<project>/.tools/b3001a-r452`; `<R451>` = `<project>/.tools/b2993a-r451`; `<R449>` = `<project>/.tools/b2985a-r449`. CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md`. STATUS `<B>/2026-12-10_B3001A_R452_STATUS.md`. Verdicts (Python substring checks only): `<T>/2026-12-10_B2998_verify/VERDICT-X436-A.md`, `-B.md`. `<M>` = main `f66bed94546bdd586fe656365bc5563e577cfae3`. File aliases at `<M>`: EP `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, OP `.../Action/Oxpd1ActionOperations.cs`, TY `.../Action/Oxpd1ActionTypes.cs`, SG `.../Action/IOxpd1ActionSignature.cs`, SR `.../Security/Oxpd1ResponseSigner.cs`, SM `.../Security/README.md`; ET, PW, NF = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/` `ActionEndpointTests.cs`, `ActionPayloadWriteTests.cs`, `ActionSeamFaultTests.cs`.

## READ WHOLE (`wc -c` at drafting, see report)
This kit; `<project>/CLAUDE.md`; `<B>/2026-12-10_B2993A_R451_STATUS.md`.

## MEASURED AT DRAFTING 21:31-21:35 (sha256 first 16; re-measure; a move STOPs only per REFUSE)
- CLARIFICATIONS `278fce537d2c0168` 4436 lines, top C-387 (:4432); BACKLOG `9253d5b951e802c6` 3915 lines, top 491 (:3891) (R451's after-hashes). R451's last line starts `READY B2993A-R451: C-386 C-387`. `r451_prove.py` `d930ee38674759b7`.
- GET pull request 290: closed, merged true, 2026-12-10T10:16:30Z, merge `<M>`, head e52ac6be (`b2992a/x436-oxpd1-action-x434-fix`); `<M>` one parent 3a52f970, tree da8c3d97 = e52ac6be's (verdict lines hold at `<M>`); check-runs 7 of 7 success; `ls-remote` main = `<M>`.
- At `<M>` by raw GET (the lines Step 5 cites): ET:549 N20 renamed; EP:14-15, :51-53 summaries; the filter at EP:101, :180, :196, :257; P02-P05 PW:48, :83, :100, :121; F01, F02, F05 NF:21, :36, :79; OP:32-38; TY:124; SR:63; SM:44, :71-72; SG:14-20 say nothing of a throw but Sign's.
- Not in the records (`grep -o -i -F`, CLAR/BACKLOG): `as much work in parrallel`, `mSeamOceAlways`, `witness that its race`, `seam's contract`, `f66bed94`, `pull request 290`, `store rule` each 0/0 (control `restyle` 18/41).

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Clocks by `date`. Jira only through the project's own credentials by NAME (never print or copy a value).
0. `date`; REFUSE AT ONCE; STATUS line 1 `RECORDS B3001A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-10_B3001A_R452_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK.** Grep CLARIFICATIONS, BACKLOG, history.md for `r452|b3001` (0 expected); re-measure MEASURED incl. pull request 290 (never "merged" unless GET says `merged: true`) and main. If S7 WRITE: search Jira OXPD2 for each new subject first.
2. **Partition (STOP-class).** `tmux list-panes -a` logged before each write; per S3.
3. **Proof.** Python: C-388's span == S1's; each frozen span below found once in its verdict. Then each tick's cited file:line by raw GET at main, text checked, recorded in STATUS. A failed check: NOT ticked (record why). Unequal spans: STOP.
4. **C-388** after C-387, verbatim (`/` marks a paragraph break):
   `## C-388` / `The product owner's words on the pace of the build, given at the coordinator's terminal on 2026-12-10 shortly after 20:28 (the time of the coordinator's note line before them), as recorded by the coordinator from the terminal, written by the records pass of 2026-12-10: "keep going with the OXPd build as many agents as possible.  as much work in parrallel as its safe and logical".` / `The coordinator's reading, nothing wider: as his words of 2026-11-27 (C-94, "use as many agents as possible."), the build's lanes run in parallel where their paths do not overlap and the order is safe; what runs next is the coordinator's to plan.`
5. **BACKLOG**: ONE write. Ticks: the item line's `- [ ]` becomes `- [x]` and a last line `    - Closed: ticked in place by the records pass of 2026-12-10, at main f66bed94 (pull request 290): <met how, file:line at main>. Jira: <S7>` in 424's form. New items in 491's form (Where, Symptom quoting the verdict, Why deferred, Fix shape, Source, Jira, Discovered). Spans frozen; prose the seat's.
   - **477** met by its Fix shape: ET:549. **478**: EP:14-15 and EP:51-53. **479**: P02 (PW:48, seam on). **481**: OP:32-38, TY:124; P04, P05 pin it.
   - **480** met: the filter at EP:101, :180, :196, :257; cells P03, F01, F02, F05. Its Closed line carries the gate's caveat, spans (VERDICT-X436-A): "Records: 480 can be ticked with this line.", "which pre-parse cannot have" (EP:228-232 outside a catch, DERIVED unreachable; the seam fault logs no label). Jira OXPD2-124 per S7.
   - **461**, Evidence line (484's form, after Discovered; Q-2): (1) SR:63, SM:44; (2) SM:71-72; (3) the M9 note stays owed.
   - **492** seam catch's live-token cancellation unpinned at verify and bind. Where EP:101; NF:79-90 pins only Sign. Spans (VERDICT-X436-B): "The seam catch's request-token half is unpinned at verify and bind.", "Not a defect; the summary's claim rests on the code". Source "the gate of pull request 290, round 2, reader B's I1". Fix shape: F05's shape with the throw at verify.
   - **493** P05 does not prove its race ran. Where PW:121-168. Spans: "P05 has no witness that its race ran", "on a starved runner (flipper never scheduled) its GREEN is vacuous". Source "... reader B's I2". Fix shape: two counters, both above 0.
   - **494** a handler mutating its element while `Operation` copies it gives a NullReferenceException, answered 500 (EP:180); same at the base. Where OP:32. Spans: "XLinq is not thread-safe", "Same class at BASE". Source "... reader B's I4". Record only.
   - **495** seam contract: a malformed signature header answers false, not a throw. Where SG:14-18; EP:101-104. Spans: "A real seam should answer false, not throw, for a malformed signature header", "worth one line in the seam's contract". Source "... reader B's I5".
   - **Relayed candidates (verify at main; tick only if the item's own closing text is met, else record why in STATUS):** 426 (MEASURED: `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` :23 summary, C21 :586 six shapes, C22 :623); 178 (its tenant-run points cannot be met by code: expect NOT ticked); 385 (matrix lines 14, 258, 286; tick only with a record of the matrix program's check after it). **466: untouched.**
   - **Not filed (why, in STATUS):** B I3 (PR body); A Infos 1, 3-7 (no owed work, or 490's class).
6. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, NOT RUN, DEVIATIONS. **LAST LINE**: `READY B3001A-R452: C-388 | items 492 to 495 | ticked <list> | 461 updated | jira <none or keys> | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | `HANDOVER B3001A: ...`.
7. **Context** 70%: no new step; 75%: `<B>/..._B3001A_R452_HANDOVER.md`.

## SCAN (every added text, before each write)
FORBID of `<R449>/r449_records.py` lines 27-29 plus `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires); added bytes ASCII 32-126 and newline. A hit: STOP. (No board receipt id in the records: hyphen-hex rule.)

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`; S6/S7 neither HOLD nor WRITE.
- R451 STATUS last line not `READY B2993A-R451:`...; CLARIFICATIONS or BACKLOG sha256 not S8's; CLARIFICATIONS holds `## C-388`, or BACKLOG `492.`; a `<B>`/`.tools` name with b3001a or r452 (case-blind); pull request 290 not merged true; past S5; a pane S3 does not allow. NOT a refusal: main moving past `<M>` (record it; ticks cite `<M>`).

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-10_B3001A_R452_*`, CLARIFICATIONS, BACKLOG; Jira if S7 WRITE. **Beside (two-sided; none writes 1_Project_Definition text or BACKLOG):** Datasec/OXPd2-X437 (Lane B: Server, Entra src and tests), Datasec/OXPd2-X438 (Lane H: Graph app modules' src and tests), Datasec/OXPd2-X440 (lab deploy: own lane and STATUS); tool cut B2999 (Tuesday's tree only). Not yours: `src/`, `tests/`, READMEs, `contracts/`, `Design/**`, 02/03, history.md, GitHub, board, mail. **Foreseeable breach: fixing 492-495, editing 466 or 02/03. Any other edit: STOP.** Temp beside target, `os.replace`; `cmp` prefix to before-copy. Never open `3_Access_Keys/` or `.env`.

## Questions with defaults
- **Q-1** Jira: a = none; b = a comment on OXPD2-124 naming the tick, no transition. **Q-2** 461: a = Evidence line, not ticked ((3) stays owed); b = tick. **Q-3** C-388: a = file it, the words only; b = none. **Q-4** history.md: a = none.

## Stamp
- (S1) STAMP (and C-388's span as Tuesday recorded it from the terminal): stamped by Tuesday s536 after the 21:38:40 date read. C-388's span is exactly the text in Step 4's quotes, "keep going with the OXPd build as many agents as possible.  as much work in parrallel as its safe and logical" (two spaces after 'possible.'); Tuesday grep -c -F of it: NEXT-PICKUP-TUESDAY.md 1, this kit 1.
- (S2) Q-ANSWERS (Q-1 to Q-4): Tuesday's rulings: Q-1 a (no Jira), Q-2 a (461 Evidence line, not ticked), Q-3 a (file C-388, words only, no receipt id), Q-4 a (no history.md). Also: no BACKLOG item for the lab deploy tool's store rule (drafter Q-5 a); 490 and 491 untouched (drafter Q-6 default).
- (S3) PANES (OXPd panes allowed beside: Datasec/OXPd2-X437, -X438, -X440): allowed beside: %2173 'OXPd_2 lane B phone signin' (X437), %2176 'OXPd lane H graph app modules' (X438). %2179 (X440) READY 21:37:37 and CLOSED by Tuesday at 21:38: if it is present again, STOP. Host-titled bash shells (%1519, %1520, %2174-%2181 at drafting) and Tuesday %0 are not seats. Any other OXPd pane: STOP.
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): opus (the newest Opus; line 7 read by Tuesday 21:38:28).
- (S5) LATEST START AND HARD STOP (AEDT, absolute): latest start 2026-12-10 22:30; hard stop 2026-12-11 00:30 (write the HANDOVER at the hard stop if not READY).
- (S6) RECORDS (HOLD or WRITE): WRITE
- (S7) JIRA (HOLD or WRITE): HOLD
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, `r451_prove.py`), main and pull request 290 by GET: Tuesday 21:38:28-21:38:40: CLARIFICATIONS 278fce537d2c0168, BACKLOG 9253d5b951e802c6, r451_prove.py d930ee38674759b7 (all equal to MEASURED); main f66bed94546bdd586fe656365bc5563e577cfae3 by `gh api -X GET .../git/ref/heads/main` (Tuesday's own ls-remote has no key for this repo; the seat uses the project's); pull request 290 merged true, merge f66bed94..., 2026-12-10T10:16:30Z.

READ-WHOLE-BY-TUESDAY: DONE
