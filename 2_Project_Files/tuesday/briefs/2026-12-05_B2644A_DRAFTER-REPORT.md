STARTABLE: YES — kit B2644A (seat R417) writes C-293 to C-295, 2 ticks (312, 321), 4 notes (287, 289, 299, 313), new owed items 341, 342 and 343, and 1 history entry, in the order CLAR, BACK, HIST; 299 stays open; no Jira. Selftest 78/0; the whole sequence passed on copies; stamp_check rc 0 (78 claims, 78 measured, sidecar beside the kit). Read Q2, Q5 and Q9 before you stamp.

# B2644A drafter report (commission B2644)

## Read these first
1. **The correction card is already marked delivered.** `decision_queue.sh show` of the 15:33 correction card prints `delivered_ts: 2026-12-05T15:42:09`, artefact "the proposal + the approval card". The approval card (15:46) is NOT delivered. The 11:51 card is delivered as C-290, with the note "superseded on 299 by Kam's 15:33 b and 15:46 a, owed to the next records pass". After READY: mark the approval card delivered as C-293. Re-marking the correction card is your call; the kit's FOR TUESDAY says so.
2. **Q2: C-293 carries the set whole, not a pointer.** The proposal is a coordinator file (`tuesday/briefs/...`), and the project scanner refuses a coordinator path (`S-COORDPATH`), so no pointer to it can stand in the records. C-293 therefore holds:
   - the eleven defaults, the same for OneDrive, SharePoint, Teams and Mailflow;
   - Universal Print: no panel default;
   - the sources, in one sentence;
   - the nine questions at their defaults.
   The note under 299 carries the values in short form. The proposal's MOC line references are left out.
3. **Q5: X269's W11 RECORD is due now, but only as evidence.**
   - In both local whole-solution runs, 19 of 19 rows passed and 0 were red. The one-minute load just after was 9.79 and 17.63.
   - The sightings were at 34.99 to 51.12, so this record does not meet 289's "passes under the same local load".
   - Closing 289 on "the form recorded as known" needs your ruling.
   - So 289 gets an evidence note and stays open.
4. **Q9: owed item 343 (B2641 m1) stands either way.** It cites `MailflowRoutes.cs:12`-`:16` at the pinned 4d75e7a5, and says a change with exactly that word fix was in flight and not landed.
   - If X274 lands before R417 runs, nothing in the kit changes: the tool prints `NOTE MAIN moved` and carries on. The next records pass then ticks 343 with X274's landing.
   - B2641 m2 gets no item here; C-295 names it as in flight. If X274 does not land, the next pass must file m2.
