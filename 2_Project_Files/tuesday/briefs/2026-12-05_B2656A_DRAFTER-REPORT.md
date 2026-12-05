STARTABLE: YES — kit B2656A (seat R420) records X278 as C-302, ticks 299, files owed item 353 for the siblings, and under JIRA WRITE attaches the new 02 Word and PDF to OXPD2-55 with one comment; selftest 97/0 in 3 prototype lanes; stamp_check 88/88, rc 0.

# B2656A DRAFTER REPORT (commission B2656, Tuesday s423)

Drafted 2026-12-05 from 20:49:45 to about 21:06 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s423/d2656a/`.

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2656A_SEAT-R420_oxpd2-records-documents-299-and-jira-02.md`, 54376 bytes, 261 lines, sha256 `80aaf936a489084da275f9f901e5e932030165bdb967c8d66e2d5264407ea9bb`, last line `READ-WHOLE-BY-TUESDAY: ____`. Sidecar: `<kit>.measured` beside it (88 lines).
- Tool: `<d>seat-tools/b2656a.py`, 1519 lines, sha256 `1b94fbb92a7e45bf2498eefca296977d181e6258d57d6634a9eec34c706bd838` (built from the B2653A tool; GitHub PR checks, the M577 table and the serial guard taken out; a Jira step and fence added from R379's `b2432b.py`).
- Order: CLAR (C-302), BACK (tick 299 + Closed line; new 353), HIST (one entry), then JIRA (2 uploads + 1 comment, slot JIRA WRITE only). Same records order as R419; Jira last, as the commission sets.
- 9 Stamp slots (STAMP, RULINGS-NEW, QUESTIONS, RECORDS, JIRA, BASE, MODEL-AND-LEVEL, HARD-STOP, PANES) + READ-WHOLE: `grep -c -E '_{4}'` = 10.

## Facts re-measured (instrument, at the time)
- Live records pins, `shasum -a 256` at 20:50:34 and again at 21:05:45: CLARIFICATIONS `e1b953da0c2884f2...`, BACKLOG `d056cadacd312aec...`, history `26b58b64fedf4533...` = the commission's prefixes = R419's after-hashes (R419 STATUS `## Records`). Unmoved.
- n/m/X: C headings 1..301 gapless; owed 1..352, 159 ticked (tool `numbers`, and `grep -c -E '^[0-9]+\. - \[x\] '` 159, control all-items 352).
- **"c5ea3a92" is NOT a commit**: it is the first 40 hex of the sha256 of `<project>/.tools/b2654a-x278/READY.manifest` (shasum `c5ea3a92d6e4aee9cd3040a8809872e8244535674da201411d10b6c277dd22e3`, = X278 STATUS `MANIFEST` line; X278 ran no git verb, project folder is not a repo).
- Diffs at source (`/usr/bin/diff` | grep `^[0-9]`): 02 `104c104`, `977c977`, `1453a1454,1455`; register `34c34`; register line 34 now `` `02:104` `` 3, `` `02:977` `` 3, `02:103` 0, `02:918` 0; pre-1205 copy `02:103` 3, `02:918` 3. `pdfinfo` 126 pages, Skia/PDF m158, created Sat Dec 5 20:45:46 2026. Word 181979 B / PDF 2625178 B, both mtime 20:46:13. sha256 Word `ac04b97a...`, PDF `54b0ba9b...` = X278 STATUS Manifest lines.
- The pre-1205 Word/PDF sha256 (`e732a59a...`, `83ea54d3...`) = the sha256 comment 41627 gives for attachments 23993/23994: what is on Jira now is the version before X278. 03 Word/PDF on disk = 23995/23996 sha256 (03 unchanged by X278).
- **OXPD2-55 is the reference issue** (GET 20:51:48, project login read in-process by key name): summary `Reference: latest OXPd 2 architecture and plan of attack (Word and PDF)`, label `oxpd-reference-docs`, status Backlog 10052; 12 attachments 23947-23954, 23993-23996 (names/sizes in the kit); comments 41468, 41627 (total 2). Control `issue/OXPD2-99999` -> 404. In kit B2432B the key appears as the reference issue (its THE AUTHORITY line, MEASURED by that drafter); R379's STATUS shows 23993-23996 + 41627 written there.
- Cards (`decision_queue.sh show <exact id>` into `<d>cards/`, read through a field filter; ids here only):
  - `datasec-oxpd-299-default-options-set-1205`: ruled a "Use the README's set, provisional", 2026-12-05T11:51:51 (C-290).
  - `datasec-oxpd-299-correction-1205`: ruled b "A drafter proposes the full set", 15:33:47 (C-293).
  - `datasec-oxpd-299-option-set-approval-1205`: ruled a "Approve as provisional", 15:46:23, detail as C-293 quotes (C-293).
  - C-233 (2026-12-03 08:29, "a, Both, in the first build") read in CLARIFICATIONS.
- Quotes in CLARIFICATIONS (grep -c -i -F): "a, Both, in the first build" 1; "a, Use the README's set, provisional" 2; "b, A drafter proposes the full set" 1; "a, Approve as provisional" 1; "it stays provisional until a read-only printer run records what the M577 supports" 1. The tool re-checks all 5 in CLAR and C-302.
- Sibling search, BACKLOG (grep -c -i -F): `WP3.13` 0, `F18` 0, `line 342` 0, `line 247` 0, `DEV-15` 0, `C-191` 0, `SCREEN-REQUIREMENTS-MATRIX` 1 (item 226 note, line 1746, another subject), `read-only status` 1 (item 299 line 2320), control `OXPd` 707. Jira JQL (`project = OXPD2 AND ( text ~ ... )`): F18 0; D19 1 and F43 1 (OXPD2-84 only, the optional P2 backlog); OQ-6 2 (OXPD2-84, OXPD2-19); "read-only status" 11 and WP3.13 5 (word-tokenised noise, not a ticket for these lines); control M577 20. No item or ticket holds the siblings -> new item 353.
- Sibling lines read at source (awk NR==n): 03:342 WP3.13 "panel admin read-only status", "F43 (panel part)"; 03:247 exit criteria "D19 moved to the console"; matrix:118 row 97 "Admin status conditional on D19/OQ-6"; matrix:258 DR-12 "...design choice D19 under OQ-6 stays his"; 02:82 F18 "a design choice that is not ruled: deviation register, OQ-6"; 02:204 F96 (left out, X278 read it still true).
- main 2e356dc0 (tool `gh api -X GET` compare and commits/main at check, 20:59 to 21:05). Panes 21:00:36: `%0 tuesday`, `%1519`, `%1520` (unnamed); no OXPd pane.

## What I ran
- Prototype lanes (`B2656A_PROTO` set, copies of live records): `proto0` (WRITE/WRITE, the first pass), `proto-none` (WRITE/NONE), `proto-hold` (HOLD/WRITE), then on the assembled kit `proto-final` (WRITE/WRITE), `proto-final-none`, `proto-final-hold`, and on the placed kit `proto-last` (selftest, check, build). Every lane: `SELFTEST: 97 cases, 0 FAIL`.
- Full dry sequence (proto-final): selftest, check, jira-check (real GETs), build, write CLAR, check, build, write BACK, check, build, write HIST, check, build, jira (refused by code: `STOP: jira refused: a prototype run has no Jira write`), manifest (`MANIFEST 9077268214e3...`). Proofs: prefix cmp rc 0; CLAR probe cmp rc 0; BACK probe cmp rc 0; BACKLOG diff hunks 3; `## C-302` at line 3726. Under NONE: C-302 holds the CJ-NONE sentence (1) and history holds H-JIRA-NONE (1); `jira` refused (`slot JIRA is NONE`). Under HOLD: every write refused (`slot RECORDS is HOLD`).
- Probes: WRITE CLAR `d65108474a5d`, NONE CLAR `c22d9b06c3d0`, BACK `268827ef7cf8` (both), history probe WRITE `53ffc735e0f1`, NONE `e399ada6b2b8`; 21 record lines scanned 0.
- Jira GETs: issue OXPD2-55 (200), its comments (200), OXPD2-84 (200), OXPD2-99999 (404), 7 JQL searches (200 each). `jira-check` in proto: `JIRA CHECK OK: ... extra none; ... plan 02_architecture.docx UPLOAD 02_architecture.pdf UPLOAD; J-55 5 lines scanned 0`.
- The Jira step (`cmd_jira`'s sequence) ran only against the selftest's in-memory fake issue: full flow (2 uploads, 1 comment, read-back EQUAL), re-run all SKIP (no POST), upload 500, comment 400 and read-back mismatch each STOP; fence refusals (PUT/DELETE/PATCH, other issue, other file, third upload, second comment, body not EQUAL, JQL without the project clause, POST in dry run) each fire.
- `stamp_check.py <kit> --init`, then the sidecar filled (88 lines), then `stamp_check.py <kit>`: **88 claims, 88 measured, 0 not measured, rc 0**.

## What I did NOT run
- No Jira POST of any kind; `cmd_jira` against real Jira never run (the kit marks its success print UNMEASURED and says a failure traceable to the tool is a STOPPED question).
- No write in the project, GitHub, mail or the board; no `decision_queue.sh` verb but `show`; no git verb in OXPd; no seat-lane run (the seat lane's selftest count is the same code path: no PROTO-gated cases remain).
- The seat's tmux commands (no seat pane exists).

## D-decisions (drafter)
- D1 Tick 299 (its own Why-deferred and notes close it at the documents pass); provisional kept visible.
- D2 No card ids in record texts (fence 7, C-293's practice, scanner refuses them).
- D3 One new item 353 for five sibling lines; F96 left out.
- D4 Two text variants for C-302 and history keyed on the JIRA slot, so a NONE stamp never records a Jira write.
- D5 Serial guard dropped (no device data in this pass).
- D6 Comment form follows 41468/41627: file lines `<name>: <bytes> bytes, last saved <stat> AEDT, sha256 <hex>` built by program; "what changed" one sentence; C-302 named.

## Q-questions for Tuesday (each default assumed in the kit)
- Q1 C-302 without card ids (commission asked for them): default none in the record; ids above. 
- Q2 STOP-CLASS: tick 299. Default TICK.
- Q3 STOP-CLASS: slot JIRA. Default WRITE.
- Q4 Order records then Jira (history says ids are in STATUS). Default as commissioned; alternative B2432B order (Jira before HIST) is a re-draft.
- Q5 One owed item for all siblings. Default yes.
- Q6 No serial guard. Default none.
- Q7 STOP-CLASS: write date 2026-12-05 only; HARD-STOP no later than 23:30.
**7 Qs (3 STOP-class).**

## The closed list, verdicts
1. Owed item 299: **TICK** with Closed line (provisional stays).
2. C-entry: **C-302** (rows, change log, DEV-16 fix, re-render 126 pages, four .pre-1205 copies, rulings by time/option/C-number).
3. History: **one entry** above R419's.
4. Siblings: **new owed item 353** (none existed: search above).
5. Jira OXPD2-55: **2 uploads + 1 comment** under JIRA WRITE; none under NONE.

## Chain inputs
Printed in the kit (### Chain step inputs): each step's inputs come from an earlier step or exist at BASE; 4d needs writes.json with CLAR, BACK, HIST and the slot JIRA WRITE.

## UNMEASURED
- `cmd_jira` against real Jira (its print and its live answers).
- The seat pane name and `$TMUX_PANE` (no seat yet).
- Whether OXPd main moves before R420 (a NOTE only).

## Candidates (outside the closed list; not in the kit)
- `03_plan-of-attack-and-build.md` was saved 2026-12-02 14:52:36, after its Word/PDF (11:28:41, = attachments 23995/23996): the 03 Word/PDF on Jira may be one change behind its Markdown (not measured what changed). A later documents pass could re-render 03 (fits owed item 353's pass).
- `Design/05_readiness-to-build.pre-1205.md/.pdf` exist (03:27 today), not X278's; another pass's copies, unrecorded here.
- C-293's set line says "eleven defaults" and lists fourteen values (X278's own FOR TUESDAY note); records text untouched.

## Outside-the-fences disclosure
- I wrote only the kit, its `.measured` sidecar (beside the kit) and this report, plus scratch under `<d>`. The placed kit was edited once after placement (line 192: the JIRA OK print marked UNMEASURED) before the sidecar was filled; the sidecar was written by `--init` and then overwritten whole by me.
- I read the project `.env` only in-process by key name (`jira_get.py`); a `grep -o -E '^(JIRA_[A-Z_]+)='` printed key names only, no value. No credential printed.
- `decision_queue.sh show` x3 (exact ids). No other verb.
