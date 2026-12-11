From Tuesday, Datasec / OXPd_2, commission B3116 (records lane of B3114-B3117). **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = by drafter B3116 at 02:27:35-02:37:21 AEDT 2026-12-12 (clocks by `date`); **RELAYED** = a STATUS, verdict or ANSWER.

# BRIEF B3116A | SEAT-R460 (records), OXPd 2: BACKLOG new items 522 to 527 (owed records of pull requests 308, 309 and the Action README); and, ONLY if pull request 319 is merged at Step 1, ticks of 502 and 503 with Closed lines, new items 528 to 533 from its gate, and CLARIFICATIONS C-397 (its landing note)

**Outcome.** BACKLOG (ONE write): A3 always; A2 (two ticks + two Closed lines) and A4 only if pull request 319 is merged at Step 1. CLARIFICATIONS (ONE write, only if 319 merged): A1. **If 319 is not merged: CLARIFICATIONS is not written, nothing is ticked, and STATUS carries `A1 A2 A4 HELD: pull request 319 merged=false at <clock>` (Q-1).** SETUP_RUNBOOK not written (hash checked). **NO CODE/TEST/README BYTE, NO GIT VERB, NO GitHub write, Jira, printer, Azure, mail, board or history.md.** `cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R456>/r456_prove.py`. LIGHT: no dotnet, no heavy slot, no test project.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<lane>` = `<project>/.tools/b3116a-r460`; `<R456>` = `<project>/.tools/b3032a-r456`; `<R449>` = `<project>/.tools/b2985a-r449`; `<V>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs` (READ ONLY). CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md`; RUNBOOK = `<project>/SETUP_RUNBOOK.md`. STATUS `<B>/2026-12-12_B3116A_R460_STATUS.md`. `<M>` = main `16066f1a7907f116d255acfae6a6fecd4f98d05f`. `<H319>` = `e3cc1f80e08235dbaa807a656de5ed945077b58e` (pull request 319's head, open at drafting). `{M319}` = the first 8 of pull request 319's `merge_commit_sha`, read by GET at Step 1 and printed, never typed, only if `merged` is true. Every M row is re-read at `<M>`, every H row at `{M319}`, by raw GET (`contents/<path>?ref=<sha>`), whatever main is at Step 1.

## READ WHOLE (`wc -c` at drafting)
This kit; `<project>/CLAUDE.md` (12166 B). The SOURCES are read only for the spans Step 3 proves.

## SOURCES (read only)
- Pull request 319's gate: `<V>/2026-12-12_B3113_verify/VERDICT-X489-A.md`, `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md`; the coordinator's answer to that lane: `<V>/2026-12-12_B3110A_X489_ANSWER-1.md`.
- Lane records: `<B>/2026-12-11_B3057C_X470_STATUS.md` line 26 (pull request 309, FOR RECORDS (a) to (d)); `<B>/2026-12-11_B3057A_X468_STATUS.md` line 23 (pull request 308, FOR RECORDS).
- The Action README's stale lines: the coordinator's wiring kit, design note D6 (RELAYED; item 522 cites the code at `<M>` only).

## MEASURED AT DRAFTING (sha256 first 16; re-measure at Step 1)
- GET 02:28:10: main = `<M>` (committed 2026-12-11T13:39:35Z, #318); open pull requests: 319 only, `merged` false, head `<H319>`, 12 files (all under `src/Datasec.Suite.UniversalPrint*/` and `tests/Datasec.Suite.UniversalPrint.Tests/`). Merged: 308 as 68180453, 309 as 49ed8c93, 312 as 4d170877, 317 as 74582840.
- BACKLOG `1d53f7d04a40ec48` 4239 lines 1410037 B, ends in one LF; highest item 521 (lines 4215-4222, blank 4223, `## The no-hardware work packages and their Jira keys` 4224); `^522\. ` 0 (control `^521\. ` 1); item 502 at lines 4063-4070, 503 at 4071-4078, both `- [ ]`; ticked (`^[0-9]+\. - \[x\]`) 279, open 242. CLARIFICATIONS `71f5752c9e443874` 4494 lines 924956 B, ends in one LF, last heading `## C-396` at 4488; `^## C-397$` 0 (control `^## C-396$` 1). RUNBOOK `5d122ca793533ead`. `r456_prove.py` `d930ee38674759b7`; `r449_records.py` `60e550f23b789615`. (BACKLOG and CLARIFICATIONS equal the last records pass's after-hashes.)
- PRIOR WORK, `grep -o -i -F -c` in BACKLOG / CLARIFICATIONS / RUNBOOK / `<project>/5_Project_History/history.md`: `pull request 319`, `IppListedJob`, `MapRefused`, `TryGetPrinterJob`, `useruritag`, `Later slices bring`, `IPanelPullCancel`, `universalprint-register`, `CloudDeviceTokenIssuer`, `ReportEndAsync`, `one-use token`, `C-397`, `r460`, `b3116` each 0/0/0/0; controls `pull request 304` 9/0/0/0, `AllowAutoRedirect` 3/0/0/0. Searched by symbol and path for the five lane records (X470 (a)-(d), X468): no BACKLOG item holds any (`K11` 3 hits, `signed-out` 7, `Operator verbs` 5, `line 559` 1, `pull dialog` 5, `JobMap` 4: each read, none is the same point).
- Zero claims of A3 (python over the tarball of `<M>`): Server README `/panel/universalprint/released`, `/signed-out`, `/cancel-jobs`, `universalprint-register` 0 each (control `/panel/universalprint/pull` 4); `CloudDeviceTokenIssuer` under `src/Datasec.Suite.Server/` 0 (control under `src/Datasec.Suite.AdminApi/` 19).
- Partition by program: OWNED {`BACKLOG.md`, `1_Project_Definition/CLARIFICATIONS.md`} against the live wiring lane's 13 (`<project>/.tools/b3105a-x487/gate/owned_x487.txt`, sha256 `eafc074aff1efdc6`) and pull request 319's 12 (GET `pulls/319/files`): shared 0 and 0; planted controls fired (`src/Datasec.Suite.Server/ServerHost.cs` vs the 13; `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs` vs the 12). Over every `<project>/.tools/*/gate/owned_*.txt` (30 files at 02:30): one records path, BACKLOG in `b2947a-x412`'s list, a lane whose STATUS last line is `READY B2947A-X412:`. Test projects: none.
- Simulation (drafter's scratch copies; `{M319}` filled as `abcd1234`): merged case BACKLOG 4337 lines (98 inserted), ticked 281, open 252; CLARIFICATIONS 4500 lines, `## C-397` at 4496, 1233 added bytes; open case BACKLOG 4287 lines (48 inserted, 9960 added bytes), ticked 279, open 248, sha256 `3ea4042a8d06849c`. Prover PASS on each stage below; `cmp` of the unchanged prefix and the last 17 lines OK. 62 PROBES, 0 fails; the quote check fired on a planted unprobed quote.
- Panes at 02:30:45 (`tmux list-panes -a`): %0 (Tuesday), %2333 (`OXPd_2 flow1 wiring resume`, the live wiring seat), harness panes %1519 %1520 %2334 %2335.

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Every clock by `date` in the command that writes it.
0. `date`; REFUSE AT ONCE; STATUS line 1 `RECORDS B3116A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-12_B3116A_R460_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK + RE-MEASURE.** The greps above (any other hit: STOP). Re-measure every MEASURED line. A move: STOP (`STOPPED: NEEDS TUESDAY <what moved>`), EXCEPT main moving past `<M>` (name the pull requests in STATUS; A3 still cites `<M>`). GET `pulls/319`, print `state`, `merged`, `merge_commit_sha`: **`merged` true**: set `{M319}` (first 8 of the printed sha) and A1, A2, A4 are in scope; **`merged` false**: STATUS `A1 A2 A4 HELD: pull request 319 merged=false at <clock>`, and any tick of 502 or 503 is refused with `TICK REFUSED 502 503: pull request 319 not merged`; nothing of A1, A2 or A4 is written.
2. **Partition** (`tmux list-panes -a` logged before each write; per S3). Repeat the partition line above by program, with both planted controls (each must fire, else STOP). STOP only if a path ending `BACKLOG.md`, `CLARIFICATIONS.md` or `SETUP_RUNBOOK.md` is in the owned list of a lane NOT finished (STATUS last line not READY/DONE) or with an open pane.
3. **Proof**, Python, into `<lane>/logs/proof.log`: every PROBES row: an M row's span on its line in a raw GET at `<M>`; an H row's at `{M319}` (skipped if HELD); a V row's span found once in its file (or on the named line); a B row's on that line of the BACKLOG before-copy; the G row equal to the GET title. Every `"..."` span of A1-A4 is a PROBES span or inside one, except a value inside a backticked code span (plant one unprobed quote in a copy: must fire). The zero claims re-counted with their controls (A3's file at `<M>`). Every backticked repository path of A3 exists at `<M>`, of A1/A2/A4 at `{M319}`. A failed check: STOP (`STOPPED: NEEDS TUESDAY <span>`).
4. **Writes**, each built whole in `<lane>/work/`, written to a temp beside the target, then `os.replace`; SCAN the added bytes first.
   - **4a CLARIFICATIONS** (only if merged): `{M319}` filled (1 place), append A1 (it begins with the blank line). Prover `before after -`; `cmp` the first 4494 lines. Expected 4500 lines, `## C-397` at 4496, 1233 added bytes.
   - **4b BACKLOG, ONE write.** Merged: in the work copy, tick line 4063 (`502. - [ ] ` -> `502. - [x] `) and 4071 (`503. `), insert A2-502 after line 4070 and A2-503 after line 4078, insert A3 then A4 after line 4222 (before-copy numbers), `{M319}` filled (count 0 after). Prove in TWO stages on temp files: before -> ticks-only copy with CHANGED `4063,4071`; that copy -> final with CHANGED `-` (the prover pairs an insert with an adjacent changed line otherwise: measured). Expected 4337 lines, ticked 281, open 252. Open: insert A3 only after line 4222; prover `-`; expected 4287 lines, sha256 `3ea4042a8d06849c` if BACKLOG was `1d53f7d04a40ec48` at Step 1, ticked 279. `cmp` the unchanged prefix (lines 1-4062 merged, 1-4222 open) and the last 17 lines.
   - STATUS after 4b: `RECORDS DONE: new 522-527 [| ticked 502 503 | new 528-533 | C-397 ] <clock>`.
5. **End checks.** RUNBOOK sha256 still `5d122ca793533ead`; no temp left beside a target.
6. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, NOT RUN, DEVIATIONS, END-OF-TASK. **LAST LINE**: `READY B3116A-R460: new 522 to 527 | <ticked 502 503 | new 528 to 533 | C-397 at {M319}> or <A1 A2 A4 HELD pull request 319 open> | runbook unchanged | jira none | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>`. Near 70% context: stop at a write boundary and say so.

## SCAN (every added text, before each write)
FORBID of `<R449>/r449_records.py` lines 27-29 plus `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires) plus `(?i)(?<![a-z0-9])(b3[01][0-9]{2}[a-z]?|r4[5-9][0-9]|x4[0-9]{2})(?![0-9])` (controls `X483`, `B3116A`, `R460` fire); added bytes ASCII 32-126 and LF. No ALLOW, except: a hit that lies wholly inside the filled `{M319}` string is re-run with that 8-character string as the one ALLOW, logged. Any other hit: STOP. (Drafter: 0 hits on A1-A4 as written and filled; every control fired; 20926 B as written.)

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`; S6 not WRITE; S7 not HOLD.
- BACKLOG, CLARIFICATIONS or RUNBOOK sha256 not S8's; `^522\. ` in BACKLOG; `^## C-397$` in CLARIFICATIONS; a `<B>`/`.tools` name with `b3116` or `r460` (case-blind); past S5; a pane S3 does not allow. NOT a refusal: main moving past `<M>`; pull request 319 open (A1 A2 A4 HELD).

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-12_B3116A_R460_*`, BACKLOG, CLARIFICATIONS. The ONLY writer of the records files. **Beside (none writes a records file):** the live card tap wiring seat (pane `OXPd_2 flow1 wiring resume`, code paths only, its test project Server.Tests); if launched, the text lane and the cells lane of this commission (code and test paths only). **STOP list:** all of `src/`, `tests/`, `apps/`, `build/`, `.github/`, READMEs, RUNBOOK, history.md, other lanes' `.tools` and STATUS files, everything under `/Volumes/Datasec_DEV/TUESDAY/`, Jira, GitHub writes, the board, the printer. **Foreseeable breach: a tick while 319 is unmerged; a record citing `<H319>`; any seat, kit, card or branch id in a record. Any other edit: STOP.** HOLDS: encode and check the ADDED bytes only (never the whole file as ASCII); quarantine, never delete (`<lane>/_quarantine/`); never open `3_Access_Keys/` or `.env`; no message to a human; no commit, test, build or render.

## Questions with defaults
- **Q-1** Pull request 319 open at Step 1: a = A3 now; A1, A2, A4 HELD (a later records pass, or this kit re-stamped after the landing); b = hold the whole kit until 319 lands; c = cite the open head (breaks "no unlanded branch"; not recommended).
- **Q-2** The gate limit of row GJ03 `useruritag` and the mutant replacement (commission item 3): a = in C-397, the coordinator's landing note (precedent: the "coordinator's note on a landing" entries, e.g. C-165); b = a Note line under item 528; c = not recorded.
- **Q-3** Jira: a = none (S7 HOLD). **Q-4** history.md: a = none.
- **Q-5** Item 522 while the wiring seat reads that README by line number: a = file it now (a record only, the README untouched); b = hold until the wiring lands.
- **Q-6** Items 524 and 526 are limits the Panel README already names in part: a = file both (each stays open until accepted in writing or fixed); b = drop both as written limits.
- **Q-7** The 319 gate's Info not filed (reader A I1, I2, I4, I5 "Accepted"; B-3, B-5, B-8 to B-13 limits not named by the commission): a = not filed; b = Tuesday names any to add (a re-draft).

## FROZEN TEXTS (the bytes between the fences, exactly; no fence line is written; `{M319}` filled at Step 1)
**A1** (CLARIFICATIONS, only if merged; appended after ONE blank line; `{M319}` in 1 place):
```text
## C-397

The coordinator's note on a landing, nothing wider, written by the records pass of 2026-12-12. Pull request 319, "Universal Print: the job list reader and a cloud job service over fakes", merged as {M319}, by GitHub's own record: 12 files, in the Universal Print libraries and their tests only, no host wiring, nothing sent to the print service. Both readers of its gate, round 1, gave GO with no Blocker and no Major; their Minor and their owed Info are items 528 to 533, and items 502 and 503 are ticked by this pass.

Two records of that gate, the coordinator's calls and not the product owner's. First, a prediction of the mutant table was replaced: the uri-tag mutant as predicted read the user's address as a name value, which refuses the first valid group, so it could not reach its target row; the form measured and kept is the one the commit names, "the uri-tag mutant is the unchecked-tag form", red on its target row only. Second, a limit of that row (`useruritag` of the cell GJ03, `tests/Datasec.Suite.UniversalPrint.Tests/GetJobsAnswerTests.cs` line 63): "The row checks that the answer is refused and the attribute it names, not which group refused." No code change is due. Nothing is sent to any person.
```
**A2-502** (BACKLOG, only if merged; inserted after line 4070, item 502's last line; line 4063 ticked):
```text
    - Closed: ticked in place by the records pass of 2026-12-12: pull request 319 (merged as {M319}) met its second branch, "or the client refuses an answer whose request address is not the one it sent, with a cell": the client compares the answer's request address with the address it sent before it reads the answer's status, and refuses a difference with the token kept (`src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs` line 89); the cell CX10 (`tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudIppClientTests.cs` line 319) pins another path and another host. The host's half, a handler that follows no redirect with a cell, is item 529. Read at {M319} by this pass's read by GET
```
**A2-503** (BACKLOG, only if merged; inserted after line 4078, item 503's last line; line 4071 ticked):
```text
    - Closed: ticked in place by the records pass of 2026-12-12: pull request 319 (merged as {M319}) met it: the exception's summary reads "The cloud IPP client's own exception; a call can also throw argument, registration, disposal and cancellation exceptions." (`src/Datasec.Suite.UniversalPrint.Cloud/CloudIppException.cs` line 4), and the send summary reads "its copy is cleared" and "when the call ends, and the header's string of it is not." (`src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs` lines 40 and 41). Read at {M319} by this pass's read by GET
```
**A3** (BACKLOG, always; inserted after line 4222, item 521's last line; six items of eight lines, 48 lines, 9960 B):
```text
522. - [ ] Action README: its opening paragraph still lists as later slices the registration of the action agent and the handlers per trigger, which pull requests 312 and 317 landed (the coordinator's drafting of the card tap wiring, 2026-12-12)
    - Where: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md` line 11 ("accessory or sign-in. Later slices bring the registration of the action agent on a device, the binding of a signing client to") and line 12 ("a device, the handlers per trigger, and the device run that measures what a device sends."), against line 14 ("The card tap is built HP's way, as HP's demonstration agent does it, in `Oxpd1CardTriggerHandler`: on an owned"); at main 16066f1a by this pass's read by GET
    - Symptom: the registration verb (pull request 312) and the card trigger handler (pull request 317) are on main, while lines 11 and 12 still call them later slices. README only; no behaviour is wrong
    - Why deferred: a README change, which a records pass does not write; the live card tap wiring lane prints lines 9, 10 and 19 of this file by number, so the file is not touched until that lane lands; owed to the next lane that touches the Action module; this item stays open until the paragraph names only what is still later work
    - Fix shape: this pass's reading: the sentence names what landed (the registration verb, the card trigger handler, off by default) and keeps as later work the device run
    - Source: the coordinator's drafting of the card tap wiring on 2026-12-12 (its design note that this file is not that lane's and its lines 11 and 12 are stale at main)
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the coordinator's drafting of the card tap wiring
523. - [ ] Universal Print release at sign-in: the host registers a cancel that stops nothing, so the released page's Cancel print jobs always answers that the jobs may still print (the lane's own record of pull request 309)
    - Where: `src/Datasec.Suite.Server/ServerHost.cs` line 149 (`builder.Services.AddSingleton<IPanelPullCancel, NotWiredPullCancel>();`); `src/Datasec.Suite.Server/Panel/PanelSignInPull.cs` line 99 (`internal sealed class NotWiredPullCancel : IPanelPullCancel`); the text at `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintStrings.cs` line 230 ("Your print jobs could not be stopped. They may still print."); at main 16066f1a by this pass's read by GET
    - Symptom: relayed from the lane's record of pull request 309: "a real IPanelPullCancel (the host registers NotWiredPullCancel; Cancel answers 503 'may still print')". With the lab switch off no job is released at sign-in, so nothing is printed that the user could not stop
    - Why deferred: owed to the host wiring of the cloud job service, which can stop a job it released; this item stays open until the host registers a cancel that stops the jobs released at sign-in, with a cell
    - Fix shape: this pass's reading: an `IPanelPullCancel` over the cloud job service, registered when the cloud source is on
    - Source: the lane's own record of pull request 309, its FOR RECORDS (a)
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the lane of pull request 309
524. - [ ] Universal Print release at sign-in: it is taken at a session's first launcher GET, so a session whose first launcher GET follows another page releases at that GET (the lane's own record of pull request 309)
    - Where: `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md` line 108 ("- The release at sign-in is taken at a session's FIRST launcher GET, so a session whose first launcher GET comes after") and line 109 ("another page (a rail or a deep link first) releases then."); the cell PU13 at `tests/Datasec.Suite.Server.Tests/PanelPullAtSignInCellTests.cs` line 330; at main 16066f1a by this pass's read by GET
    - Symptom: relayed from the lane's record of pull request 309: "the K11 limit, a session whose first launcher GET follows another page releases at that GET (pinned by PU13)". A limit written in the README and pinned by a cell; no behaviour differs from the text
    - Why deferred: a design limit, not a defect; owed to the next lane on the release at sign-in; this item stays open until the release is taken at the sign-in itself, or the coordinator accepts the limit in writing
    - Fix shape: this pass's reading: the sign-in marks the session for its release and the first page of any kind takes it, or the limit stays as written
    - Source: the lane's own record of pull request 309, its FOR RECORDS (b)
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the lane of pull request 309
525. - [ ] Server README: three Universal Print routes have no row, the pull section says no sign-in leads to the pull dialog, and the operator verbs section does not name the printer registration verb (the lanes' own records of pull requests 309 and 308)
    - Where: `src/Datasec.Suite.Server/README.md` line 559 ("release is. No sign-in leads to the pull dialog yet: the host draws it on its own path only."); the Routes rows at lines 62 to 68 name none of `/panel/universalprint/released`, `/panel/universalprint/signed-out` and `/panel/universalprint/cancel-jobs` (0 lines each); line 734 (`## Operator verbs (lab): secret-put, oxpd1-onboard-agent and oxpd1-enrol-panel-key`) and `universalprint-register` on 0 lines of the file, while `src/Datasec.Suite.Server/UniversalPrint/UniversalPrintRegisterVerb.cs` line 29 holds `internal const string Verb = "universalprint-register";`; at main 16066f1a by this pass's read by GET
    - Symptom: relayed from the lane's record of pull request 309: "still says 'No sign-in leads to the pull dialog yet' and has no rows for the three new routes"; and from the lane's record of pull request 308: "the Server README's "Operator verbs" section does not list universalprint-register". README only; no behaviour is wrong
    - Why deferred: a README change, which a records pass does not write; the README is the live card tap wiring lane's file until it lands; owed to the next lane that touches the Server README after it; this item stays open until the three routes have rows, the pull section's sentence is true with the switch on, and the verbs section names the registration verb
    - Fix shape: this pass's reading: three Routes rows, the sentence names the switch `Suite:UniversalPrint:SignInRelease`, and the verbs heading and section name `universalprint-register`
    - Source: the lane's own record of pull request 309, its FOR RECORDS (c), and the lane's own record of pull request 308, its FOR RECORDS
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the lanes of pull requests 308 and 309
526. - [ ] Universal Print release at sign-in: the sign-out after the pause carries the session's one-use token in its address, where a browser history or a proxy log can keep it (the lane's own record of pull request 309)
    - Where: `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs` line 50 ("The sign-out the released page's refresh line asks for after the pause (a GET): the query <c>t</c>, the page's one-use") and line 53 (`public const string SignedOut = "/panel/universalprint/signed-out";`); `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md` line 104 ("through a one-use token of the session in the sign-out's address"); at main 16066f1a by this pass's read by GET
    - Symptom: relayed from the lane's record of pull request 309: "the token rides in the signed-out URL (browser history, proxy logs), accepted narrowly" by the coordinator at that lane's start. The token is one-use, so a copy read after the sign-out signs nothing out
    - Why deferred: accepted for the lab by the coordinator; owed to the next lane on the release at sign-in; this item stays open until the token leaves the address, or the README's Limits name where a copy of it can be kept and the coordinator accepts it in writing
    - Fix shape: this pass's reading: a Limits line in the Panel Universal Print README, or a sign-out by a posted form where the printer's browser allows one (UNMEASURED)
    - Source: the lane's own record of pull request 309, its FOR RECORDS (d)
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the lane of pull request 309
527. - [ ] Universal Print device-token issuer: no host container registers it, so no running server can fetch a device token (the lane's own record of pull request 308)
    - Where: `src/Datasec.Suite.AdminApi/UniversalPrint/README.md` line 12 ("(`RegistrationKeysSigner`). The printer's capability report, the admin API's own endpoints and the host wiring (no host") and line 13 ("container registers the issuer yet) are later work."); `CloudDeviceTokenIssuer` on 0 lines under `src/Datasec.Suite.Server/`; at main 16066f1a by this pass's read by GET
    - Symptom: relayed from the lane's record of pull request 308: "No host container registers CloudDeviceTokenIssuer yet (said in the AdminApi README)". Written as later work in the README; no behaviour is wrong
    - Why deferred: owed to the host wiring of the cloud job service; this item stays open until the server registers the issuer, the token holder and the cloud client behind a switch that is off by default, with a cell
    - Fix shape: this pass's reading: the registrations sit beside the host's job source switch, and the README's later-work clause goes
    - Source: the lane's own record of pull request 308, its FOR RECORDS
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the lane of pull request 308
```
**A4** (BACKLOG, only if merged; inserted right after A3; six items of eight lines, 48 lines; `{M319}` in 6 places):
```text
528. - [ ] Universal Print job records: the listed job and the fetched job keep the compiler's record text form, which prints the job name and the user's name and address from an answer of the service (the gate of pull request 319, round 1, its reader B's Minor B-1)
    - Where: `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs` line 12 (`public sealed record IppListedJob(`) and lines 15 to 17 (`string? JobName,`, `string? OriginatingUserName,`, `string? OriginatingUserUri,`); `src/Datasec.Suite.UniversalPrint/Ipp/IppFetchedJob.cs` line 16 (`public sealed record IppFetchedJob(`); against `src/Datasec.Suite.UniversalPrint/Release/HeldJob.cs` line 11 (`public override string ToString() => "[held job]";`); at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 319: "Its `ToString` therefore prints JobName, OriginatingUserName and OriginatingUserUri: user PII taken from an untrusted answer."; "Nothing in this lane formats it, so no value reaches a text today."
    - Why deferred: a code change, which a records pass does not write; the change's closed spec named the record with no mask; owed to the host wiring of the cloud job service, the first code that could log a job; this item stays open until both records mask their text form, with a cell, or no code formats either
    - Fix shape: the reader's: "mask both records' `ToString` (a later lane), or never log a listed or fetched job."
    - Source: the gate of pull request 319, round 1, its reader B's Minor B-1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
529. - [ ] Universal Print cloud client, the host's half of item 502: the client refuses a redirected answer only after the request and its token have gone, so the handler the host gives it must follow no redirect (the gate of pull request 319, round 1: its reader B's Info B-2 and reader A's Info I7)
    - Where: `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs` line 89 (`if (!string.Equals((response.RequestMessage ?? message).RequestUri?.AbsoluteUri, address.AbsoluteUri, StringComparison.Ordinal))`); no host builds the client's handler yet; at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 319: "It refuses the answer only after the request (IPP body and Bearer header) has gone to wherever the handler went."; "build the handler with auto-redirect off."
    - Why deferred: owed to the host wiring of the cloud job service, which builds the handler; this item stays open until the host's handler follows no redirect, with a cell
    - Fix shape: the reader's, from item 502: "the Server wiring kit must build the handler with AllowAutoRedirect=false (and a cell for it)"
    - Source: the gate of pull request 319, round 1, its reader B's Info B-2 and reader A's Info I7
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
530. - [ ] Universal Print cloud release: a job delivered to the printer whose map entry is then refused is printed but never mapped, so its end is never reported to the service (the gate of pull request 319, round 1, its reader B's Info B-4)
    - Where: `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs` line 179 (the delivery), line 194 (`map.Add(registration, cloudJobId, deviceSerial, printerJobId);`) and line 198 (`return CloudReleaseStop.MapRefused;`); at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 319: "The job is acknowledged and delivered but not mapped, so its end is never reported."; "no Limit names the consequence."
    - Why deferred: the change's spec placed the map add last; owed to the host wiring of the cloud job service; this item stays open until a map refusal after a delivery is named as a Limit, or the host reports or retries that job, with a cell
    - Fix shape: this pass's reading: a Limits line in the Release README, and the host's handling of the MapRefused stop
    - Source: the gate of pull request 319, round 1, its reader B's Info B-4
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
531. - [ ] Universal Print cloud release: no check before Fetch-Job that a job is already mapped or in flight, so a retried plan or two releases at once can print one job twice (the gate of pull request 319, round 1, its reader B's Info B-6)
    - Where: `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs` line 147 (the Fetch-Job send, the first step of a job's release) and line 194 (the map add, the only check); `src/Datasec.Suite.UniversalPrint/Release/JobMap.cs` line 94 (`public bool TryGetPrinterJob(RegistrationId registration, int cloudJobId, out string deviceSerial, out int printerJobId)`); at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 319: "A retry of a plan, or two concurrent releases that list the same still-held job, would fetch, acknowledge and deliver it again."; "the job would print twice."
    - Why deferred: owed to the host wiring of the cloud job service, which owns when a release runs; this item stays open until a job already mapped or in flight is not released again, with a cell
    - Fix shape: the reader's: "check `TryGetPrinterJob` before releasing, or serialize releases per registration."
    - Source: the gate of pull request 319, round 1, its reader B's Info B-6
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
532. - [ ] Universal Print cloud release: an exception that the release does not turn into a stop ends it with no outcome, while the jobs already released stay mapped (the gate of pull request 319, round 1: its reader A's Info I3 and reader B's Info B-7)
    - Where: `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs` line 150 and line 171 (`catch (Exception refusal) when (refusal is CloudIppException or IppAnswerException)`, the only two turned into stops before the delivery); at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 319: "If one is thrown at job n>1, the counts in the outcome are lost while the map still holds jobs 1..n-1."
    - Why deferred: a limit for the caller; owed to the host wiring of the cloud job service; this item stays open until the host reads the job map, not the outcome, after an exception, with a cell
    - Fix shape: the reader's: the host "should read the map rather than the outcome in that case."
    - Source: the gate of pull request 319, round 1, its reader A's Info I3 and reader B's Info B-7
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
533. - [ ] Universal Print Release README: its Limits say no host creates a job map, which must change when a host calls the end report (the gate of pull request 319, round 1, its reader A's Info I6)
    - Where: `src/Datasec.Suite.UniversalPrint/Release/README.md` line 72 ("past its age is still read until one of them runs. The host's duty is a `Sweep` on a timer and a `Remove` at each") and line 73 ("job's end; no host creates a `JobMap` yet, so neither is called."); at {M319} (pull request 319's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 319: the lines are "still true: no host creates a map or calls `ReportEndAsync`." True today; no behaviour is wrong
    - Why deferred: a README change, true until the host wiring lands; owed to the host wiring of the cloud job service; this item stays open until the lines say what the host does
    - Fix shape: this pass's reading: the lines name the host's sweep timer and its end report
    - Source: the gate of pull request 319, round 1, its reader A's Info I6
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 319, round 1
```

## PROBES (Step 3; the span is exactly the bytes between `<<` and `>>`; M = raw GET at `<M>`, H = at `{M319}`, V = Tuesday's or a lane's file, B = BACKLOG before-copy, G = GET field)
- M `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md`:11 | <<accessory or sign-in. Later slices bring the registration of the action agent on a device, the binding of a signing client to>>
- M `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md`:12 | <<a device, the handlers per trigger, and the device run that measures what a device sends.>>
- M `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md`:14 | <<The card tap is built HP's way, as HP's demonstration agent does it, in `Oxpd1CardTriggerHandler`: on an owned>>
- M `src/Datasec.Suite.Server/ServerHost.cs`:149 | <<builder.Services.AddSingleton<IPanelPullCancel, NotWiredPullCancel>();>>
- M `src/Datasec.Suite.Server/Panel/PanelSignInPull.cs`:99 | <<internal sealed class NotWiredPullCancel : IPanelPullCancel>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintStrings.cs`:230 | <<Your print jobs could not be stopped. They may still print.>>
- V `<B>/2026-12-11_B3057C_X470_STATUS.md`:26 | <<a real IPanelPullCancel (the host registers NotWiredPullCancel; Cancel answers 503 'may still print')>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md`:108 | <<- The release at sign-in is taken at a session's FIRST launcher GET, so a session whose first launcher GET comes after>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md`:109 | <<another page (a rail or a deep link first) releases then.>>
- M `tests/Datasec.Suite.Server.Tests/PanelPullAtSignInCellTests.cs`:330 | <<PU13_>>
- V `<B>/2026-12-11_B3057C_X470_STATUS.md`:26 | <<the K11 limit, a session whose first launcher GET follows another page releases at that GET (pinned by PU13)>>
- M `src/Datasec.Suite.Server/README.md`:559 | <<release is. No sign-in leads to the pull dialog yet: the host draws it on its own path only.>>
- M `src/Datasec.Suite.Server/README.md`:734 | <<## Operator verbs (lab): secret-put, oxpd1-onboard-agent and oxpd1-enrol-panel-key>>
- M `src/Datasec.Suite.Server/UniversalPrint/UniversalPrintRegisterVerb.cs`:29 | <<internal const string Verb = "universalprint-register";>>
- V `<B>/2026-12-11_B3057C_X470_STATUS.md`:26 | <<still says 'No sign-in leads to the pull dialog yet' and has no rows for the three new routes>>
- V `<B>/2026-12-11_B3057A_X468_STATUS.md`:23 | <<the Server README's "Operator verbs" section does not list universalprint-register>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs`:50 | <<The sign-out the released page's refresh line asks for after the pause (a GET): the query <c>t</c>, the page's one-use>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs`:53 | <<public const string SignedOut = "/panel/universalprint/signed-out";>>
- M `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md`:104 | <<through a one-use token of the session in the sign-out's address>>
- V `<B>/2026-12-11_B3057C_X470_STATUS.md`:26 | <<the token rides in the signed-out URL (browser history, proxy logs), accepted narrowly>>
- M `src/Datasec.Suite.AdminApi/UniversalPrint/README.md`:12 | <<(`RegistrationKeysSigner`). The printer's capability report, the admin API's own endpoints and the host wiring (no host>>
- M `src/Datasec.Suite.AdminApi/UniversalPrint/README.md`:13 | <<container registers the issuer yet) are later work.>>
- V `<B>/2026-12-11_B3057A_X468_STATUS.md`:23 | <<No host container registers CloudDeviceTokenIssuer yet (said in the AdminApi README)>>
- H `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs`:12 | <<public sealed record IppListedJob(>>
- H `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs`:15 | <<string? JobName,>>
- H `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs`:16 | <<string? OriginatingUserName,>>
- H `src/Datasec.Suite.UniversalPrint/Ipp/IppListedJob.cs`:17 | <<string? OriginatingUserUri,>>
- H `src/Datasec.Suite.UniversalPrint/Ipp/IppFetchedJob.cs`:16 | <<public sealed record IppFetchedJob(>>
- H `src/Datasec.Suite.UniversalPrint/Release/HeldJob.cs`:11 | <<public override string ToString() => "[held job]";>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<Its `ToString` therefore prints JobName, OriginatingUserName and OriginatingUserUri: user PII taken from an untrusted answer.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<Nothing in this lane formats it, so no value reaches a text today.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<mask both records' `ToString` (a later lane), or never log a listed or fetched job.>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs`:89 | <<if (!string.Equals((response.RequestMessage ?? message).RequestUri?.AbsoluteUri, address.AbsoluteUri, StringComparison.Ordinal))>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<It refuses the answer only after the request (IPP body and Bearer header) has gone to wherever the handler went.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<build the handler with auto-redirect off.>>
- B BACKLOG before-copy:4067 | <<the Server wiring kit must build the handler with AllowAutoRedirect=false (and a cell for it)>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:179 | <<delivery.DeliverAsync(>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:194 | <<map.Add(registration, cloudJobId, deviceSerial, printerJobId);>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:198 | <<return CloudReleaseStop.MapRefused;>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<The job is acknowledged and delivered but not mapped, so its end is never reported.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<no Limit names the consequence.>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:147 | <<_client.SendAsync(>>
- H `src/Datasec.Suite.UniversalPrint/Release/JobMap.cs`:94 | <<public bool TryGetPrinterJob(RegistrationId registration, int cloudJobId, out string deviceSerial, out int printerJobId)>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<A retry of a plan, or two concurrent releases that list the same still-held job, would fetch, acknowledge and deliver it again.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<the job would print twice.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-B.md` (once) | <<check `TryGetPrinterJob` before releasing, or serialize releases per registration.>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:150 | <<catch (Exception refusal) when (refusal is CloudIppException or IppAnswerException)>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudJobService.cs`:171 | <<catch (Exception refusal) when (refusal is CloudIppException or IppAnswerException)>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-A.md` (once) | <<If one is thrown at job n>1, the counts in the outcome are lost while the map still holds jobs 1..n-1.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-A.md` (once) | <<should read the map rather than the outcome in that case.>>
- H `src/Datasec.Suite.UniversalPrint/Release/README.md`:72 | <<past its age is still read until one of them runs. The host's duty is a `Sweep` on a timer and a `Remove` at each>>
- H `src/Datasec.Suite.UniversalPrint/Release/README.md`:73 | <<job's end; no host creates a `JobMap` yet, so neither is called.>>
- V `<V>/2026-12-12_B3113_verify/VERDICT-X489-A.md` (once) | <<still true: no host creates a map or calls `ReportEndAsync`.>>
- B BACKLOG before-copy:4066 | <<or the client refuses an answer whose request address is not the one it sent, with a cell>>
- H `tests/Datasec.Suite.UniversalPrint.Tests/Cloud/CloudIppClientTests.cs`:319 | <<CX10_>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppException.cs`:4 | <<The cloud IPP client's own exception; a call can also throw argument, registration, disposal and cancellation exceptions.>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs`:40 | <<its copy is cleared>>
- H `src/Datasec.Suite.UniversalPrint.Cloud/CloudIppClient.cs`:41 | <<when the call ends, and the header's string of it is not.>>
- G GET `pulls/319` `.title` (equal) | <<Universal Print: the job list reader and a cloud job service over fakes>>
- V `<V>/2026-12-12_B3110A_X489_ANSWER-1.md` (once) | <<the uri-tag mutant is the unchecked-tag form>>
- V `<V>/2026-12-12_B3110A_X489_ANSWER-1.md` (once) | <<The row checks that the answer is refused and the attribute it names, not which group refused.>>
- H `tests/Datasec.Suite.UniversalPrint.Tests/GetJobsAnswerTests.cs`:63 | <<[InlineData("useruritag", IppAnswerFault.Malformed, "job-originating-user-uri")]>>

## Stamp
- (S1) PULL REQUEST 319 AT THE STAMP (GET `pulls/319`: state, merged, merge_commit_sha printed): ____
- (S2) Q-ANSWERS (Q-1 to Q-7): ____
- (S3) PANES (OXPd panes allowed beside): ____
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): ____
- (S5) LATEST START AND HARD STOP (AEDT, absolute): ____
- (S6) RECORDS (WRITE): ____
- (S7) JIRA (HOLD): ____
- (S8) HASHES re-read at the stamp (BACKLOG, CLARIFICATIONS, RUNBOOK, `r456_prove.py`, `r449_records.py`), main by GET: ____

READ-WHOLE-BY-TUESDAY: ____