5. **The D6 README text and B2640 m1 are one new item, 341** (Q7). The gate's own disposition reads "Records carry it with D6's README sentences".
   - PR 190 changed no README. The README has the same blob at 9033a91a and at 4d75e7a5.
   - The two D6 sentences now sit at `SV/README.md:164`-`:167` and `:607`-`:608`.
   - The Limits sentence (lane B's frozen one) says the host's own code writes no log line but the recorder's. PR 190 made that untrue: the prompt page now writes a Warning line.
6. **PR 191's merge tree is not its head's tree.** The head was made on 9033a91a and landed on 6d8ff2ca: merge tree 8d541370, head tree 524eee1f. B2635A's tool checked "merge tree = head tree", which would refuse here. This tool checks instead that:
   - the compare from the parent to the squash is one commit (ahead 1, behind 0) changing exactly the PR's files;
   - each of those files has the same blob at the squash and at the head.
   The same check runs on PR 190, whose trees are also equal (2c87c145).

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2644A_SEAT-R417_oxpd2-records-prs-190-191-and-ruling-299-set.md`
  - 69628 bytes, sha256 `85aa41608d663b48c012f51195aa0dbd16d36acf69f8aa4de3c7c41544c9e43f`, 318 lines.
  - Last line: `READ-WHOLE-BY-TUESDAY: ____`. It holds 9 `____` lines: the eight Stamp slots and the READ-WHOLE line.
  - Placed with `cp -n` from `<d>kit_final1.md`; `cmp` rc 0.
- **Sidecar:** `<kit>.measured`, beside the kit (not in scratch). sha256 `ddf1d8a973861b254ed3873e38603541791eb08ec81b506654ecf989c38a6d48`, 78 lines.
  - `stamp_check.py --init` ran on `<d>sc1/kit.md`, a byte-equal copy of the kit (`cmp` rc 0).
  - `<d>gen/fill_sidecar.py` then filled all 78 claims by program, each with a command and what it printed.
  - The sidecar was placed with `cp -n`; `cmp` rc 0.
- **stamp_check on the PLACED kit:** `stamp_check: 78 claims, 78 measured, 0 not measured`, **rc 0**.
- **Tool:** `<d>seat-tools/b2644a.py`, sha256 `c09fa56484fb0532b044e068b3800e94c81f186dd0932017528e0717e314e627` (S13 in the kit).
  - `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s417/d2644a/`.
  - It is B2635A's tool (base copy `<d>gen/b2635a_base.py`, `5cf75d11...`), with these changes:
    - new pins, numbers, fills, sources and LINE FACTS (65);
    - the three new items as one run;
    - a check of item 299's last line (in place of "280 stands");
    - a count of the proposal's shape;
    - 12 card quotes over three cards (the label rule takes any option letter);
    - the PR check by file blobs, the squash message (subject `(#n)` plus one co-author line) and the PR body's owed line;
    - three README counts.
  - It opens no `.env`.
- **The scanner gap is fixed in this tool.** `scan_line` is the ONE scan every added line passes (C texts, BACKLOG lines, the history entry): the project's `scan_record` plus `(?i)datasec-oxpd-` followed by anything. Selftest arms:
  - the project scanner misses each of this pass's three card ids (the gap, shown);
  - `scan_line` refuses each id, in lower and in upper case;
  - the project's own letter rule still fires;
  - a planted id in a C text stops the build (`S-CARD-ANY`);
  - a planted id in the history entry stops it too.
- **Stamp slots (8):** STAMP, RULINGS-NEW, QUESTIONS, RECORDS (HOLD or WRITE), BASE (40 hex), MODEL-AND-LEVEL, HARD-STOP, PANES.
  - The tool reads only RECORDS and BASE.
  - BASE must be 4d75e7a5 or a descendant of it (checked with the compare API).
- **Pins:** R416's after-hashes: CLAR `7038355d...`, BACK `e77cf694...`, HIST `a9bf33be...`. The live files were read at 16:37 and equal these; each prototype's copies equalled them too. Counts: n 292, m 340, X 153.
- **Fills:** C-299S = 293, C-L190 = 294, C-L191 = 295, N1 = 341, N2 = 342, N3 = 343, WRITE-DATE 2026-12-05.
- **Texts (15):** CT-299S, CT-L190, CT-L191, T-321, T-312, BL-NOTE-287, BL-NOTE-289, BL-NOTE-299, BL-NOTE-313, BL-I1 (the three new items) and five history lines. 71 record lines were scanned, 0 problems.

## The closed list: my verdict on each item
| # | item | verdict |
|---|---|---|
| 1 | 299: his taps at 15:33 (b) and 15:46 (a), superseding C-290 | **C-293** quotes all three taps in time order, each with its title, label, detail and store time, and no card id. Plus a **NOTE** under 299. 299 stays **OPEN**: the approval's own detail says the set "stays provisional until a read-only printer run", and 299 closes only when the documents pass writes F43 and D19. The proposal holds what s415 said: four app tables of 11 rows each (the same values), Universal Print 1 row (no panel default), nine questions with defaults, and M577 support UNMEASURED on every row. One nuance: Mailflow's orientation has a source (its sample configuration file), so Mailflow's only PROPOSED row is original size. |
| 2 | PR 190 landing (6d8ff2ca) | **C-294** and the history entry |
| 2 | 321 | **TICK**: the encoded form in `Forbidden` (`PanelScanStartDeviceTests.cs:38`-`:41`) and N29 (`:155`, `:171`); B2640 answers 6 and 7 |
| 2 | 313 | **NOTE**: its server part is closed (the line, `SignInRoutes.cs:170`-`:193`; S27, `:903`; S13's name, `:422`). The lab row (lane OXL) stays; the README's words move to 341 |
| 2 | 289 and the W11 RECORD | **NOTE (evidence), due now**; 289 stays open (Q5) |
| 2 | X269's D6 README text (`:153`-`:157` and `:596` at 06cfc211) | **NEW 341** (the sentences now stand at `:164`-`:167` and `:607`-`:608`) |
| 2 | B2640 m1 (VERDICT `:119`) | **NEW 341**, with D6 |
| 2 | B2640 I1 to I6 | named in C-294 only. I5 was settled at the squash (the message is the subject plus one co-author line) |
| 3 | PR 191 landing (4d75e7a5) | **C-295** and the history entry |
| 3 | 312 | **TICK**: L13 (`PanelAppRouteCellTests.cs:483`), `SharePointRoutes.cs:24`-`:26`, `PanelSessions.cs:367`-`:369`; B2641 answer 6 |
| 3 | 287, its fakes part | **NOTE**: `HandleIn` (`PanelFakes.cs:616`-`:641`) and L14 (`:545`); the Large column stays |
| 3 | OXPD2-92, "partial" | named in C-295. "Partial" leaves the SharePoint scan and the launcher's tiles, and the issue stays open. No BACKLOG item of its own; no Jira write |
| 3 | PR 191's D6 README route-list line | **NEW 342**: the README names `teams/scan` and `mailflow/compose` on 0 lines (control `panel/teams/channels`: 2). The receiver row at `:47` says My Drive only, and `:333`-`:334` still call the scan, compose and send routes "a later round" |
| 3 | B2641 m1 (VERDICT `:83`) | **NEW 343**, worded to stand either way (Q9) |
| 3 | B2641 m2 | not this pass's; C-295 names it as in flight |
| 3 | B2641 I1 to I7 | named in C-295 only. I6 was settled at the squash |
| 4 | C-entries PRs 190 and 191 owe | **one landing entry each, C-294 and C-295**, with the candidates below recorded inside them; no separate design entry (Q1). The candidates, with their sources: (a) PR 190's closed six-key list (Tuesday's stamped Q-D2; X269 STATUS `## Q AS STAMPED`); (b) PR 190's swallowing catch and its written reason (`SignInRoutes.cs:189`-`:192`; B2640 answer 4); (c) PR 191's outcome table and its default arm (B2641 answer 2; kit B2639 CORRECTION 2); (d) the receiver does not re-check that Teams is on (B2641 I3); (e) a token failure on create answers 503 (B2641 I2). The form that matches an existing entry for a comparable landing is the landing entry (C-283 to C-292), which records lane-internal choices inside it. |

## What I ran
- **Reads:**
  - `gh api -X GET repos/datasecau/OXPd_2/...` under OXPd's `GH_CONFIG_DIR`:
    - `commits/main`, and the open and closed pulls;
    - `pulls/190` and `pulls/191`, with their bodies, diffs and files;
    - the four commits, and the check-runs of both merges and both heads;
    - files at 4d75e7a5: the Server README, SignInRoutes, MailflowRoutes, SharePointRoutes, PanelSessions, ServerHost, TeamsRoutes, ScanRoutes, four cell files, TeamsPaths and MailflowPaths;
    - the Server README at 06cfc211 and at 9033a91a.
  - `decision_queue.sh show` of the three 299 cards (16:37:07; no other verb).
  - `kam_rulings_today.sh` (16:40:58; read only). OXPd rows of the day: 11:50, 11:51, 15:33 and 15:46; none after 15:46.
  - `tmux list-panes -a` (16:49:53): `%0 tuesday`, `%1516 Datasec/OXPd2-X270`, `%1509 Datasec/OXPd2-X274` and four unnamed panes; no records pane.
  - One read-only Jira search, by `<d>jira/jira_get.py`: GET only, the `.env` read in-process by key name and no value printed. Output in `<d>jira/search.out`.
- **Prototype lanes.** Each ran with `B2644A_PROTO` set, so every write went to `<d>proto*/records/`, which are `cp -n` copies of the live files. The GitHub reads were real. The sequence runner is `<d>gen/runseq.sh`; each log is `<lane>/logs/sequence.log`.
  - `proto1`, on `kit_draft1.md` (its texts equal the final kit's): selftest 78/0, check and build.
  - `proto-last`, on `kit_final1.md` (byte-equal to the placed kit except for the RECORDS=WRITE and BASE=4d75e7a5 lines). Each rc was 0, in this order:
    - selftest, check, build;
    - write CLAR, `head -c` prefix cmp (rc 0), cmp against the probe (rc 0), check, build;
    - write BACK, cmp (rc 0), check, build;
    - write HIST, check, build;
    - manifest: `MANIFEST 09347bfa9e570d3f1e0dd30890481fb39866f52aaca99632428b24f82d87bab0`.
    - The live after-hashes in the prototype: CLAR `dc491adc84fa...`, BACK `d09cf685c90d...`, HIST `f5b9af60589b...` (with its real clock).
  - `proto-final`: the same sequence with refusals. Each refusal returned rc 3:
    - `write HIST` before CLAR: `STOP: HIST out of order: CLAR first`;
    - `write BACK` before CLAR: `STOP: BACK out of order: CLAR first`;
    - a second `write BACK`: `STOP: BACK already written`.
    - Everything else returned rc 0, and the MANIFEST was `18c925e4...`, a different history clock.
  - `proto-hold` (RECORDS=HOLD):
    - selftest 78/0, its last case refusing as it should; check and build OK;
    - `write CLAR`, `write BACK` and `write HIST` each `STOP: write refused: slot RECORDS is HOLD` (rc 3);
    - the three records unchanged (`7038355d`, `e77cf694`, `a9bf33be`), and no `writes.json`.
- **CHECK OK** in every run: `CHECK OK: n 292 m 340 X 153; texts 15; sources 11 equal; card quotes 12; proposal 11 11 11 11 1 q9; P-G 190 191 equal; lines 65 hold; readme counts 3; same blob 1; main 4d75e7a580eb43745c876828afac6d5aab1adb84; base 4d75e7a580eb43745c876828afac6d5aab1adb84; open PRs []`. Each check takes about 26 s of GETs.
- **BUILD OK:** `BUILD OK: CLARIFICATIONS probe dc491adc84fa (C-293 to C-295); BACKLOG probe d09cf685c90d (ticks 312 321; notes 287 289 299 313; new 341 342 343); history probe e5bb5ac3689b; 71 record lines scanned 0`.
  - The BACKLOG diff has 9 hunks: the notes under 287, 289 and 299; the tick of 312 and its Closed line; the note under 313; the tick of 321 and its Closed line; and the run of 341 to 343.
  - The CLAR probe holds C-293 to C-295 once each, at lines 3632, 3658 and 3666.
- **stamp_check** on the placed kit, with its sidecar beside it: `stamp_check: 78 claims, 78 measured, 0 not measured`, rc 0.

## What I did NOT run
- No write in the project, no write to Jira or GitHub, no mail, no board post, and no `decision_queue.sh` verb but `show`. The only Jira request was the one GET search, for the R03 question.
- The seat's tmux and `cp` steps.
- `NOTE MAIN moved` and `NOTE open PRs` were never printed: main stayed at 4d75e7a5 through drafting, and no PR was open. The kit marks both UNMEASURED.
- The seat-mode branch of the date refusal in `require_write` (it is skipped under PROTO).
- X274's lane, its kit and its STATUS: read only.

## The R03 test (one sentence)
The board does not hold it:
- BACKLOG.md names `PanelRouteCellTests` on 2 lines (cells R04 and R08), and none of its 7 lines naming `R03` is this cell (they are PageRuleTests' R03 and the broker's R03).
- A read-only JQL search of project OXPD2 found 0 issues for each of `PanelRouteCellTests`, `"p-l"`, `R03` and `PanelRouteCellTests.R03`. The control, `W11`, found 5.

## Questions (defaults assumed in the kit): 11
| Q | Topic | Default |
|---|---|---|
| Q1 | A C-entry per landing | yes, C-294 and C-295 |
| **Q2 (STOP-CLASS for the stamp)** | The set in C-293 whole, or a pointer | whole: a coordinator path cannot stand in the records |
| Q3 | Order of writes | CLAR, then BACK, then HIST |
| Q4 | 313: tick or note | note: the lab row and the README's words remain |
| **Q5 (STOP-CLASS for the stamp)** | 289 and the W11 RECORD | an evidence note now; 289 stays open. Closing it on "form recorded as known" is yours |
| Q6 | Info findings | no new items |
| Q7 | The D6 README text and B2640 m1 | one item, 341 |
| Q8 | Jira | none |
| **Q9 (STOP-CLASS for the stamp)** | 343 while X274 is in flight | file it now, worded to stand either way |
| Q10 | History | one entry |
| Q11 | The date | WRITE-DATE 2026-12-05; a write on another date is refused |

## Candidates (outside the closed list; nothing filed by this kit)
1. If X274 does not land, B2641 m2 has no owed item.
2. The project's own scanner (`b1785.py` `scan_record`) still has the digit gap. This tool closes it for this pass only; a fix in `b1785.py` is a project change for a later lane.
3. The Server README's `:350` "The routes write no log line." belongs to the panel routes paragraph. It is not contradicted by PR 190, whose line is on the OXPd 1.x sign-in route. I checked this by reading the README only; nothing is filed.
4. Uncommissioned work: the documents pass for F43 and D19 (299), and the read-only M577 run that the approval's detail names.
5. The correction card's early `delivered_ts` (15:42:09) names the proposal, not a C-number.

## Chain step inputs
The table is in the kit under "Chain step inputs". Every input exists at BASE or is made by an earlier step.

## UNMEASURED
- His board rows show minutes only (11:51, 15:33 and 15:46). The C-entry quotes those minutes and the store's full times (15:33:47.173092 and 15:46:23.136578). R416's stamp named the board rows as 15:33:03 and 15:46:01.
- What the M577 supports, on every row of the set.
- How a seat run behaves once main moves past 4d75e7a5 (the `NOTE MAIN moved` branch).

## Outside the fences (disclosure)
- A hook refused one Bash call before it ran (an `=====` separator); I re-issued it.
- The decision store's prints were saved under each card's id and then copied with `cp -n` to short names (`cards/299-*.txt`), so that the kit's source table names no card id in a path. This is scratch only.
- `<d>gen/runseq.sh` was started in one Bash call that ran past the 120 s foreground limit and moved to the background. It ran the three prototype lanes in sequence, and the logs are complete for proto-last and proto-final. proto-hold had refused all three writes by 16:58:29; its last check, build and manifest were still running when this report was written.
- Everything else is under `<d>` only. The kit, its sidecar and this report were each written once: the kit and the sidecar with `cp -n`, this report with noclobber.

LAST READ: Sat  5 Dec 2026 16:59 AEDT (main 4d75e7a5 at the last check run, 16:58:29)
