From Tuesday, Datasec / OXPd_2, commission B3106 (lane A). **STATUS is your channel.** **For the product owner: `NEEDS KAM: <one sentence>`; never message him.** **MEASURED** = by drafter B3106 at 00:37-00:47 AEDT 2026-12-12 (clocks by `date`); **RELAYED** = a STATUS, verdict, card print or handover.

# BRIEF B3106A | SEAT-R459 (records), OXPd 2: the product owner's "Build it HP's way" tap into CLARIFICATIONS as C-396, superseding C-375's NOT-built clause; BACKLOG new items 508 to 516 from the gates of pull requests 311, 312, 315, 316 and 317, and 517 to 521 from the gate of pull request 318 once it has landed; no tick

**Outcome.** CLARIFICATIONS C-396 (ONE write). BACKLOG (ONE write): new items 508 to 516, plus 517 to 521 only if pull request 318 is merged at Step 1 (Q-1). **No tick** (Q-2: no open item is closed by pull requests 311 to 318, by the PRIOR WORK greps). **SETUP_RUNBOOK is not written** (its hash is checked unchanged at the end). **No Jira write** (S7). **NO CODE/TEST/README/CONTRACT/DESIGN BYTE, NO GIT VERB, NO GitHub write, printer, Azure, mail, board or history.md.** A code Minor is a BACKLOG item here, never an edit. As R458: `cp -n` to `<lane>/before/`, build in `<lane>/work/`, prove with a byte copy of `<R456>/r456_prove.py`. LIGHT: no dotnet, no lock.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<lane>` = `<project>/.tools/b3106a-r459`; `<R456>` = `<project>/.tools/b3032a-r456`; `<R449>` = `<project>/.tools/b2985a-r449`; `<V>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs` (Tuesday's gate verdicts, READ ONLY); `<INIT>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/gradle-home-x483/init.d/repositories.gradle.kts` (READ ONLY; its path never enters a record). CLARIFICATIONS = `<project>/1_Project_Definition/CLARIFICATIONS.md`; BACKLOG = `<project>/BACKLOG.md` (project root; never a copy under `.tools/`); RUNBOOK = `<project>/SETUP_RUNBOOK.md`. STATUS `<B>/2026-12-12_B3106A_R459_STATUS.md`. `<M>` = main `74582840463ab2d1197bf8cdf640ea820601e184` (pull request 317, one parent bad33338). `<H318>` = `13d84e50048966a9fa43e69923eed00ffad38ae4` (pull request 318's head at drafting, open). `{M318}` = the first 8 of pull request 318's `merge_commit_sha`, read by GET at Step 1, only if `merged` is true. Every `file:line` of A3 is at `<M>` and every one of A4 at `{M318}`, each re-read by raw GET (`contents/<path>?ref=<sha>`), whatever main is at Step 1.

## READ WHOLE (`wc -c` at drafting)
This kit; `<project>/CLAUDE.md` (12166 B); `<B>/2026-12-11_B3050C_R458_STATUS.md` (11945 B). The eight verdict files of SOURCES are read for the spans Step 3 proves, not whole.

## SOURCES (verdicts, read only; each span Step 3 proves is found once in its file)
- Pull request 311 gate: `<V>/2026-12-11_B3086_verify/VERDICT-X477-A.md` (its reader B has no Minor). Pull request 312 gate: `<V>/2026-12-11_B3092_verify/VERDICT-X480-A.md` (reader B: no Minor).
- Pull request 315 gate: `<V>/2026-12-11_B3101_verify/VERDICT-X484-A.md`. Pull request 316 gate: `<V>/2026-12-11_B3102_verify/VERDICT-X485-A.md`, `<V>/2026-12-11_B3102_verify/VERDICT-X485-B.md`.
- Pull request 317 gate, round 2: `<V>/2026-12-12_B3103_verify/VERDICT-X486-B.md`. Pull request 318 gate: `<V>/2026-12-12_B3104_verify/VERDICT-X483-A.md`, `<V>/2026-12-12_B3104_verify/VERDICT-X483-B.md`.
- The tap behind C-396: S1 (the board row and the card print, by Tuesday).

## MEASURED AT DRAFTING (sha256 first 16; re-measure at Step 1; a move STOPs only per REFUSE)
- CLARIFICATIONS `6cf72eb692f865f0` 4486 lines 923534 B, last heading `## C-395` at line 4482; `^## C-396$` 0 (control `^## C-395$` 1); `## C-375` at line 4354, its reading paragraph at line 4358; `C-375` appears once in the file (its heading); file ends in one LF. BACKLOG `2b94754e677f79de` 4127 lines 1389007 B; highest item 507 (lines 4103-4110, then a blank line 4111 and `## The no-hardware work packages` at 4112); `^508\. ` 0 (control `^507\. ` 1); ticked items (`^[0-9]+\. - \[x\]`) 279. RUNBOOK `5d122ca793533ead` 101 lines. `r456_prove.py` `d930ee38674759b7`; `r449_records.py` `60e550f23b789615`. (CLARIFICATIONS and BACKLOG equal R458's after-hashes.)
- PRIOR WORK, `grep -o -i -F -c` in BACKLOG / CLARIFICATIONS / RUNBOOK / history.md: `pull request 311`, `312`, `315`, `316`, `317`, `318` each 0/0/0/0; `HP's way` 0/0/0/0; `ICardBlobCodec` 0/0/0/0; `allWarningsAsErrors` 0/0/0/0; `BG18` 0/0/0/0; `ReserveId` 0/0/0/0; `never gives back` 0/0/0/0; `Plugin Portal` 0/0/0/0; `r459` 0/0/0/0; `b3106` 0/0/0/0; controls `pull request 304` BACKLOG 9, `pull request 303` BACKLOG 5. Kit ids in BACKLOG, `grep -c -i -E 'x47[7-9]|x48[0-6]|b30(6[89]|7[0-9]|8[0-9]|9[0-7])'` 0 (control `x41[0-9]` 2). `.tools` or Briefs names with `r459|b3106` (case-blind): 0 each.
- GET 00:38:16: main = `<M>` (committed 2026-12-11T13:29:52Z, #317); open pull requests: 318 only (head `<H318>`). Merged: 311 as d75190c1, 312 as 4d170877, 314 as 13932b52 (2026-12-11T12:39:47Z), 315 as d484f3be, 316 as bad33338, 317 as 74582840 (2026-12-11T13:29:53Z). Every probe of A3 was read at `<M>` and every probe of A4 at `<H318>` by raw GET at drafting (PROBES; drafter's proof: 75 probes, 0 fails).
- Board and card (RELAYED to the seat only through S1): drafter ran `kam_rulings_today.sh 2026-12-11` (rc 0): line 34 `19:43 [live] | Decision ...: a` then a dash and `Build it HP's way`, no note field on the row (the 20:40 row of another card shows the form `| note:`); `decision_queue.sh show` on the one correction card: `status:  ruled`, `choice='a'  ruled_ts=2026-12-11T19:43:50.617570+11:00`, option a label `Build it HP's way`, detail naming the Action service plus one card-report callback.
- Code scanning default setup by GET: `configured`, languages `["actions","csharp","python","swift"]`. `.github/workflows/ci.yml` at `<M>`: 260 lines; case-blind `gradle|kotlin|java|android` 0 lines (control `dotnet` 17).
- Panes at 00:45:30 (`tmux list-panes -a`): %0 and two harness panes %1519 %1520; no OXPd seat.

## THE WORK
No `cd`. `python3 -I -B`; `gh` only as `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...`. Every clock by `date` in the command that writes it.
0. `date`; REFUSE AT ONCE; STATUS line 1 `RECORDS B3106A: PENDING` within 5 min; `cp -n` kit to `<B>/2026-12-12_B3106A_R459_BRIEF.md`, `cmp`. Each step `WORKING: <step> <clock>`.
1. **PRIOR WORK + RE-MEASURE.** The greps above (any other hit: STOP). Re-measure every MEASURED line: hashes, C-numbers, item numbers and line numbers, the merged pull requests by GET. A move: STOP (`STOPPED: NEEDS TUESDAY <what moved>`), EXCEPT main moving past `<M>` (name the pull requests in STATUS; A3 still cites `<M>`). GET pull request 318: `merged` true: set `{M318}` (first 8 of `merge_commit_sha`) and A4 is in scope; `merged` false: A4 is HELD (STATUS `A4 HELD: pull request 318 open`), nothing of A4 is written.
2. **Partition.** `tmux list-panes -a` logged before each write; per S3. Build the owned paths BY PROGRAM from every `<project>/.tools/*/gate/owned_*.txt` that exists at Step 2 (skip `#` lines; keep each tab- or space-separated field that holds `/`); log the files and the count in STATUS. STOP only if a path ending `BACKLOG.md`, `CLARIFICATIONS.md` or `SETUP_RUNBOOK.md` is in the owned list of a lane that is NOT finished (its STATUS last line not READY/DONE) OR has an open pane (R458's ANSWER-1 wording). The count is not fixed.
3. **Proof.** Python, into `<lane>/logs/proof.log`: every PROBES row: a V row's span found exactly once in its verdict file; an L row's span found on the line named, in a raw GET of its file at `<M>` (A3) or `{M318}` (A4; skipped if A4 is HELD), the CLARIFICATIONS before-copy (C375) or `<INIT>` (read only), the count in file logged; every `"..."` span of A1, A3 and (in scope) A4 is a PROBES span or inside one, except the values inside a probed backticked code span; A1's label equal to S1's text byte for byte; every backticked repository path in A3/A4 exists at its sha (raw GET rc 0). A failed check: STOP (`STOPPED: NEEDS TUESDAY <span>`).
4. **Writes**, each its own write (temp beside target, `os.replace`), each proved by the prover:
   - **4a CLARIFICATIONS**: append block A1 after C-395's last line (one blank line before `## C-396`, file ending LF). Prove CHANGED `-` with no ALLOW; `cmp` the first 4486 lines against the before-copy. Expected: 4494 lines, `## C-396` at line 4488, 1422 added bytes.
   - **4b BACKLOG**, ONE write: A3 (and A4 when in scope, `{M318}` replaced in all five places; `{M318}` count 0 after, 5 before) inserted after line 4110 (item 507's last line), before the blank line 4111. Prove CHANGED `-` in one stage. Tick nothing. Expected after: 4199 lines (A4 HELD; 72 inserted, 12711 B) or 4239 lines (A4 in; 112 inserted); ticked items 279 either way. `cmp` lines 1-4110 and the last 17 lines against the before-copy.
   - STATUS after 4b: `RECORDS DONE: C-396 | new 508-516 [517-521 | A4 HELD] <clock>`.
5. **End checks.** RUNBOOK sha256 still `5d122ca793533ead`; `cmp` of each written file's unchanged prefix done; no temp file left beside a target.
6. **STATUS** (`os.replace`): Questions, BLUF, PRIOR WORK, PARTITION, MEASURED, RECORDS, NOT RUN, DEVIATIONS, END-OF-TASK. **LAST LINE**: `READY B3106A-R459: C-396 | new 508 to 516 | <new 517 to 521 | A4 HELD pull request 318 open> | ticked none | runbook unchanged | jira none | 0 code bytes | 0 GitHub writes` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>`. (A short kit: no context band; if the seat nears 70% it stops at a write boundary and says so in STATUS.)

## FROZEN TEXTS (the bytes between the fences, exactly; no fence line is written)
**A1** (appended to CLARIFICATIONS, after a blank line):
```text
## C-396

The product owner's tap on the correction card about the card tap, on the live board on 2026-12-11 at 19:43, written by the records pass of 2026-12-12. He tapped a, "Build it HP's way", on the card that corrected the card of 2026-12-09 he had answered in C-375: that card said the 1.9 way is how HP's own demo works, with no callback, while HP's 1.9 schema says the command that starts the card reader must name a callback address, and the card data is sent there. He added no note: the quoted words are the option's label, not typed text.

What it supersedes: in C-375's reading (its second paragraph), the clause "the planned path, where the server opens the reader on the printer and receives the card through the accessories callback, is NOT built". From this tap the card tap is built HP's way: the Action service plus one card-report callback on the server. The rest of C-375 stands as written for its time.

The coordinator's reading, nothing wider: pull request 314 (merged at 2026-12-11T12:39:47Z as 13932b52, the card-report callback route, off by default) and pull request 317 (merged at 2026-12-11T13:29:53Z as 74582840, the card tap the HP way, the card-report callback and one reserve per card, off by default) are the build this tap allowed, by their titles read by GET. Nothing of it is switched on by default, and nothing is measured at the printer by this pass. Nothing is sent to any person.
```
**A3** (BACKLOG; inserted after line 4110 of the before-copy; nine items of eight lines, 72 lines):
```text
508. - [ ] OXPd 1.x security agent record: its summary says HP never gives back the client id, while HP's contract makes only the secret write-only (the gate of pull request 312, round 1, its reader A's Minor M1)
    - Where: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs` line 7 ("(a client id and its secret, which HP takes on a register and never") and line 8 ("gives back), the OXPdResponseSignature validation"); at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 312: "In HP's contract only `clientSecret` is write-only"; "As written, the sentence also claims HP never returns the client id." A comment only; no behaviour is wrong
    - Why deferred: a comment change, which a records pass does not write; owed to the next lane that touches the OXPd 1.x client's security file; this item stays open until the summary says that only the secret is never given back
    - Fix shape: the reader's: "a client id, and its secret, which HP takes on a register and never gives back"
    - Source: the gate of pull request 312, round 1, its reader A's Minor M1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 312, round 1
509. - [ ] Card reader verb cells: the class summary says every client id, secret and token a cell reads was made by the code under test, while two cells read the file's own synthetic values (the gate of pull request 312, round 1, its reader A's Minor M2)
    - Where: `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs` line 15 ("every client id, secret and token a cell reads was made by the") and line 16 ("code under test inside the cell."); the two values at line 32 (`private const string SyntheticSecret = "test-secret-0000";`) and line 34 (`private const string SyntheticClientId = "test-client-0000";`); at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 312: "This is false for KS01, which reads the file's own `SyntheticClientId` and `SyntheticSecret`"; "Only the sentence is wrong." A test comment only
    - Why deferred: a test comment change, which a records pass does not write; owed to the next lane that touches that cell file; this item stays open until the summary names the values the file defines
    - Fix shape: the reader's: "...a cell reads is either defined here (test- prefix) or made by the code under test inside the cell"
    - Source: the gate of pull request 312, round 1, its reader A's Minor M2
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 312, round 1
510. - [ ] Identity README: the card blob paragraph still says the library never holds the card key, while pull request 311 added a maker to the library that reads the key on every call (the gate of pull request 311, round 1, its reader A's Minor M1)
    - Where: `src/Datasec.Suite.Identity/README.md` line 31 ("because it needs the card key, which this") and line 32 ("library never holds."); the maker `src/Datasec.Suite.Identity/WorkpathCardBlobCodec.cs`; at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 311: "After this change the library contains the maker that reads the key on every call"; the lane's kit did not name that README line, so the lane could not change it. README only; no behaviour is wrong
    - Why deferred: a README change, which a records pass does not write; owed to the next lane that touches the Identity README; this item stays open until the paragraph no longer says the library never holds the key
    - Fix shape: this pass's reading: the paragraph says a maker may be handed in, and names the library's own maker and where its key comes from
    - Source: the gate of pull request 311, round 1, its reader A's Minor M1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 311, round 1
511. - [ ] Card blob maker interface: its summary still says the maker is another component's and not in this library, and the blob's summary says the mail is null when the user has none (the gate of pull request 311, round 1, its reader A's Minor M2)
    - Where: `src/Datasec.Suite.Identity/ICardBlobCodec.cs` line 4 ("(the card key's holder, another component's: it needs the secret store's key and is not in") and line 15 ("(null when the user has none)"); the file is unchanged by pull request 311; at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 311, its Minor M2: stale text outside the lane's owned files, which its kit forbade it to edit; the reader notes that the line 15 text was raised at an earlier check and the line 4 text is new with this change. Text only; no behaviour is wrong
    - Why deferred: a summary change, which a records pass does not write; owed to the next lane that touches the Identity library's interfaces; this item stays open until both summaries say what the library's own maker is and does
    - Fix shape: this pass's reading: line 4 says the maker may be the library's own, and line 15 says what a maker does with a missing mail
    - Source: the gate of pull request 311, round 1, its reader A's Minor M2
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 311, round 1
512. - [ ] Identity README: the store's paragraph on what every call returns now sits under the heading of the card blob maker (the gate of pull request 311, round 1, its reader A's Minor M3)
    - Where: `src/Datasec.Suite.Identity/README.md` line 39 (`## The card blob maker`), line 63 ("Every call returns its typed result, or throws") and line 9 (`## What the store does`); at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 311, its Minor M3: layout only, placed so by the lane's kit; text-only. No behaviour is wrong
    - Why deferred: a README change, which a records pass does not write; owed to the next lane that touches the Identity README (the same lane as item 510); this item stays open until the paragraph sits under a heading of the store
    - Fix shape: this pass's reading: the paragraph moves back under the store's section, or the maker's section ends before it under a heading of its own
    - Source: the gate of pull request 311, round 1, its reader A's Minor M3
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 311, round 1
513. - [ ] Owned card reader cells: two class summaries call every address SYNTHETIC, while the cells use the loopback address 127.0.0.1 (the gate of pull request 315, round 1, its reader A's Minor 1)
    - Where: `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs` line 11 ("Every serial, address, user name and password is SYNTHETIC") with the loopback address at lines 91 and 167; `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs` line 16 ("Every serial, address, pin and password is SYNTHETIC") with line 25 (`private const string DeviceHost = "127.0.0.1";`) and line 266; at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 315: "The values are loopback, so nothing real is exposed. The comments are still untrue as written". Test comments only
    - Why deferred: a test comment change, which a records pass does not write; owed to the next lane that touches either cell file; this item stays open until neither summary calls the loopback address synthetic
    - Fix shape: this pass's reading of the reader's: the summaries claim only serials and passwords, or name loopback as the address
    - Source: the gate of pull request 315, round 1, its reader A's Minor 1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-11 by the gate of pull request 315, round 1
514. - [ ] Phone badge policy cells: the class summary counts three names of the proximity setting, which has four since pull request 316 (the gate of pull request 316, round 1, its reader A's Minor M1)
    - Where: `tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs` line 5 ("its three names, its refusal and what each rule takes as proximity"); the four names in the refusal text at `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs` line 17 ("is not one of off, nfc, nfc-or-phone, nfc-or-phone-or-ble."); at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader A on pull request 316: "At the head the setting has four names." The lane's kit allowed one other line of that file to change, so the lane was right not to touch it. A test comment only
    - Why deferred: a test comment change, which a records pass does not write; owed to the next lane that touches the phone badge cells; this item stays open until the summary counts four names
    - Fix shape: the reader's: "a one-word fix in a later lane"
    - Source: the gate of pull request 316, round 1, its reader A's Minor M1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 316, round 1
515. - [ ] Phone badge id form cell: BG18 puts a character that is not hex only at the first place, so a check of the length and the first character alone passes every cell (the gate of pull request 316, round 1, its reader B's Minor M1)
    - Where: `tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs` line 94 (the cell BG18) and line 92 (its one row with a character that is not hex, `[InlineData("g0a1a2a3a4a5a6a7a8a9aaabacadaeaf")]`); the check at `src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs` line 106 (`private static bool IsPhoneBadgeId(string? badgeId)`); at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 316: "Of the nine mutants, none tests a non-hex character past position 0."; "The impact is small, because the form check is not authentication."
    - Why deferred: a new test row, which a records pass does not write; owed to the next lane on the phone badge cells; this item stays open until a row with a character that is not hex in the middle and one at the end is red under the first-character mutant
    - Fix shape: the reader's: "a 32-character id with one non-hex character in the middle and one at the end."
    - Source: the gate of pull request 316, round 1, its reader B's Minor M1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 316, round 1
516. - [ ] Card tap handler: no cell runs a late completion of an expired reserve after a new card is held, and the handler's check that no reserve is issued, beside its check that no card is held, is redundant (the gate of pull request 317, round 2, its reader B's Info I6)
    - Where: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs` line 216 (`if (card is not null && session.Card is null && session.ReserveId is null)`), line 157 and line 168 (the completion's two checks); the cells CT08 and CT15 at `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs` lines 195 and 315; at main 74582840 by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 317, round 2: "With the fix, `Card` is non-null whenever `ReserveId` is."; a mutant that removes the reserve check is equivalent ("it survives by construction; this is not a test gap"); the sequence of an expired reserve, a new card held and a late completion of the old id has no cell, and is closed by the session's clear and the ordinal id comparison, which CT08 and CT15 pin
    - Why deferred: a new cell, and at the lane's choice a code line, which a records pass does not write; owed to the next lane on the card tap handler's cells; this item stays open until a cell runs that sequence
    - Fix shape: this pass's reading: one cell for the sequence; the redundant check stays with a comment that says why, or goes
    - Source: the gate of pull request 317, round 2, its reader B's Info I6
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 317, round 2
```
**A4** (BACKLOG; only when pull request 318 is merged at Step 1; inserted right after A3; five items of eight lines, 40 lines; `{M318}` filled at Step 1):
```text
517. - [ ] Android badge module README: the build command carries a Kotlin flag that the build does not honour, so warnings do not fail the build (the gate of pull request 318, round 1: its reader A's Minor F4 and reader B's Minor M3)
    - Where: `apps/android/DatasecBadge/README.md` line 40 (`compileKotlin compileTestKotlin -Pkotlin.compiler.allWarningsAsErrors=true test`); the module's build file `apps/android/DatasecBadge/badge-core/build.gradle.kts` lines 9 to 11 (its `kotlin` block, which sets the toolchain only); at {M318} (pull request 318's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 318: "The seat measured the flag as inert: a planted deprecation printed `w:` and the build passed."; "A reader of the README will believe warnings fail the build. They do not." The code compiled with no warning line in the lane's logs (relayed)
    - Why deferred: a build file and README change, which a records pass does not write; owed to the next kit on the Android module; this item stays open until the build itself fails on a warning, or the README stops implying it
    - Fix shape: the reader's: "Until then, drop the flag from the README or say it is informational."; the gate set in the module's build file, `kotlin { compilerOptions { allWarningsAsErrors.set(true) } }`, by the same reader
    - Source: the gate of pull request 318, round 1, its reader A's Minor F4 and reader B's Minor M3
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 318, round 1
518. - [ ] Android badge set-up flow: a cancelled start leaves the flow in Working for good, so every later start returns at once, while the iOS flow ends a cancellation in Failed (the gate of pull request 318, round 1: its reader A's Minor F8 and reader B's Minor M2)
    - Where: `apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt` line 34 (`if (state == BadgeFlowState.Working) {`), line 41 (`} catch (e: CancellationException) {`) and line 42 (`throw e`); at {M318} (pull request 318's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 318: "Every later `start()` then returns at once, and the Working screen has no action."; "It never reaches `Ready`, so the flow is safe, but the user cannot recover." Reader A: the iOS model "catches every error, cancellation included, into `.failed`"
    - Why deferred: a code change and a cell, which a records pass does not write; owed to the next kit on the Android module, where a scope can cancel; this item stays open until a cancelled start leaves a state from which a start runs again, with a cell
    - Fix shape: the reader's: "reset to `Start` (or `Failed`) in a `finally` when the state is still `Working`, and should pin that with a cell."
    - Source: the gate of pull request 318, round 1, its reader A's Minor F8 and reader B's Minor M2
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 318, round 1
519. - [ ] Android badge module: the token's value and the badge id are public fields whose redaction covers their text only, so a printer or serializer that reads fields would print them (the gate of pull request 318, round 1, its reader B's Minor M1)
    - Where: `apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeSeams.kt` line 4 (`class AccessToken(val value: String) {`) and `apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeRegistration.kt` line 42 (`val badgeId: String?,`); at {M318} (pull request 318's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 318: "A reflection-based logger, serializer or crash reporter in the coming app module would print the token and the id."; "Not a defect at this head: nothing reflects". The reader names it the same shape as a Minor of the iOS package's gate (relayed)
    - Why deferred: owed to the Android app module's kit, which brings the first serializer or logger; this item stays open until these objects are kept out of any serializer, with a cell over the serialized form
    - Fix shape: the reader's: "keep these objects out of any serializer, mark them `@Transient` or wrap them, and add a cell over the serialized form once a serializer exists."
    - Source: the gate of pull request 318, round 1, its reader B's Minor M1
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 318, round 1
520. - [ ] Android build staging, outside the repository: the comment of the staged Gradle home's init script says the build files declare no repository, while the module's build file declares Maven Central (the gate of pull request 318, round 1, its reader B's Info I4)
    - Where: the coordinator's staged Gradle home, outside the repository: its init script's line 2 ("The kit's build files declare no repository; this supplies Maven Central to"); against `apps/android/DatasecBadge/badge-core/build.gradle.kts` lines 5 to 7 (`mavenCentral()` at line 6); at {M318} (pull request 318's merge) by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 318: the comment "is stale now. The script is harmless as a second `mavenCentral()`". No file of the repository is wrong
    - Why deferred: a file of the coordinator's own staging, not of this repository, which a records pass does not write; owed to the coordinator's next staging of the Gradle home; this item stays open until the comment is true or the staged home is retired
    - Fix shape: this pass's reading: the comment says the script is a second source beside the build file's own
    - Source: the gate of pull request 318, round 1, its reader B's Info I4
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 318, round 1
521. - [ ] Android build and its checks: the Kotlin plugin resolves from the implicit Gradle Plugin Portal with no lockfile or checksum file, no hosted job builds or tests the module, and code scanning covers no Kotlin (the gate of pull request 318, round 1: its reader B's Info I2 and reader A's Info F6)
    - Where: `apps/android/DatasecBadge/settings.gradle.kts` (two lines, no plugin repository block) and `apps/android/DatasecBadge/badge-core/build.gradle.kts` line 2 (`id("org.jetbrains.kotlin.jvm") version "2.5.0"`), at {M318} (pull request 318's merge) by this pass's read by GET; `.github/workflows/ci.yml` at main 74582840 names no gradle, kotlin, java or android (0 lines by this pass's case-blind grep; 17 lines name dotnet); `apps/README.md` line 4 ("Nothing here is built by CI or shipped"); code scanning's default setup lists the languages actions, csharp, python and swift, by this pass's read by GET
    - Symptom: relayed from the gate's reader B on pull request 318: "The plugin resolves from the implicit Gradle Plugin Portal."; "There is no `gradle/verification-metadata.xml` and no lockfile"; builds run offline today and no hosted job builds the module, so the reader grades it harmless for now. Reader A: "No CI job compiles or tests this Kotlin."
    - Why deferred: a build and workflow change, which a records pass does not write; owed to the kit that adds a hosted Gradle job; this item stays open until the plugin's source is pinned, the artefacts are checked, and a hosted job builds and tests the module with Kotlin in code scanning, or the coordinator accepts the gap in writing
    - Fix shape: the reader's: "A `pluginManagement { repositories { mavenCentral() } }` would limit resolution to Maven Central"; the rest is this pass's reading: a lockfile or checksum file, a hosted Gradle job, and Kotlin added to code scanning
    - Source: the gate of pull request 318, round 1, its reader B's Info I2, and reader A's section on the hosted checks and its Info F6
    - Jira: none (a backlog line only, as the coordinator's commission of this pass names it)
    - Discovered: 2026-12-12 by the gate of pull request 318, round 1
```

## PROBES (Step 3; `<sha> <file>:<line>` | the span, exactly the bytes between `<<` and `>>`; (V) = found once in that verdict file; C375 = the CLARIFICATIONS before-copy; A1's label is proved against S1, not listed)
- C375 CLARIFICATIONS:4358 | <<the planned path, where the server opens the reader on the printer and receives the card through the accessories callback, is NOT built>>
- `<M>` src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs:7 | <<(a client id and its secret, which HP takes on a register and never>>
- `<M>` src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs:8 | <<gives back), the OXPdResponseSignature validation>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<In HP's contract only `clientSecret` is write-only>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<As written, the sentence also claims HP never returns the client id.>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<a client id, and its secret, which HP takes on a register and never gives back>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs:15 | <<every client id, secret and token a cell reads was made by the>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs:16 | <<code under test inside the cell.>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs:32 | <<private const string SyntheticSecret = "test-secret-0000";>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs:34 | <<private const string SyntheticClientId = "test-client-0000";>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<This is false for KS01, which reads the file's own `SyntheticClientId` and `SyntheticSecret`>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<Only the sentence is wrong.>>
- <V>/2026-12-11_B3092_verify/VERDICT-X480-A.md (V) | <<...a cell reads is either defined here (test- prefix) or made by the code under test inside the cell>>
- `<M>` src/Datasec.Suite.Identity/README.md:31 | <<because it needs the card key, which this>>
- `<M>` src/Datasec.Suite.Identity/README.md:32 | <<library never holds.>>
- <V>/2026-12-11_B3086_verify/VERDICT-X477-A.md (V) | <<After this change the library contains the maker that reads the key on every call>>
- `<M>` src/Datasec.Suite.Identity/ICardBlobCodec.cs:4 | <<(the card key's holder, another component's: it needs the secret store's key and is not in>>
- `<M>` src/Datasec.Suite.Identity/ICardBlobCodec.cs:15 | <<(null when the user has none)>>
- `<M>` src/Datasec.Suite.Identity/README.md:39 | <<## The card blob maker>>
- `<M>` src/Datasec.Suite.Identity/README.md:63 | <<Every call returns its typed result, or throws>>
- `<M>` src/Datasec.Suite.Identity/README.md:9 | <<## What the store does>>
- `<M>` tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs:11 | <<Every serial, address, user name and password is SYNTHETIC>>
- `<M>` tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs:91 | <<127.0.0.1>>
- `<M>` tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs:167 | <<127.0.0.1>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:16 | <<Every serial, address, pin and password is SYNTHETIC>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:25 | <<private const string DeviceHost = "127.0.0.1";>>
- `<M>` tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:266 | <<127.0.0.1>>
- <V>/2026-12-11_B3101_verify/VERDICT-X484-A.md (V) | <<The values are loopback, so nothing real is exposed. The comments are still untrue as written>>
- `<M>` tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs:5 | <<its three names, its refusal and what each rule takes as proximity>>
- `<M>` src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs:17 | <<is not one of off, nfc, nfc-or-phone, nfc-or-phone-or-ble.>>
- <V>/2026-12-11_B3102_verify/VERDICT-X485-A.md (V) | <<At the head the setting has four names.>>
- <V>/2026-12-11_B3102_verify/VERDICT-X485-A.md (V) | <<a one-word fix in a later lane>>
- `<M>` tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs:94 | <<BG18_>>
- `<M>` tests/Datasec.Suite.SignIn.Tests/PhoneProximityLevelTests.cs:92 | <<[InlineData("g0a1a2a3a4a5a6a7a8a9aaabacadaeaf")]>>
- `<M>` src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgePolicy.cs:106 | <<private static bool IsPhoneBadgeId(string? badgeId)>>
- <V>/2026-12-11_B3102_verify/VERDICT-X485-B.md (V) | <<Of the nine mutants, none tests a non-hex character past position 0.>>
- <V>/2026-12-11_B3102_verify/VERDICT-X485-B.md (V) | <<The impact is small, because the form check is not authentication.>>
- <V>/2026-12-11_B3102_verify/VERDICT-X485-B.md (V) | <<a 32-character id with one non-hex character in the middle and one at the end.>>
- `<M>` src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs:216 | <<if (card is not null && session.Card is null && session.ReserveId is null)>>
- `<M>` src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs:157 | <<session.ReserveId is null>>
- `<M>` src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1CardTriggerHandler.cs:168 | <<string.Equals(completion.ActionOperationId, session.ReserveId, StringComparison.Ordinal)>>
- `<M>` tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs:195 | <<CT08_>>
- `<M>` tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs:315 | <<CT15_>>
- <V>/2026-12-12_B3103_verify/VERDICT-X486-B.md (V) | <<With the fix, `Card` is non-null whenever `ReserveId` is.>>
- <V>/2026-12-12_B3103_verify/VERDICT-X486-B.md (V) | <<it survives by construction; this is not a test gap>>
- `{M318}` apps/android/DatasecBadge/README.md:40 | <<compileKotlin compileTestKotlin -Pkotlin.compiler.allWarningsAsErrors=true test>>
- `{M318}` apps/android/DatasecBadge/badge-core/build.gradle.kts:9 | <<kotlin {>>
- `{M318}` apps/android/DatasecBadge/badge-core/build.gradle.kts:10 | <<jvmToolchain(17)>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<The seat measured the flag as inert: a planted deprecation printed `w:` and the build passed.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<A reader of the README will believe warnings fail the build. They do not.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<Until then, drop the flag from the README or say it is informational.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<kotlin { compilerOptions { allWarningsAsErrors.set(true) } }>>
- `{M318}` apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt:34 | <<if (state == BadgeFlowState.Working) {>>
- `{M318}` apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt:41 | <<} catch (e: CancellationException) {>>
- `{M318}` apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeFlowModel.kt:42 | <<throw e>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<Every later `start()` then returns at once, and the Working screen has no action.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<It never reaches `Ready`, so the flow is safe, but the user cannot recover.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-A.md (V) | <<catches every error, cancellation included, into `.failed`>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<reset to `Start` (or `Failed`) in a `finally` when the state is still `Working`, and should pin that with a cell.>>
- `{M318}` apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeSeams.kt:4 | <<class AccessToken(val value: String) {>>
- `{M318}` apps/android/DatasecBadge/badge-core/src/main/kotlin/au/com/datasec/badge/BadgeRegistration.kt:42 | <<val badgeId: String?,>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<A reflection-based logger, serializer or crash reporter in the coming app module would print the token and the id.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<Not a defect at this head: nothing reflects>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<keep these objects out of any serializer, mark them `@Transient` or wrap them, and add a cell over the serialized form once a serializer exists.>>
- `<INIT>`:2 | <<The kit's build files declare no repository; this supplies Maven Central to>>
- `{M318}` apps/android/DatasecBadge/badge-core/build.gradle.kts:6 | <<mavenCentral()>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<is stale now. The script is harmless as a second `mavenCentral()`>>
- `{M318}` apps/android/DatasecBadge/badge-core/build.gradle.kts:2 | <<id("org.jetbrains.kotlin.jvm") version "2.5.0">>
- `{M318}` apps/README.md:4 | <<Nothing here is built by CI or shipped>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<The plugin resolves from the implicit Gradle Plugin Portal.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<There is no `gradle/verification-metadata.xml` and no lockfile>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-A.md (V) | <<No CI job compiles or tests this Kotlin.>>
- <V>/2026-12-12_B3104_verify/VERDICT-X483-B.md (V) | <<A `pluginManagement { repositories { mavenCentral() } }` would limit resolution to Maven Central>>

## SCAN (every added text, before each write)
FORBID of `<R449>/r449_records.py` lines 27-29 plus `(?<![A-Za-z])(Kam|Kamil|Kreiser)(?![a-z])` (control `_by_Kam_` fires) plus `(?i)(?<![a-z0-9])(b3[01][0-9]{2}[a-z]?|r4[5-9][0-9]|x4[0-9]{2})(?![0-9])` (controls `X483`, `B3106A`, `R459` fire); added bytes ASCII 32-126 and LF. **No ALLOW** (A1 quotes no option detail). A hit: STOP. No seat id, kit number, board id, card id or branch name in the records. (Drafter ran these on A1, A3 and A4 with `{M318}` as written and as `abcd1234`: 0 hits; controls fired, and the weekday rule fired on a planted `on Sunday at`; A1 1421 B (1422 with its leading blank line), A3 12711 B, A4 8309 B, all ASCII 32-126 and LF only.)

## REFUSE AT ONCE (before `<lane>` exists; `STOPPED: NEEDS TUESDAY <which>`)
- A Stamp slot unfilled; last line not `READ-WHOLE-BY-TUESDAY: DONE`; S6 not WRITE; S7 not HOLD; S1 lacks the row's text or the note answer.
- CLARIFICATIONS, BACKLOG or RUNBOOK sha256 not S8's; CLARIFICATIONS holds `## C-396`; BACKLOG holds `^508\. `; R458 STATUS last line not `READY B3050C-R458:`...; a `<B>`/`.tools` name with b3106 or r459 (case-blind); past S5; a pane S3 does not allow. NOT a refusal: main moving past `<M>`; pull request 318 still open (A4 HELD).

## PARTITION AND HOLDS
**Yours:** `<lane>/**`, `<B>/2026-12-12_B3106A_R459_*`, CLARIFICATIONS, BACKLOG. Lane R is the ONLY writer of the records files. **Beside (none writes a records file):** the Flow 1 wiring lane of kit B3105A, if launched (its own clone; code paths only: `src/Datasec.Suite.Server/ServerHost.cs` and the files its kit names); the route credentials, caps, TryGet wait and host name are that lane's and are NOT filed here. **STOP list:** the owned paths of Step 2, other lanes' `.tools` folders and STATUS files, all of `src/`, `tests/`, `apps/`, `build/`, `contracts/`, `.github/`, `Design/**`, READMEs, SETUP_RUNBOOK, history.md, `<INIT>` and every file under `/Volumes/Datasec_DEV/TUESDAY/` (read only), Jira, GitHub, board, the printer. Records here CITE files at `<M>` or `{M318}`; they never write them. **Foreseeable breach: a Jira write; a tick of any item; a record that cites pull request 318's unlanded head; any id of a seat, kit or card in a record. Any other edit: STOP.**
**HOLDS.** Build AND encode the whole new content first, write it to a temp file beside the target, then `os.replace`; never encode CLARIFICATIONS whole as ASCII: encode and check the ADDED bytes; `cmp` the unchanged prefix against the before-copy. No history.md entry, even at wrap. Never delete (quarantine to `<lane>/_quarantine/`). Never open `3_Access_Keys/` or `.env`. No message to any human. No commit. No test, build or render.

## Questions with defaults
- **Q-1** Pull request 318 (A4, items 517 to 521): a = A4 only if 318 is merged at Step 1, its spans proved at `{M318}`; if open, A4 HELD and the rest goes on; b = hold the whole kit until 318 lands; c = A4 now, citing the open head (breaks "no unlanded branch" in records; not recommended).
- **Q-2** Ticks: a = none. Grep of the pull request numbers 311 to 318 and of the kit ids in BACKLOG gives 0 (controls fire); the card-path items that name the card report or the accessories callback (9 lines; items such as 196, 207, 255, 258, 265) are wider "after its landing" items whose other points stay open, left to the wiring lane's records pass. b = Tuesday names an item to tick (then a re-draft, not a seat edit).
- **Q-3** Jira: a = none (S7 HOLD). **Q-4** history.md: a = none.
- **Q-5** C-396's time: a = `19:43`, the minute the board row carries in `kam_rulings_today.sh`; b = the row's seconds from S1 (`kam_msgs.sh`), written into A1 by Tuesday at the stamp (A1 then re-scanned; the seat proves the time equals S1's).

## Stamp
- (S1) KAM'S WORDS (the board row of the tap, header line first, its text verbatim and its typed note verbatim or "no note"; the card print's option a label): Read by Tuesday s566 at 00:49 with `kam_rulings_today.sh 2026-12-11` (rc 0), line 34 verbatim: `19:43 [live] | Decision datasec-oxpd-card-tap-callback-correction-1211: a — Build it HP's way`; no note on the row (no `| note:` field). Card print (drafter B3106's decision_queue.sh show, relayed): status ruled, choice a, ruled_ts 2026-12-11T19:43:50.617570+11:00, option a label `Build it HP's way`. The label text is `Build it HP's way`.
- (S2) Q-ANSWERS (Q-1 to Q-5): Tuesday s566's calls (not the product owner's): Q-1 (a), and PR 318 IS MERGED (GET at the stamp: merged true, merge_commit_sha 16066f1a7907f116d255acfae6a6fecd4f98d05f), so A4 is IN SCOPE with {M318} = 16066f1a; Q-2 (a) no tick; Q-3 (a) no Jira; Q-4 (a) no history.md; Q-5 (a) 19:43 as A1 says.
- (S3) PANES (OXPd panes allowed beside): Allowed beside: the Tuesday coordinator pane %0; harness panes (bash, KamilsMacStudio); the HPSM-POC seat pane titled 'HPSM-POC layout lane A minors' (another project, never touches OXPd_2); and, if launched, ONE OXPd_2 wiring seat named Datasec/OXPd2-X487 (code paths only, never a records file). Any other OXPd_2 pane: STOP.
- (S4) MODEL (`<project>/CLAUDE.md` line 7, C-56; level opus): claude-opus-5-5, level opus, per <project>/CLAUDE.md line 7 (read by Tuesday s566: every agent on this project runs on the newest Opus, C-56).
- (S5) LATEST START AND HARD STOP (AEDT, absolute): latest start 03:00 Sat 12 Dec 2026 AEDT; hard stop 04:30 Sat 12 Dec 2026 AEDT.
- (S6) RECORDS (WRITE): WRITE
- (S7) JIRA (HOLD): HOLD
- (S8) HASHES re-read at the stamp (CLARIFICATIONS, BACKLOG, RUNBOOK, `r456_prove.py`, `r449_records.py`), main and pull request 318 by GET: Re-read by Tuesday s566 at 00:49 (shasum -a 256, first 16): CLARIFICATIONS 6cf72eb692f865f0, BACKLOG 2b94754e677f79de, RUNBOOK 5d122ca793533ead, r456_prove.py d930ee38674759b7, r449_records.py 60e550f23b789615 (all equal to MEASURED AT DRAFTING). By GET: main = 16066f1a7907f116d255acfae6a6fecd4f98d05f (PR 318's merge, one parent 74582840, apps/ only); PR 318 merged true. R458 STATUS last line begins `READY B3050C-R458:`.

READ-WHOLE-BY-TUESDAY: DONE
