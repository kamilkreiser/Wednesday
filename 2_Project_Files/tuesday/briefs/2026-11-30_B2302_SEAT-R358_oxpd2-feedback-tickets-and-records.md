From Tuesday (the Datasec coordinator seat), Datasec / OXPd 2.

# BRIEF B2302 | SEAT-R358 (records and Jira): OXPd 2, records pass part 8, after R357. **The product owner's OXPd 1.x Development Feedback v1.1 (his live-board message of 2026-11-30 07:32 with the document) and his tap of 2026-11-30 08:35 accepting all 15 recommendations of its review, filed as Jira tickets and recorded; and the landing of pull request 90 (the OXPd 1.x sign-in, two rounds and the test bounds, one squash; pull request 89 closed unmerged), nothing of any of it run on a device, a tenant, a mailbox or a Microsoft service: 21 Jira CREATES (the 22 proposed tickets of the feedback's itemisation less one, whose subject an existing ticket holds) and TWO Jira COMMENTS (evidence on OXPD2-15, the answers on OXPD2-1), all by the FROZEN program `r358_jira.py`, after a dry run; THREE C-entries (<<C-1>> the document, <<C-2>> his tap, <<C-3>> Tuesday's note on the landing); ONE tick in place (owed item <<L-198>>) with ONE `Closed:` line; ONE evidence line (under owed item <<L-196>>); THREE new owed items <<N1>> to <<N3>>; ONE history entry. Every C-number, owed number and located number is READ BY YOU at Step 2 from the files as R357 left them, never frozen here; every Jira key is printed by the program as it creates it.** MODEL OPUS. NO CODE BYTE, NO WRITE IN THE CODE REPOSITORY (no git verb there; GitHub by `gh api -X GET` only), NO JIRA WRITE BUT THE PROGRAM'S 21 CREATES AND 2 COMMENTS, NO JIRA TRANSITION, EDIT OR DELETE, NO ASSIGNEE SET, NO EXISTING ENTRY OF `CLARIFICATIONS.md` EDITED, NO LINE OF `CLAUDE.md` EDITED, NO DESIGN TEXT, REGISTER OR RUNBOOK EDITED, NO FILE UNDER `Source_Documents/` OPENED, NO AZURE CALL, NOTHING TO HP OR MICROSOFT, NO MESSAGE TO ANY PERSON BUT JIRA'S OWN NOTICES, NOTHING RUN ON OR SENT TO THE PRINTER OR ANY DEVICE, NO TEST RUN.

**The chain.** Records seat R357 (kit B2292, SOURCES row 16; PRs 86 and 87 and three taps of 06:55) ran BEFORE you and ended READY: its STATUS (SOURCES row 14) ends `READY B2292: caa131cb9d87b4e4f49f09de180d572197885863 | C-137 to C-141 | ticked owed 218, evidence 219 and 220, new owed 221 to 223 | main ca735b72`, and its `READY.manifest` (row 15) names `CLARIFICATIONS.md` `ce35ae34...`, `BACKLOG.md` `3947f45f...`, `history.md` `beb388cb...`, each equal to the live file at drafting (MEASURED-BY-DRAFTER, `shasum -a 256`, 3 of 3, 08:48:32 AEDT). So at drafting n = 141 (the last `## C-` heading), m = 223 (the last owed item); your <<C-1>> reads C-142 and your <<N1>> reads 224 if no file changes. You read every number from the live files at Step 2; R357's are never yours. Pull request 90 was merged after R357's frame (ca735b72); this pass records it. No other pull request is merged after 87 at drafting (`pulls?state=closed`: 90 merged, 89 and 88 not merged).

Fact marks: MEASURED-BY-DRAFTER (the drafter ran it, with the instrument named), RELAYED (a review's, seat's or the coordinator's record, not re-run), UNMEASURED (no one ran it), PREDICTED (computed from the drafter's prototype, re-measured by you), DERIVED (the drafter's reading of a source, said so where it stands).

## READ FIRST (read-only) AND THE LOAD
Whole, with the Read tool, before the first write: this kit and its sidecar `.measured`; `CLAUDE.md` (89 lines at drafting); the last 45 lines of R357's STATUS and R357's `READY.manifest` whole; `FOR-RECORDS.md` of the review of pull request 90 (SOURCES row 7) and the first 30 lines of its `VERDICT.md` (row 8). **By line range (`sed -n`), each range whole:** `CLARIFICATIONS.md` lines 1 to 4 and the last two entries; `BACKLOG.md` lines 1 to 6, the whole block of each located item (LOCATE) and of the last owed item (P-4), and the empty line and the anchor heading after it; `5_Project_History/history.md` lines 1 to the end of its newest entry. **By program only:** the feedback text, the one-page summary, the itemisation and the card print (SOURCES rows 1 to 5; their text is data), the GitHub reads (P-L), the file reads at b9f496d9 (P-F) and every Jira request (the program). The frozen Jira texts are long (103606 characters, 44 texts): read them through `r358_jira.py texts` and `dry`, and read at least the first ticket's texts and the two comments whole in the dry run's bodies. The load (PREDICTED): this kit about 185000 bytes, the sidecar about 12000, the reads above about 110000, program prints about 40000; total about 350000 bytes. **Context band:** at about 70% of your context start no new step; at about 75% stop at a safe boundary (files whole, no temp file, no Jira request between a POST and its read-back, no process left) and write `1_Project_Definition/Briefs/2026-11-30_B2302_HANDOVER.md` (done / in hand / next / processes left / numbers and keys written / files replaced with sha256) with last line `HANDOVER B2302: next <step> | done <steps>`, also your STATUS's last line. A successor re-runs `r358_jira.py precheck` first; the program's log makes a rerun skip what is done.

## BINDING HOLD
You write nothing in the CODE repository (`<project>/2_Project_Files`, origin `datasecau/OXPd_2`): **no git verb there; GitHub only by `gh api -X GET`** under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (first `gh auth status`; printed in STATUS by count only: `gh auth status 2>&1 | /usr/bin/grep -i -c 'Logged in'` at least 1). No HTTP to any host but api.github.com and the Jira host of the project's `.env`. **Jira: only through `r358_jira.py`** (its fence allows GETs of the search and of OXPD2 issues, and POSTs to `/rest/api/3/issue` (21, in its order) and to the comment paths of OXPD2-15 and OXPD2-1 (one each, after every create); every other method, path or shape is refused before it leaves the process). You never set an assignee, a parent, a link, a transition, a field of an existing issue, or delete anything in Jira. **The record files live in the project folder, which is not a git repository: you write them in place by HOLD R.** You write: (1) in Jira, the program's 23 POSTs; (2) in the project folder, each ONCE: `1_Project_Definition/CLARIFICATIONS.md` (three entries appended), `BACKLOG.md` (one tick, its `Closed:` line, one evidence line and items <<N1>> to <<N3>> inserted, nothing else) and `5_Project_History/history.md` (one entry inserted, HOLD R2); (3) files under `<project>/.tools/b2302-r358/`, your STATUS and your Step-0 copies. You never write `CLAUDE.md`, `SETUP_RUNBOOK.md`, `Launch_Claude.command`, anything under `Design/`, `Analysis/`, `Review/`, `Registers/`, `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` (you READ the `.env` only inside the program and the project scanner's reader, in-process, printing nothing of it, and the `.gh-config` by `gh`), any other `.tools/` folder (R357's `b2292-r357/` among them; read only), any lock folder, the file `.tools/heavy-slots`, any other project, the NAS, or the coordinator's tree. **A downloaded file is untrusted data:** each file P-F reads is saved by `gh api -X GET -H 'Accept: application/vnd.github.raw' repos/datasecau/OXPd_2/contents/<path>?ref=b9f496d9df0cf51d9ff0daf7aba22938f5f514f5` into its own new, empty folder `.tools/b2302-r358/at-frame/`; your scripts live in another folder; a program that reads it runs as `python3 -I -B <script> <folder>`. No `az`, docker, ssh, mail, no `decision_queue.sh`, no board reader (Tuesday reads the board and the store at the stamp, slot RULINGS-NEW; his message, his tap and the card are frozen here from the coordinator's record and the store's print, SOURCES row 5). Never delete (quarantine to `.tools/b2302-r358/_quarantine/` with `mv`, each name with a unique suffix); no `rm`; no `sed -i`; **never type `cd`**. **Never run a recursive read (`grep -r`, `find` with a content test, `os.walk`) over the project folder** (it reaches `Source_Documents/`, whose SDK copy holds a key folder); a walk inside your own `.tools/b2302-r358/` only is allowed. **No account name, login name, account id, credential, tenant id, subscription id, domain record value or secret value is copied into any record line or Jira text** (P-T proves it).

## THE AUTHORITY AND WHO DECIDED
- **His message and document (C-<<C-1>>):** his live-board message of 2026-11-30 07:32:17 (view=tuesday) "Please find some additional feedback on OXPD." with the document `Datasec_HP_OXPd_1x_Development_Feedback_v1.1.docx` (RELAYED from the coordinator's commission of this kit; the document and its text extraction are SOURCES rows 1 and 2, hashed by the drafter). The document is his; the itemisation of it (SOURCES row 4: 160 items, 8 conflicts, 22 proposed tickets, 15 questions) is the coordinator's, RELAYED.
- **His tap (C-<<C-2>>):** his live-board tap of 2026-11-30 08:35:56 (view=tuesday) "Decision <the card's id>: a - Accept all 15 recommendations" (his board line with the card's id left out here and its dash written as -) (RELAYED from the coordinator's commission; Tuesday re-reads the board at the stamp, slot RULINGS-NEW), ruled in the store at `2026-11-30T08:36:52.902085+11:00` (the store's print, SOURCES row 5, MEASURED-BY-DRAFTER by `decision_queue.sh show` at 08:40:57 AEDT). The card's option a, verbatim from that print: label `Accept all 15 recommendations`; detail `The 22 tickets are filed on the OXPd board with your answers in them, and the work starts in the order the feedback sets (identity and the 1.x contract first)`. The 15 recommendations he accepted are the coordinator's words in the one-page summary he read (SOURCES row 3), each quoted verbatim in C-<<C-2>> and in the tickets (by program: each of the 15 `Default:` sentences stands in that file exactly once).
- **The landing (C-<<C-3>>):** pull request 90 is the coordinator's landing (GO WITH FINDINGS at 4b82a6b by the review of the test bounds, SOURCES row 8, RELAYED), through the Datasec org ruleset with CodeQL. Its choices are the coordinator's, and C-<<C-3>> says so.
- **The filing, the tick, the evidence and the new items are this pass's,** on the coordinator's commission. **The one proposed ticket NOT created:** the itemisation's support-ids-and-redaction ticket (its item SEC-07) has the subject of the existing OXPD2-15 `[WP1.10] Logging deny-list` ("Structured logging with a deny-list of fields and a scanner, proven by a planted marker", MEASURED-BY-DRAFTER by GET at 08:42); by the commission's rule (add evidence to an existing ticket of the same subject instead of a duplicate) it is the comment J-15 on OXPD2-15. Every other proposed ticket was searched by key words and paths (THE JIRA SEARCHES) and has no ticket of its subject; the near ones are named in its body (OXPD2-24 release guard modes, OXPD2-47 the AI codes asked of Workpath, OXPD2-57 and OXPD2-28 the HP asks and the lab's firmware, OXPD2-61 the test user, OXPD2-31, OXPD2-41 and OXPD2-42 the passkey and quick-message questions).
- **Assignee: none on every create.** By the project's rule of 2026-11-24 the product owner's own OXPd actions are OXPD2 tickets assigned to him; none of the 21 asks his hands now (his approval of the v2 components and any send to HP come later and become his own tickets then; Q4).

## THE SOURCES (MEASURED-BY-DRAFTER by `shasum -a 256` and `wc -c` at 09:03:39 AEDT; you re-hash each at Step 2: a difference in rows 1 to 13 is a STOP; rows 14 to 19 are named on a difference, not a stop, but rows 14 and 15 must still pass P-0)
| row | sha256 | bytes | path |
|---|---|---|---|
| 1 | `1e1bdd1bcae269b52f30f9b9632be8d14270598b42ea40ee46fb61af2769ea3a` | 54976 | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/f-85d428088976_Datasec_HP_OXPd_1x_Development_Feedback_v1.1.docx` |
| 2 | `6fa998c3d69f9ebbac704044332f9a91ff76031486584ce3dfadae0a98d55191` | 29348 | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt` |
| 3 | `bde9ad09dc4a36989bac9512b683327efedec8b5be888c2280356d1ce7f1fd4e` | 3738 | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-11-30_kam-oxpd-feedback/OXPd_feedback_v1.1_summary_and_15_questions.md` |
| 4 | `a1ea58d1789c1a24a572f69cc681fd5417fdf6089078943e6a97468524ec8176` | 62377 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2297_OXPD-1X-FEEDBACK-ITEMISED.md` |
| 5 | `dfadea5cb8b5d025f6a9456b5aed79944dcd1b9ecefd6982ec18a3e5821d6b07` | 1717 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2302/card_feedback.txt` |
| 6 | `90cdc9b732514f7a06439ba2b80c8410c066bf112681fcbe1d0815fc580839d5` | 14241 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2300_verify/landing.txt` |
| 7 | `e8ab0440212a0285b3b9ade30fb756f942836127900aa918dc0273e94ae2cc25` | 7961 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2300_verify/FOR-RECORDS.md` |
| 8 | `4f3135f60e02f014c4b6851ba45ef5d29f224a0d80bfb3a1521a5697132820ea` | 11463 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2300_verify/VERDICT.md` |
| 9 | `3c15f67d461e976a293a94d8cbeca78ef4b1b4debc77b5d3e0560ffc60653f37` | 258 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2300_verify/squash-subject.txt` |
| 10 | `88533027800d5810c961deefe13f98eea969066d1dfd4148bdef4cf00aad2d70` | 3256 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2300_verify/squash-body.txt` |
| 11 | `0f1fccc0ca2e61a85d37e405c14312bc92ba249a961f6fd50a4c651360cb0422` | 12166 | `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md` |
| 12 | `a68ccb103df61dd97912570446ac0928f9bb45f30638af87b4b5d8ce7e7393a8` | 36997 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2302/tools/r358_jira.py` |
| 13 | `5e766b28f9b90f8f02b371e0acadee39b9f0cafd5e94a9e8d51924f1e868a078` | 54539 | `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b1785/b1785.py` |
| 14 | `95b46ec18a97ab69c14e36300972f3c074770f186ebad376c81fcf6463f9c9f7` | 16085 | `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-11-30_B2292_R357_STATUS.md` |
| 15 | `caa131cb9d87b4e4f49f09de180d572197885863de2863ba73377414bb3cb2bf` | 863 | `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2292-r357/READY.manifest` |
| 16 | `184d376880394ea53e971232f73027c6c328e4354e4f0ddb989caeea20d2a29c` | 88622 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2292_SEAT-R357_oxpd2-records-prs-86-87.md` |
| 17 | `e2b7908a610e770fa58d23c8d9776af2ca990104d6db87bf6b8787b20f81126c` | 8874 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2292_SEAT-R357_oxpd2-records-prs-86-87.md.measured` |
| 18 | `4ee3f7f271945492b2d63b909606256c724cc8a8471d4330a4a9347c6684a1d0` | 46913 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2302/tools/gen.py` |
| 19 | `572ed9492026cc5349547480c2232368cc8a856a12bd8e7a4c7061e6e86b2a89` | 2307 | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2302/tools/rows.py` |
Rows 1 to 5 are read BY PROGRAM ONLY (row 5 holds the card's id, which never enters a record line or a Jira text: S-CARD). Row 12 is the frozen program, row 13 the project's scanner it loads (you copy both into `.tools/b2302-r358/`, `cmp`, sha256).

## THE LANDING FACTS (P-L; MEASURED-BY-DRAFTER by `gh api -X GET` at 2026-11-30 08:42:41 to 09:04:22 AEDT, the first and last clocks `date` printed beside these reads; you re-measure each)
- **The frame and origin main M.** The pointers and every text are framed at `b9f496d9df0cf51d9ff0daf7aba22938f5f514f5` (the squash of pull request 90, merged 2026-11-29T21:14:28Z, 08:14 AEDT on 2026-11-30, computed), tree `ed61a374e50c4e7a81af93f2bd468f2092fe0004`, one parent `ca735b72` (R357's frame). At the drafter's read `commits/main` = b9f496d9. **The base rule:** at Step 2 read origin main as M; M must be b9f496d9 or a descendant of it (`compare/b9f496d9df0cf51d9ff0daf7aba22938f5f514f5...<M>` gives status ahead or identical and behind_by 0; control: the compare from b9f496d9 to ca735b72 gives status behind), else `STOPPED: NEEDS TUESDAY main not a descendant of b9f496d9`. Every merged pull request numbered after 90 is printed in STATUS (number, squash sha, merged time) as landed after the frame and recorded by a later pass (none at drafting). At Step 4's last re-read origin main must still equal M (else `STOPPED: NEEDS TUESDAY main moved during the run`).
- **Open pull requests:** at the drafter's read `pulls?state=open` gave 0 rows. At Step 2 print every open number, head and branch (not a stop). At Step 4's re-read a NEW open number is printed and is not a stop (a build seat may open one through Tuesday); a pull request that reads merged at Step 4 moves main: the main-moved STOP.
- **Pull request 90:** `merged` true, `merge_commit_sha` b9f496d9, head `4b82a6bbc841b4a46780d614165fca6b6762b6a5` on `b2286/x134-test-bounds`, `commits` 3 (`pulls/90/commits`: cb5c60e8 on ca735b72, tree f6320caa; 338f49e8 on cb5c60e8, tree 6e4f5e93; 4b82a6bb on 338f49e8, tree ed61a374), `changed_files` 24 (6 added, 18 modified, by `pulls/90/files`), additions 3122, deletions 102; the squash's tree ed61a374 equals the head's (each read). **Pull request 89:** closed, `merged` false, head `338f49e8d18a92d421480a3c52edc824fa0750db` (`b2280/x131-n1-round2`).
- **At the squash:** `commits/b9f496d9.../check-runs` 7 runs, each `completed` `success`: `Analyze (python)`, `Analyze (csharp)`, `Analyze (actions)`, `linux`, `windows`, `rules`, `secret-scan`; `code-scanning/alerts?state=open&ref=refs/heads/main` 0 rows (control: `code-scanning/alerts/4` reads 1 object, state dismissed). **The landed subject** begins `OXPd 1.x sign-in: the prompt page starts a Microsoft sign-in from the device's context header` (its first 80 characters equal the review's `squash-subject.txt`'s, SOURCES row 9; you print `subject True`). The hosted test totals (3474 on both legs of the head's push run) are RELAYED from the review; this pass does not re-run the hosted reader.

## THE POINTERS (P-F; MEASURED-BY-DRAFTER over each file read at b9f496d9 by `gh api -X GET` (contents, raw) and `awk NR==n`; you re-measure each in your own `at-frame/` copy and print the line; control: each fragment with its last character changed reads absent)
| id | file at b9f496d9 | line | fragment the line holds |
|---|---|---|---|
| F-1 | `src/Datasec.Suite.Server/ServerHost.cs` | 64 | `` new Oxpd1CheckedAgentEndpoint( `` |
| F-2 | `src/Datasec.Suite.Server/ServerHost.cs` | 92 | `` app.MapPost(DeviceRoot + "/{serial}/notifications" `` |
| F-3 | `src/Datasec.Suite.Server/ServerHost.cs` | 93 | `` app.MapPost(DeviceRoot + "/{serial}/{target}/{operation}" `` |
| F-4 | `src/Datasec.Suite.Server/ServerHost.cs` | 94 | `` app.MapPost(Oxpd1AgentRoute.Path `` |
| F-5 | `src/Datasec.Suite.Server/README.md` | 218 | `` The OXPd 1.x route checks the device's callback credential `` |
| F-6 | `src/Datasec.Suite.Server/README.md` | 232 | `` Code scanning (CodeQL's `` |
| F-7 | `src/Datasec.Suite.Server/README.md` | 234 | `` they stand until a context is bound to its device `` |
| F-8 | `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj` | 4 | `` Datasec.Suite.Adapters.Oxpd2.csproj `` |
| F-9 | `.github/workflows/ci.yml` | 49 | `` dotnet publish src/Datasec.Suite.Server `` |
| F-10 | `.github/workflows/ci.yml` | 80 | `` dotnet publish src/Datasec.Suite.Server `` |
| F-11 | `build/release_guard.py` | 8 | `` No file of a release artefact is HP's OXPd2Lib assembly `` |
Also measured at b9f496d9 (no pointer in a text): the README holds `are not built` on 0 lines and `callback credential` on 6 (the control). **The design-text pointers the tickets cite at ca735b72 (02 line 1271 and 941, 03 line 569, the panel files) are RELAYED from the itemisation (SOURCES row 4) and said so in each text;** the drafter re-read 02 line 1271 (`| N-2 | Microsoft's page inside a frame`), 02 line 941 (`| D33 | Release order across platforms`) and 03 line 569 (`| N-2 |`) with `awk NR==n` over the live design files at drafting (those files equal R357's manifest: P-6).

## THE PREDECESSOR, PRIOR WORK AND THE NUMBERS (Step 2; a precondition of every write; every count by program, case-blind unless the kit says exact, each with its control)
- **P-0 (the predecessor).** The slot PREDECESSOR names R357's STATUS (`<project>/1_Project_Definition/Briefs/2026-11-30_B2292_R357_STATUS.md`) and its manifest (`<project>/.tools/b2292-r357/READY.manifest`). The STATUS's last line begins `READY B2292: ` and holds `C-<a> to C-<b>` and `new owed <x> to <y>` (parse by program: a to b = 137 to 141, x to y = 221 to 223, else REFUSE 4); the manifest's sha256 first 40 hex equals the 40 hex of that READY line (`caa131cb9d87b4e4f49f09de180d572197885863` at drafting); for each of `CLARIFICATIONS.md`, `BACKLOG.md` and `history.md` the manifest holds exactly one line naming the file with a 64-hex value, and **each live file's sha256 equals it** (no write after R357). Control: a planted manifest line one hex off reads UNEQUAL. Any other result: REFUSE 4.
- **P-7 (CLARIFICATIONS, the C-base).** The headings `^## C-(\d+)$` (exact) run 1 to `n` with no gap and no repeat; `n` = b (141); the last heading is `## C-n`. `<<C-i>>` = n + i.
- **P-4 (BACKLOG, the owed base).** Under `## Owed` and above `## The no-hardware work packages and their Jira keys` (each exact, once), the first lines `^(\d+)\. - \[( |x)\] ` run 1 to `m` with no gap; `m` = y (223); item m's block ends on the line before one empty line and that heading. `<<Ni>>` = m + i. A block is the first line plus the lines matching `^ {3,4}- ` after it. Every line this kit inserts uses four spaces.
- **P-5 (history).** Line 1 `# OXPd 2: project history (newest at top)`, line 2 empty, line 3 starts `## `, ends `(records seat)` and holds `the landings of pull requests 86 and 87` (R357's entry).
- **PRIOR WORK (nothing of this pass exists yet).** In each of the three record files, lines holding (case-blind, fixed): `pull request 90` 0, `b9f496d9` 0, `4b82a6bb` 0, `Development Feedback` 0, `Accept all 15` 0, `Please find some additional feedback` 0, `oxpd-feedback-v1-1` 0, `stand until a context` 0 (the drafter's read at drafting: 0 for each pattern in each file; control: `pull request 87, merged` reads 1 in `CLARIFICATIONS.md` and 1 in `BACKLOG.md`). Any hit: print the line whole; a STOP. In Jira, `r358_jira.py precheck` is the prior-work check (the batch label on 0 issues not in its own log; every search as at drafting).
- **P-6 (unchanged).** `CLAUDE.md` (sha256 `0f1fccc0...` at drafting), `SETUP_RUNBOOK.md` (`bb3b51f8...`), `Design/02_architecture.md` (`7ca385fe...`) and `Design/03_plan-of-attack-and-build.md` (`389c4c53...`): sha256 before Step 4 equals after, and equals these (a difference before you start is a STOP).
- **P-T (the texts hold no forbidden value).** Over every frozen text unfilled and filled: 0 hits of `datasec-oxpd-` (S-CARD), 0 hits of any 24-hex Jira account id (`[0-9a-f]{24}`), 0 hits of the values of `JIRA_EMAIL` and `JIRA_API_TOKEN` (read in-process, never printed; the program's fence also refuses a body holding either); control: each planted in a scratch line reads 1.

## LOCATE (Step 2; by program over the live files; each result printed with the item's number and first line whole)
Each rule is a PROPERTY first; the search follows. "Open" is `[ ]`.
- **L-198:** the item a records pass filed for the host route that mapped the bare agent endpoint. Search: the one item whose first line's text after `N. - [ ] ` starts exactly `Server host: the OXPd 1.x agent route maps the landed agent endpoint that checks no caller`. Exactly 1, open (the drafter's read: 198). Action: TICK and BL-CLOSE-198 after its last line.
- **L-196:** the landing item of pull request 76. Search: the one item whose first line's text after `N. - [ ] ` starts exactly `The landing of pull request 76 (`. Exactly 1, open (the drafter's read: 196). Action: BL-EV-196 after its last line.
- The two numbers are distinct and below m. Any other count, or an item already `[x]`: `STOPPED: NEEDS TUESDAY LOCATE <id> <count and numbers>`. Controls (selftest): each search on a scratch copy with the item removed reads 0, doubled reads 2.

## HOW A FROZEN TEXT IS READ
Every text stands in a fenced block whose first line is `[[TEXT <id>]]`; the text is every line after the id line up to the closing fence, joined by line feeds, no line feed at its end. Its characters, lines and sha256 (UTF-8, unfilled) are in THE FROZEN TABLE: **check every one BEFORE filling; a difference is a STOP.** Fill-ins are `<<NAME>>`, replaced by program only; **no `<<` may remain in anything you write.** The record fills: `<<WRITE-DATE>>` `date +%Y-%m-%d` at the write; `<<HHMM>>` the clock of the history write from `date`, once; `<<C-1>>` to `<<C-3>>` from P-7; `<<N1>>` to `<<N3>>` from P-4; `<<L-198>>`, `<<L-196>>` from LOCATE; `<<KEYS>>` the 21 keys of `.tools/b2302-r358/facts/keys.json` in the program's create order (the order of THE JIRA TABLE), joined by `, `; `<<NKEYS>>` `21`; `<<KEY-TK08>>` that file's key of TK-08; `<<BL-OLD8>>` and `<<BL-NEW8>>` the first 8 hex of `BACKLOG.md`'s sha256 before and after PART 2, from your own prints. The Jira texts take only `<<C-1>>`, `<<C-2>>` and `<<WRITE-DATE>>` from you (in `fills.json`); the program fills the keys. **A Jira text's paragraphs are its blocks split on an empty line; each paragraph is one ADF paragraph of one text node (the project's `adf_doc`).** **His document's words in the texts** are its text extraction's lines, by line number, generated by the drafter's program (`gen.py` with `rows.py`, SOURCES rows 18 and 19): consecutive lines of one item joined by ` | `, its non-ASCII signs written in ASCII by a fixed map (U+2028 to a space, U+2013 and U+2014 to `-`, U+00D7 to `x`, U+00B7 to `-`, U+201C and U+201D to `'`, U+2192 to `->`, U+000C dropped) and nothing else changed; each text says so. Your Step 2 proves it: for every `The document's words, line(s) a to b: "<q>"` paragraph, the map applied to lines a to b of SOURCES row 2 joined by ` | ` (empty lines skipped) equals `<q>` (the drafter's run: 149 of 149 quote paragraphs of the Jira texts and 13 of 13 quotes of C-FB EQUAL, control: a quote one character off UNEQUAL (True)). **The card and the summary:** C-RUL's title, label, detail and `ruled_ts` each stand in SOURCES row 5 exactly once, and each of the 15 answers stands in SOURCES row 3 exactly once (the drafter's run: 4 of 4 and 15 of 15).

## PART 1: THE CLARIFICATION ENTRIES (`1_Project_Definition/CLARIFICATIONS.md`, ONE rewrite by HOLD R, the SECOND write of Step 4, after PART 3)
**Three entries, in this order: C-FB (his message and document, 07:32), C-RUL (his tap, 08:35), C-L90 (Tuesday's note on the landing).** His message and tap are written in the form of the earlier live-board entries (C-137 to C-139: his words with the board's own time, the question as the card's title, the coordinator's recommendation, the option's detail, the store's time of the ruling; no card id). **The edit, and nothing else:** after the file's last line feed append, for each text in order, one empty line, the text and one line feed. **The text rule:** every added line passes `scan_record` with 0 problems and holds 0 bytes above 126. **The proof by program:** the new file equals the old bytes followed by exactly the added bytes; `^## C-` headings rise by exactly 3 and run 1 to n + 3 with no gap. The file holds bytes above 126 already: encode only the added text and check those bytes.
```
[[TEXT C-FB]]
## C-<<C-1>>

His live-board message of 2026-11-30 on this project at 07:32, with the board's own time stamp, read by the coordinator's message reader (view=tuesday), and the document he attached to it, kept by the coordinator and named here by its file name and sha256. HIS WORDS ARE HIS.

> his live-board message of 2026-11-30 07:32 (view=tuesday): Please find some additional feedback on OXPD.

> the document he attached: Datasec_HP_OXPd_1x_Development_Feedback_v1.1.docx, 54976 bytes, sha256 1e1bdd1bcae269b52f30f9b9632be8d14270598b42ea40ee46fb61af2769ea3a; its text as the coordinator extracted it, 469 lines, sha256 6fa998c3d69f9ebbac704044332f9a91ff76031486584ce3dfadae0a98d55191

> its status (line 11): "Design direction endorsed in review; production implementation remains conditional"

> its revision (line 13): "1.1  |  27 November 2026  |  OXPd 1.x scope correction"

> its executive decision (line 16): "Retain the existing functional-parity scope, using OXPd 1.x as the provisional target. Amend the embedded design system before implementing the 52 screens. Prioritise lightweight, task-first workflows over desktop Microsoft 365 layouts."

> its priority definitions (lines 20 to 25): "P0 - Blocker | Resolve or document an approved technical exception before the affected workflow is implemented or released. | P1 - Required revision | Incorporate into the v2 screen design and test against the agreed acceptance criteria. | P2 - Enhancement | Separate product-owner decision and backlog item; do not expand functional parity silently."

> its instructions to the development team (lines 28 to 31): "Use the v1 mock IDs, source requirement references and STYLE.md traceability; preserve all approved functionality. | Resolve OXPd 1.x SDK version, authentication, native navigation and device capability dependencies first. | Create reusable components and explicit state variants; submit revised designs and test evidence for review before production changes. | Scope correction: the source cover says OXPd 2, but references OXPd 1.x browser constraints. This revision assumes OXPd 1.x as advised by Datasec; confirm exact SDK versions and deployment architecture before implementation. The 19 conditional items remain open."

> its P0 on the Microsoft authentication flow, H3 (line 103): "The v1 design proposes interactive Microsoft sign-in inside an iframe (p.5). Microsoft documents that Entra interactive prompts cannot render in an iframe; do not work around frame protections or proxy/collect user credentials. [R4] Evaluate supported top-level authentication with HP, or a customer-tenant-hosted smartphone authentication transaction bound to the specific device session. Use device-code flow only when explicitly permitted by tenant policy. [R5]"

> its P0 on the OXPd 1.x implementation contract (line 106): "Record exact 1.x SDK/API version, firmware, browser, usable viewport, font support, keyboard, lifecycle and device capabilities. Use only documented 1.x interfaces; keep any OXPd2 adapter out of the initial release."

> its row H3 (lines 123 to 125): "H3 - p.5 Microsoft number match | P0 | Replace iframe-dependent interaction with a supported flow. Keep Microsoft-owned UI untouched. Demonstrate success, cancel, MFA and Conditional Access denial."

> its required repository deliverables (line 419): "Shared server-rendered templates, small ES5 scripts, bounded lists, compressed PNG previews, capability/policy configuration, test fixtures and changelog. Separate mock APIs from production; no OXPd2 dependency."

> its implementation instruction (line 421): "Inspect the repository and licensed OXPd 1.x SDK before code changes. Confirm target generation; report conflicting requirements. Do not invent methods, simulate production success, change token boundaries or introduce dependencies/scope without approval. Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout."

> its acceptance tests AT-03 and AT-08 (lines 431, 432, 441 and 442): "AT-03 - Authentication | Supported methods succeed under approved policy; denied/expired/replayed/wrong-device transactions fail safely. No interactive Entra iframe dependency. | AT-08 - Capabilities | Correct 1.x SDK/browser and device eligibility verified; unsupported features absent or explained. No unapproved OXPd2 dependency."

> its approval gates (line 451): "Gate A - SDK and identity proof. Gate B - component and representative mock approval. Gate C - functional parity and device/security UAT. Gate D - release readiness and approved exceptions. Record actual hardware, firmware, tenant policy, expected/actual outcome, evidence reference and reviewer for every test."

> its reference boundary (line 456): "Public references checked 27 November 2026. OXPd 1.x SDK and actual hardware are authoritative for the implementation; OXPd2 is reference context only."

Tuesday's reading, nothing wider. The document reviews the project's screen designs v1 (52 mocks of 27 November 2026, the designs he said he would work through, C-99) and instructs the development team, with OXPd 1.x as the provisional target. Its quotes above are its own text: cells of one table row are joined by ' | ', its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes), and nothing else is changed; every other instruction of it is quoted in the Jira ticket that carries it. The coordinator itemised it against the design, the owed list, his recorded words and the code at main ca735b72 (relayed, not re-run by the records pass): 160 items, 8 points where it differs from his earlier words or from the design, 22 proposed tickets and 15 questions, put to him on the board with a recommendation each; his answer is C-<<C-2>>. Two of the 8 points are the largest. First, the design's default for the Microsoft sign-in tries Microsoft's page in a frame first (N-2 of `02_architecture.md`), resting on his words of 2026-11-20 in C-60 ("display 2 digit in iframe"), which this document reverses for the Microsoft page (line 103 above); the sign-in code landed since (C-<<C-3>>) sends the panel browser to Microsoft's page as a full page, never in a frame. Second, the server the build publishes today references and serves the OXPd 2 adapter, which line 106 above says to keep out of the initial release; his tap of 2026-11-24 that OXPd 1.x ships first (C-81) agrees with the document, and design decision D33, both adapters in release 1, does not. NOT settled by the document alone: which of his earlier words it replaces, which C-<<C-2>> answers. Nothing is sent to HP or to any person, nothing is run on, connected to or sent to the printer, and no design document and no register is changed, by this entry.
```
```
[[TEXT C-RUL]]
## C-<<C-2>>

His live-board tap of 2026-11-30 on this project at 08:35, with the board's own time stamp, read by the coordinator's message reader (view=tuesday) and the decision store's print of the card. It is written as his live-board answer, not as the board line, so that no card id stands in this file; the card's title is given as the card gives it. HIS TAP IS HIS.

His tap on this project's card that put to him the 15 questions of the coordinator's review of his feedback document (C-<<C-1>>):

> his live-board answer of 2026-11-30 08:35 (view=tuesday) to the question 'OXPd: your 1.x feedback v1.1, 15 questions, one tap if you accept my recommendations': a, Accept all 15 recommendations

> the coordinator's recommendation, not his word: a, Accept all 15 recommendations

> the option he chose, its detail: The 22 tickets are filed on the OXPd board with your answers in them, and the work starts in the order the feedback sets (identity and the 1.x contract first)

> the store's time of the ruling (the coordinator's entry of his tap): 2026-11-30T08:36:52.902085+11:00

The 15 recommendations he accepted, each as the one-page summary he read gives it (the coordinator's words, his answers by his tap):

> 1, Microsoft sign-in frame: Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped.

> 2, OXPd 2 in the first release: the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery.

> 3, Phone-side sign-in alternative: not built; it comes back to you with options only if the full-page test on the M577 fails.

> 4, Colours: the feedback's colour set replaces the playbook colours in the v2 designs.

> 5, Passkey on the sign-in screen: stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it.

> 6, Teams quick access: not in the first release; moved to the optional backlog.

> 7, Mailflow quick messages: not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later.

> 8, Administrator status screen: not built until you rule on the server-console design choice; read-only if approved.

> 9, Designs before more panel code: library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after.

> 10, Release prompt, if the user declines: continue to the apps (not sign out), and never release on timeout.

> 11, Mail body: plain or rich text: plain text, recorded as a deviation until the Workpath team says what the shipped app sends.

> 12, Scan to Me tile: not in the first release.

> 13, Nexus AI telemetry: not in the first release; reporting stays Log Analytics only, as your w15 answer said.

> 14, Administrator controls over delete/edit and administrator-published destinations: not in the first release; the user's own Microsoft permissions decide.

> 15, Font: the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed.

Tuesday's reading, nothing wider. Settled by his tap: each of the 15 recommendations above is his answer. Where one differs from an earlier word of his or from the design, the later answer governs and the earlier entry stands as written: question 1 and his words in C-60 on the frame; question 3 and his words in C-60 on the phone; question 4 and his words in C-95 on the playbook's style; question 5 and his tap in C-86 on the passkey; question 2 and design decision D33. The tickets the option's detail names were filed on the project's Jira board by the records pass of <<WRITE-DATE>>: <<NKEYS>> new tickets, <<KEYS>>, each quoting the document's own lines and the answer it rests on, and one proposed ticket, on support ids and redaction in the logs, added as evidence to the existing logging ticket OXPD2-15 rather than filed twice; the questions and answers are also noted on the master list OXPD2-1. Each ticket is unassigned: none needs his hands now, and his approval of the v2 components (question 9) and any send to HP stay his. NOT settled by his tap: the v2 screen designs and components, which wait for his approval; the order of the work inside the option's detail, which is the coordinator's; every fact the document names as unconfirmed. The card's title, recommendation, detail and paragraph are the coordinator's. Nothing is sent to HP or to any person, nothing is run on, connected to or sent to the printer, and no design document and no register is changed, by this entry.
```
```
[[TEXT C-L90]]
## C-<<C-3>>

Tuesday's note, nothing wider, written by the records pass of <<WRITE-DATE>>. Pull request 90, merged on 2026-11-30 at 08:14 AEDT as b9f496d9, lands the OXPd 1.x sign-in as one squash of three commits: its two rounds (the prompt page answers the device's browser with a redirect to Microsoft's sign-in page; the callback redeems the code once, reads the user's Graph profile, answers a page that closes, and ends only the sign-in its state started; the agent route checks the device's callback credential first; a checked post-prompt answers Succeeded with the session handle) and a third commit that ends each call of the server tests' two raw-socket helpers at 30 s and gives every CI job a time limit. Its tree equals the reviewed head's, and its checks read 7 of 7 success at the squash. It needs no printer, and nothing of it has run on a device, a tenant or a Microsoft service. It rests on his word to build of 2026-11-20 (C-42) and his tap of 2026-11-30 06:55 on the two code-scanning alerts (C-137). This note corrects no word of his or of any earlier entry and changes no row of the first-run plan (C-84, C-87, C-88).

Two choices of that landing are the coordinator's, neither his nor HP's, and are written here so that no later reader takes either for a ruling. First, the two rounds landed together with the test bounds as one squash of three commits in a new pull request, and pull request 89, which carried the two rounds, was closed unmerged, where the detail of his tap in C-137 named one squash of rounds 1 and 2. Second, the landing went ahead with record points owed: the server README's sentence that the two code-scanning results 'stand until a context is bound to its device' no longer matches the alerts' dismissed state, and the logging rule's shapes (owed item <<N1>>); what the device record, the Microsoft sign-in work and the registration still owe (owed item <<N2>>). The review's Minor finding, on how the landing reads code scanning, was a step of the coordinator's landing. The sign-in sends the panel browser to Microsoft's page as a full page, never in a frame, which is his answer to question 1 in C-<<C-2>>; whether the panel's browser follows the redirect and draws Microsoft's page is unmeasured (ticket <<KEY-TK08>>). The landing discharges owed item <<L-198>>, ticked by the same records pass, and bears on owed item <<L-196>>.

His words in C-42 and C-137 are his; every reading in this note is the coordinator's.
```

## PART 2: THE BACKLOG EDIT (`BACKLOG.md`, ONE rewrite by HOLD R, the THIRD write of Step 4)
**The edits, and nothing else, all built on the bytes read once:**
1. **Tick:** the first line of `<<L-198>>`: the one byte ` ` of `[ ]` becomes `x`, found by the line's own prefix `<N>. - [`.
2. **Lines after an existing item's last line** (each one line, inserted with its own line feed directly after the block's last line): `<<L-198>>`: BL-CLOSE-198. `<<L-196>>`: BL-EV-196.
3. **New items:** BL-TEXTS, BL-L90, BL-FB (numbers <<N1>> to <<N3>>, in that order), directly after item m's last line, no empty line between them; the empty line and the anchor heading follow them unchanged.
**The proof by program (by POSITION, never by text):** removing the inserted lines at their positions and un-ticking the ticked byte gives the old bytes exactly; each inserted line equals its filled text; the ticked line differs from its old line in exactly one byte; the owed first lines run 1 to m + 3 with no gap; items <<N1>> to <<N3>> are `[ ]`; every added line `scan_record` 0 and 0 bytes above 126; `cmp` the unchanged spans against the before-copy.
```
[[TEXT BL-TEXTS]]
<<N1>>. - [ ] Server sign-in texts: the README's sentence that the two code-scanning results of the sign-in's start stand until a context is bound to its device no longer matches the two alerts, dismissed as won't fix on the product owner's tap (C-137); and the logging rule's shapes
    - Where: `src/Datasec.Suite.Server/README.md:232` to `:234`, at main b9f496d9 (pull request 90, merged as b9f496d9), by this pass's read
    - Symptom: The README's limits say CodeQL's `cs/user-controlled-bypass` reports the two conditions that decide the prompt page's start, and that they stand until a context is bound to its device; alerts 4 and 5 read dismissed as won't fix since 2026-11-29T19:57Z (C-137), while their results stay in the analysis (relayed: the reader of the review of pull request 90 read the head's csharp analysis at 2 results with 0 open alerts). The unbound start the sentence names is still true (the same limits, (a) to (d)). Also relayed, from the reader of the review of the sign-in's second round: the logging rule's shapes, any prefix of the category (finding m1). Graded Minor and Info, not blocking
    - Why deferred: a text change owed to the next commit of the server, with no new round of the sign-in, by the review's own note; this item stays open until it lands
    - Source: the readers of the reviews of the sign-in's second round (findings m1 and m2) and of pull request 90 (Info I2; GO WITH FINDINGS at 4b82a6b), 2026-11-30, relayed by the latter's notes for the records
    - Jira: none (searched before filing: `stand until a context` in 0 issues of Jira OXPD2, by this pass)
    - Discovered: 2026-11-30 by the readers of the two reviews
```
```
[[TEXT BL-L90]]
<<N2>>. - [ ] The landing of pull request 90 (the OXPd 1.x sign-in, its two rounds and the test bounds, one squash; pull request 89 closed unmerged): what the device record, the Microsoft sign-in work and the registration still owe, its deviations and the other record points of its kits and reviews, not yet filed
    - Where: the 24 paths of pull request 90 (6 added, 18 modified: 11 under `src/Datasec.Suite.Server/`, 2 under `src/Datasec.Suite.Adapters.Oxpd1.Agents/`, 8 under `tests/Datasec.Suite.Server.Tests/`, 1 under `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/`, `.github/workflows/ci.yml` and 1 under `build/tests/`), with the device's credential at `src/Datasec.Suite.Server/README.md:218`, at main b9f496d9 (pull request 90, merged as b9f496d9), by this pass's read
    - Symptom: Pull request 90 is three commits on the branch `b2286/x134-test-bounds`, cb5c60e8 (round 1) on ca735b72, 338f49e8 (round 2) and 4b82a6bb (the test bounds), squashed onto ca735b72 with one parent, its tree ed61a374 equal to the reviewed head's: 24 files, 3122 lines added and 102 removed; checks 7 of 7 success at b9f496d9 and 0 open code-scanning alerts on main, by this pass's read. Checked by the seats and re-measured by the reviews' readers (relayed): the server tests 114; the whole solution 3474 tests with 0 failed on both hosted legs of the head; rules over 889 files; 117 unit tests; 25 planted faults, each seen red; red first, the base with the two new cells ran to its 180 s wall; the last review's probes of seven shapes per helper each as predicted, the bound at 30.00 s. Owed to the device record (relayed): the sign-out notification is off in the record; the record carries no network credential, so a real device's calls are answered 401; the binding of a context to its device, until then the README's limits (a) to (d). Owed to the Microsoft sign-in work: the callback's code kept out of the logged address (a form post), and the id token's name claims. Owed to the registration (the product owner's Azure steps, relayed): the redirect address on the server's host name at `/oxpd1/signin/callback`, the permission User.Read, the three settings and the secret's name in the vault. Deviations to record (relayed): the base's hosted reading taken from one push run, because a re-run of pull request 89 doubled the job names; one doc-comment line allowed byte for byte by a static check; the seat's checks script re-run once after a case-blind host pattern, its first output kept in quarantine. Named limits (relayed): a hang outside the two helpers is bounded only by the job limit; the second branch of the bound has no cell; how GitHub ends a job at its limit is unmeasured; the planted silent server's disposal waits on its accept loop with no bound (Info I1). Nothing has run against a device, a tenant or a Microsoft service
    - Why deferred: the device record's work, the Microsoft sign-in work, the registration and the next server change own the points above (owed item <<N1>> for the texts); the deviations go to the deviation register by a later pass; none of the points above is a breach today by the readers' grading
    - Source: the kits' records, the seats' records and the readers' records of the reviews of the sign-in's two rounds and of the test bounds, 2026-11-30 (the last GO WITH FINDINGS at 4b82a6b), by this pass's read of the last review's notes for the records, which carry the earlier two
    - Jira: none (searched before filing: `b9f496d9` in 0 issues of Jira OXPD2, by this pass)
    - Discovered: 2026-11-30 by the kits of the sign-in's two rounds and of the test bounds, by the readers of their reviews and at the landing
```
```
[[TEXT BL-FB]]
<<N3>>. - [ ] The product owner's OXPd 1.x Development Feedback v1.1 and his answers to its 15 questions (C-<<C-1>>, C-<<C-2>>): the design text, the screen designs and the code it changes, filed as Jira tickets, not yet done
    - Where: the design text (`1_Project_Definition/Design/02_architecture.md`, its N-2 and D33, and `03_plan-of-attack-and-build.md`), the screen designs v1 (52 mocks), the panel module `src/Datasec.Suite.Panel/`, and the server's composition and CI publish (`src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:4`, `.github/workflows/ci.yml:49` and `:80`), at main b9f496d9, by this pass's read and the coordinator's itemisation at ca735b72
    - Symptom: Until the tickets land: the design still tries Microsoft's page in a frame first (N-2), though the landed sign-in opens it as a full page; the server the build publishes references and serves the OXPd 2 adapter, which his answer to question 2 keeps out of the 20 December OXPd 1.x delivery; the panel pages set no colour and their targets are under 44 px; no screen designs v2, design system, requirements matrix, device matrix or acceptance record exist. Itemised by the coordinator (relayed): 160 items; of the 62 that can be checked against the design and the code, 9 met, 32 partly, 19 not met and 2 in conflict
    - Why deferred: each point is a ticket on the board, the work in the order the option's detail of his tap sets (identity and the 1.x contract first); new panel screens wait for his approval of the v2 components (question 9); this item stays open until the design text and the release artefact carry his answers
    - Source: his live-board message of 2026-11-30 07:32 with the document, and his tap of 2026-11-30 08:35, option a; the coordinator's itemisation of the document
    - Jira: <<KEYS>>, filed by this pass after its searches of Jira OXPD2 for each ticket's subject, and evidence on OXPD2-15
    - Discovered: 2026-11-30 by the product owner's document
```
```
[[TEXT BL-CLOSE-198]]
    - Closed: ticked in place by the records pass of <<WRITE-DATE>>: pull request 90 (merged on 2026-11-30 as b9f496d9) registers the checked agent endpoint, with the device's callback credential, on the host (`src/Datasec.Suite.Server/ServerHost.cs:64`), and the server README now says the OXPd 1.x route checks the device's callback credential (`src/Datasec.Suite.Server/README.md:218`), by this pass's read; a real device's calls are answered 401 until the device record carries its network credential (owed item <<N2>>)
```
```
[[TEXT BL-EV-196]]
    - Evidence added by the records pass of <<WRITE-DATE>> (no new item; it bears on this item's host wiring): pull request 90 (merged on 2026-11-30 as b9f496d9) wires the checked endpoint onto the host's OXPd 1.x agent route (`src/Datasec.Suite.Server/ServerHost.cs:64` and `:94`), by this pass's read; the credential written into the device's agent record, the same check in front of the accessories callback and the device run stay owed, and this item stays open
```

## PART 3: JIRA (the FIRST write of Step 4; slot JIRA WRITE; by `r358_jira.py write` only)
**23 POSTs, in this order: the 21 creates of THE JIRA TABLE (top to bottom), then J-15 (comment on OXPD2-15), then J-1 (comment on OXPD2-1). Any other request: the program's fence refuses it.** Each create's body is exactly `{"fields": {"project": {"key": "OXPD2"}, "issuetype": {"id": "10030"}, "summary": <TK-nn-S>, "description": <adf_doc of TK-nn-D's paragraphs>, "labels": <the table's labels>}}` (five `fields` keys; no assignee, parent, link, priority or due date; type 10030 `Task`, as OXPD2-15's own `issuetype` reads, checked by `precheck`). Labels: `oxpd-feedback-v1-1` on every create (a new label, in the board's `oxpd-` family; on 0 issues at drafting, control `labels = "no-hardware"` 23 and `labels = "oxpd-kamil-action"` 8, MEASURED-BY-DRAFTER at 08:44), and `no-hardware` (the board's label for work that needs no printer, tenant or answer) on the 15 that need none. Each create is read back by GET (summary EQUAL, paragraphs EQUAL by `adf_paras`, labels, type and project as sent, no assignee, no parent, no attachment; a one-character mutant of the summary UNEQUAL), logged `create` at once and `verify-create` after. A comment's body is exactly `{"body": <adf_doc of its paragraphs>}`, read back by GET of its id (paragraphs EQUAL), and the issue's status, labels, assignee and resolution EQUAL to `precheck`'s with its comment total one more. **THE SKIP RULE (in the program):** before each create, the batch label's search: an issue whose summary EQUALS the create's is SKIPPED (logged `skip-create`, its key used) only if its paragraphs EQUAL the text, else `STOPPED: NEEDS TUESDAY jira <id> exists as <key> with another description`; a labelled issue that is neither in the log nor equal to a frozen summary is a STOP. A comment EQUAL to one on its issue is SKIPPED; one that starts with the same 60 characters but is not EQUAL is a STOP. **Any other answer, a time-out or an UNEQUAL read-back: the program STOPS** (last line `STOPPED: NEEDS TUESDAY jira ...`); never retry by hand; re-run `write` only after Tuesday's answer (its log makes a rerun skip what is done). At least 3.2 s between POSTs. The program reads its no-write limit from you (`--no-write-from`, HARD STOP minus 10) and stops at a file `.tools/b2302-r358/HOLD`.
**THE JIRA TEXT RULE (the project's `scan_jira`, not the records rule):** on each summary and each paragraph of the FILLED texts; the union of codes per text EQUAL to THE JIRA TABLE (the program checks it). Standing in the descriptions: `S-DQUOTE` (his document's words are quoted in double quotes); `S-WORD:gate` in 9 texts, only inside quotes of his document (its "capability gate", "Gate A" and the answer to question 9's "(Gate B)"); `S-BNUM` in TK-01-D only, inside the quote of his document's line 468, which names the screen designs' own number. Never: `S-NAME`, `S-CARD`, `S-URL`, `S-BTICK`, `S-NEWLINE`, `S-ASCII`, `S-PLACEHOLDER`, or any other `S-WORD`.

### THE JIRA TABLE (MEASURED-BY-DRAFTER: the codes by the project scanner's copy over the texts filled with prototype values; the labels as the program holds them)
| # | T-id | what (the summary, first 90 characters) | labels | path | texts | scan_jira codes, summary / description (must EQUAL) |
|---|---|---|---|---|---|---|
| 1 | TK-01 | Records: the product owner's OXPd 1.x feedback v1.1 in the project's records, and the scre | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-01-S, TK-01-D | (none) / S-BNUM S-DQUOTE S-WORD:gate |
| 2 | TK-02 | Design docs 02 and 03 amended for the feedback v1.1: Microsoft's sign-in as a full page, n | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-02-S, TK-02-D | (none) / S-DQUOTE S-WORD:gate |
| 3 | TK-03 | Screen Designs v2.0: all 52 mock ids revised for the P1 items, the shared anatomy, the sta | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-03-S, TK-03-D | (none) / S-DQUOTE S-WORD:gate |
| 4 | TK-04 | Embedded Design System v1.0 and a device-profile HTML prototype (Compact, Standard, Large) | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-04-S, TK-04-D | (none) / S-DQUOTE |
| 5 | TK-05 | Panel shell v2: tokens, header/context/content/footer frame, 44 px targets, 48 to 56 px pr | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-05-S, TK-05-D | (none) / S-DQUOTE S-WORD:gate |
| 6 | TK-06 | Common state templates (the 14 state variants) and the AI01 to AI09 error mapping | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-06-S, TK-06-D | (none) / S-DQUOTE |
| 7 | TK-07 | Sign-in prompt page and hub screens H1, H2, H4, H5 and H6: badge first, eligible methods o | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-07-S, TK-07-D | (none) / S-DQUOTE |
| 8 | TK-08 | H3 proof on the M577: Microsoft's sign-in as a top-level page (success, cancel, MFA, Condi | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-08-S, TK-08-D | (none) / S-DQUOTE |
| 9 | TK-09 | Release artefact: the OXPd 1.x delivery of 20 December carries no OXPd 2 adapter, proved b | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-09-S, TK-09-D | (none) / S-DQUOTE |
| 10 | TK-10 | OXPd 1.x implementation contract and device compatibility matrix: SDK and API version, fir | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-10-S, TK-10-D | (none) / S-DQUOTE S-WORD:gate |
| 11 | TK-11 | Next-user isolation and cache suite: Home/Back, exit, timeout, browser restart, sign-out,  | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-11-S, TK-11-D | (none) / S-DQUOTE |
| 12 | TK-12 | Ambiguous-result reconciliation for print, upload, send and enrolment: no duplicate job, a | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-12-S, TK-12-D | (none) / S-DQUOTE |
| 13 | TK-14 | Authorisation and policy evidence: Conditional Access claims challenges, step-up per resou | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-14-S, TK-14-D | (none) / S-DQUOTE |
| 14 | TK-15 | OneDrive panel v2: list by default, tiles with full names, drawer, Select mode, item actio | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-15-S, TK-15-D | (none) / S-DQUOTE S-WORD:gate |
| 15 | TK-16 | SharePoint and Teams panel pages with the capture workflow: destination, scan and preview, | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-16-S, TK-16-D | (none) / S-DQUOTE |
| 16 | TK-17 | Mailflow panel pages and the server-side mail HTML sanitiser: list first, reading view, co | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-17-S, TK-17-D | (none) / S-DQUOTE |
| 17 | TK-18 | Universal Print and common pages: job list, preview and options, settings, registration re | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-18-S, TK-18-D | (none) / S-DQUOTE S-WORD:gate |
| 18 | TK-19 | Accessibility, layout and performance validation on the device: WCAG 2.2 AA contrast, targ | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-19-S, TK-19-D | (none) / S-DQUOTE |
| 19 | TK-20 | Traceability and approval points: requirement rows to tests, decision records in the feedb | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-20-S, TK-20-D | (none) / S-DQUOTE S-WORD:gate |
| 20 | TK-21 | Optional backlog (P2), no build without the product owner's approval: Teams quick access,  | `oxpd-feedback-v1-1, no-hardware` | `/rest/api/3/issue` | TK-21-S, TK-21-D | (none) / S-DQUOTE |
| 21 | TK-22 | HP and Microsoft facts to confirm: font licence and device fonts, the 1.x budgets, WebAuth | `oxpd-feedback-v1-1` | `/rest/api/3/issue` | TK-22-S, TK-22-D | (none) / S-DQUOTE |
| 22 | J-15 | comment: the support-id and redaction points of item SEC-07, as evidence | (none) | `/rest/api/3/issue/OXPD2-15/comment` | J-15 | S-DQUOTE |
| 23 | J-1 | comment: the 15 questions and his answers, the keys filed | (none) | `/rest/api/3/issue/OXPD2-1/comment` | J-1 | S-DQUOTE S-WORD:gate |
23 rows (21 creates, 2 comments). TK-13 of the itemisation is not a create: it is J-15 (Q1).

### THE JIRA SEARCHES (MEASURED-BY-DRAFTER at 08:44:19 AEDT by GET, `project = OXPD2 AND ( text ~ "\"<phrase>\"" )`; the program's `precheck` re-runs each and STOPS on any difference, keys of its own log aside)
Census at drafting: 64 issues (`issuetype is not EMPTY`), OXPD2-1 to OXPD2-64, 59 `Task` (10030) and 5 `Epic` (10000). Controls: `skeleton` 7 issues, `azbridge` `['OXPD2-1']`, `zzqxnonexist` none. Per proposed ticket, two key words or paths were searched; a hit names the ticket checked by summary and description (none of the same subject but OXPD2-15):
| ticket | phrase | keys at drafting | read as |
|---|---|---|---|
| TK-01 | `requirements matrix` | none | - |
| TK-01 | `Development Feedback` | none | - |
| TK-01 | `Registers` | OXPD2-1, OXPD2-57, OXPD2-61 | the master list and two of his actions: no matrix ticket |
| TK-02 | `frame first` | none | - |
| TK-02 | `D33` | none | - |
| TK-03 | `Screen Designs v2` | none | - |
| TK-03 | `screen design` | none | - |
| TK-04 | `design system` | none | - |
| TK-04 | `prototype` | none | - |
| TK-05 | `panel shell` | none | - |
| TK-05 | `touch target` | none | - |
| TK-05 | `Datasec.Suite.Panel` | none | - |
| TK-05 | `PanelAssets` | none | - |
| TK-06 | `state template` | none | - |
| TK-06 | `AI01` | OXPD2-47 | OXPD2-47 is the Workpath question on the AI codes (Done): not this subject |
| TK-07 | `sign-in prompt page` | none | - |
| TK-07 | `badge first` | none | - |
| TK-07 | `SignInRoutes` | none | - |
| TK-08 | `number match` | OXPD2-59 | OXPD2-59 is his action on sign-in videos: not this subject |
| TK-08 | `Conditional Access` | OXPD2-2, OXPD2-32 | OXPD2-2 the phase-0 kit, OXPD2-32 the Workpath CA question: not this subject |
| TK-09 | `Adapters.Oxpd2` | none | - |
| TK-09 | `release guard` | OXPD2-8, OXPD2-24 | OXPD2-24 is the guard's release mode and name rule; the OXPd 2 adapter in the 1.x artefact is not its subject (named in TK-09-D) |
| TK-09 | `release_guard` | OXPD2-8, OXPD2-24 | as release guard |
| TK-09 | `ServerHost` | none | - |
| TK-10 | `compatibility matrix` | none | - |
| TK-10 | `firmware` | OXPD2-1, OXPD2-2, OXPD2-27, OXPD2-28, OXPD2-29, OXPD2-38, OXPD2-56, OXPD2-60, OXPD2-62 | questions and actions on firmware; none is a device matrix (OXPD2-28 named in TK-10-D) |
| TK-11 | `next-user` | none | - |
| TK-11 | `no-store` | none | - |
| TK-12 | `duplicate job` | none | - |
| TK-12 | `partial success` | none | - |
| TK-12 | `Datasec.Suite.Jobs` | none | - |
| TK-13 | `redaction` | none | - |
| TK-13 | `deny-list` | OXPD2-1, OXPD2-15, OXPD2-24 | OXPD2-15 [WP1.10] Logging deny-list: THE SAME SUBJECT, so TK-13 is the evidence J-15 |
| TK-13 | `Datasec.Suite.Logging` | none | - |
| TK-14 | `claims challenge` | none | - |
| TK-14 | `step-up` | none | - |
| TK-15 | `Select mode` | none | - |
| TK-15 | `OneDrive panel` | none | - |
| TK-16 | `capture workflow` | none | - |
| TK-16 | `Teams` | OXPD2-1, OXPD2-55 | OXPD2-1 the master list, OXPD2-55 the reference documents: not this subject |
| TK-17 | `sanitiser` | none | - |
| TK-17 | `quick messages` | OXPD2-1, OXPD2-41, OXPD2-42 | OXPD2-41 (Done) and OXPD2-42, Workpath questions: named in TK-21-D |
| TK-17 | `Datasec.Suite.Mailflow` | none | - |
| TK-18 | `Universal Print` | OXPD2-1, OXPD2-2, OXPD2-6, OXPD2-18, OXPD2-48, OXPD2-49 | the phase 4 epic, the encoder and Workpath questions: no panel-page ticket |
| TK-18 | `PDF password` | none | - |
| TK-19 | `WCAG` | none | - |
| TK-19 | `accessibility` | none | - |
| TK-20 | `traceability` | none | - |
| TK-20 | `Gate A` | none | - |
| TK-21 | `Scan to Me` | none | - |
| TK-21 | `Nexus AI` | none | - |
| TK-22 | `HP Forma` | none | - |
| TK-22 | `WebAuthn` | OXPD2-1 | OXPD2-1, a comment of the master list: not a ticket of this subject |
| controls | `skeleton` | OXPD2-8, OXPD2-20, OXPD2-21, OXPD2-22, OXPD2-23, OXPD2-24, OXPD2-25 | control (at least 1) |
| controls | `azbridge` | OXPD2-1 | control (exactly OXPD2-1) |
| controls | `zzqxnonexist` | none | control (none) |
56 phrases (53 per-ticket, 3 controls), each in the program's PHRASES.

**The frozen texts of PART 3** (the program checks each against THE FROZEN TABLE; you read them through `dry`):
```
[[TEXT TK-01-S]]
Records: the product owner's OXPd 1.x feedback v1.1 in the project's records, and the screen requirements matrix seeded from its itemisation
```
```
[[TEXT TK-01-D]]
BLUF: Enter the feedback v1.1 in the project's records and seed the screen requirements matrix, one row per item of its itemisation (source id, priority, SDK or API dependency, permission, capability check, acceptance test, disposition).

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Done in part by the records pass that filed this ticket: the document and his answers to its 15 questions are C-<<C-1>> and C-<<C-2>>, and the questions and answers are noted on OXPD2-1. Owed: the matrix in Registers/, with all 160 items; item PF-2 (Mailflow excluded at 4.3 inches or smaller) is already met by the design (02_architecture.md, the panel classes) and is recorded as met.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): none (records work). Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, RD-4, OD-2, CI-2, RB-1, RB-2.

The document's words, line 16: "Retain the existing functional-parity scope, using OXPd 1.x as the provisional target. Amend the embedded design system before implementing the 52 screens. Prioritise lightweight, task-first workflows over desktop Microsoft 365 layouts."

The document's words, lines 20 to 25: "P0 - Blocker | Resolve or document an approved technical exception before the affected workflow is implemented or released. | P1 - Required revision | Incorporate into the v2 screen design and test against the agreed acceptance criteria. | P2 - Enhancement | Separate product-owner decision and backlog item; do not expand functional parity silently."

The document's words, lines 28 to 31: "Use the v1 mock IDs, source requirement references and STYLE.md traceability; preserve all approved functionality. | Resolve OXPd 1.x SDK version, authentication, native navigation and device capability dependencies first. | Create reusable components and explicit state variants; submit revised designs and test evidence for review before production changes. | Scope correction: the source cover says OXPd 2, but references OXPd 1.x browser constraints. This revision assumes OXPd 1.x as advised by Datasec; confirm exact SDK versions and deployment architecture before implementation. The 19 conditional items remain open."

The document's words, lines 396 to 397: "Decision record format | For each open item: decision ID, screen ID, source requirement, proposed resolution, owner, SDK/API evidence, test results, approval date and status. Pending decisions remain visible in the requirements matrix. No invented API endpoints or capabilities."

The document's words, line 418: "Screen requirements matrix with source IDs, priority, SDK/API dependency, permission, capability gate, acceptance test and disposition. Device compatibility matrix and UAT/security validation guide."

The document's words, line 421: "Inspect the repository and licensed OXPd 1.x SDK before code changes. Confirm target generation; report conflicting requirements. Do not invent methods, simulate production success, change token boundaries or introduce dependencies/scope without approval. Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout."

The document's words, line 456: "Public references checked 27 November 2026. OXPd 1.x SDK and actual hardware are authoritative for the implementation; OXPd2 is reference context only."

The document's words, line 468: "Source: OXPd Screen Designs v1, B2158 (27 November 2026), pp.1-54. Source cover says OXPd 2; p.1 cites 1.x browser limits. Datasec advises 1.x as target; exact SDK/runtime remains to be confirmed. Internal Analysis, STYLE.md and SDK materials were not supplied. No hardware test, certification or code inspection was performed."

None of the 15 questions bears on this ticket.

Depends on: none. Waits on: none.

Done when: the matrix exists in Registers/ with one row per item (160), each with the fields above, and the project's records name it.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-02-S]]
Design docs 02 and 03 amended for the feedback v1.1: Microsoft's sign-in as a full page, no OXPd 2 adapter in the 1.x release, panel profiles, a design-system section, the P0/P1/P2 rule
```
```
[[TEXT TK-02-D]]
BLUF: Amend 02_architecture.md and 03_plan-of-attack-and-build.md for the feedback: the frame-first default of N-2 dropped (Microsoft's page as a full page of the panel browser), D33 split (the OXPd 1.x delivery without the OXPd 2 adapter), the three panel profiles, a design-system section, the SEC-01 to SEC-08 mapping, the document's four approval points A to D mapped onto the plan's exit criteria, the device list and the P0/P1/P2 rule.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Today the design text differs from his answers: N-2 of 02_architecture.md (line 1271 at main ca735b72, and 03 line 569) says test 1 tries the frame first, and D33 (02 line 941) says both adapters ship in release 1, by the itemisation's read. His answers to questions 1 to 3 settle both.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): none (design text). Requirement rows the itemisation names: F12, F17, F97. Feedback items covered (the review's own ids where the document gives none): G4, PF-1, PF-6, PF-9, PF-12, AU-1, AU-2, SC-H1b, SC-S1, SC-S3, SC-M2, SEC-03, SEC-04, ST-3, CR-10, GT-1, GT-2, WP0, RD-5.

The document's words, lines 20 to 21: "P0 - Blocker | Resolve or document an approved technical exception before the affected workflow is implemented or released."

The document's words, lines 92 to 100: "Compact (4.3-inch class) | Single column; sequential preview/settings; reduced metadata. Mailflow excluded in v1 at 4.3 inches or smaller. | QR eligibility, viewport, touch targets, native keyboard. | Standard (8-inch class) | 800 x 600 source baseline; list/tile and simple split layouts. | M577 FS 5.10.0.7 capture; actual native bar and usable viewport. | Large (10.1-inch class) | Expanded previews and optional additional columns. | Measure actual resolution and layout; do not upscale blindly."

The document's words, lines 102 to 104: "P0 - Microsoft authentication flow (H3) | The v1 design proposes interactive Microsoft sign-in inside an iframe (p.5). Microsoft documents that Entra interactive prompts cannot render in an iframe; do not work around frame protections or proxy/collect user credentials. [R4] Evaluate supported top-level authentication with HP, or a customer-tenant-hosted smartphone authentication transaction bound to the specific device session. Use device-code flow only when explicitly permitted by tenant policy. [R5] | Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, lines 106 to 107: "Record exact 1.x SDK/API version, firmware, browser, usable viewport, font support, keyboard, lifecycle and device capabilities. Use only documented 1.x interfaces; keep any OXPd2 adapter out of the initial release. | Treat source-reported 2-3 MB budget, 10 s script cap, ES5 and no SVG/alpha/gradients as conservative provisional limits. Confirm against the partner SDK and physical devices. Use server-rendered HTML, minimal ES5 scripts, bounded DOM, paginated lists and compressed preview images. Avoid SPA frameworks, modern CSS/JS and untested browser APIs. [R1-R2]"

The document's words, line 109: "Candidate devices: M577 first, then eligible 5800, 6800, 8801, 4301 and installed-base models. Verify OXPd 1.x support and firmware individually; no support is presumed."

The document's words, line 141: "Pull-print identity and cloud app authorisation must remain distinct. A badge mapping may support a policy-authorised release path without granting broad Microsoft 365 access. Step-up must be enforced whenever the selected resource requires it."

The document's words, lines 230 to 232: "SharePoint capture workflow | Choose destination -> scan and preview -> complete required metadata -> upload and verify. A file upload followed by a failed metadata update is a partial failure; retain the authorised object identifier and offer safe recovery without silently creating another document. | Revalidate access to any pinned or recently used destination at execution time. Preserve the source restriction that metadata is not captured on the OneDrive shared-library scan route unless separately approved."

The document's words, line 271: "Enforce recipient and send restrictions through the authorised Microsoft service and applicable customer policy. Validate how sensitivity labels, DLP and attachment limits are actually enforced; do not claim the panel can independently enforce all Purview policies. Sanitise mail HTML server-side and restrict navigation, scripts and unnecessary remote content. Verify that a send retry cannot inadvertently transmit a second message."

The document's words, lines 329 to 332: "SEC-03 - Authorisation | Enforce least-privilege resource permissions server-side; distinguish identity from authorisation. Never bypass Conditional Access or claim device compliance without evidence. | SEC-04 - Data | Keep application services, document processing, temporary content, secrets and preferences in the approved customer-controlled environment. No unapproved external credential vaults, telemetry or east-west device traffic."

The document's words, line 344: "Use common templates rather than separate layouts. Each state must declare the actual operation phase, permitted next action, whether data has been committed, and what happens if the user leaves the device. Only advertise approved offline functions."

The document's words, lines 381 to 383: "C5 | New Server: Connected tile | Define source and meaning of connectivity status."

The document's words, lines 403 to 404: "WP0 - Discovery / P0 | Inventory mocks, STYLE.md and licensed 1.x SDK. Confirm exact SDK, firmware and browser; close authentication, native navigation and UP dependencies. Record decisions."

The document's words, line 418: "Screen requirements matrix with source IDs, priority, SDK/API dependency, permission, capability gate, acceptance test and disposition. Device compatibility matrix and UAT/security validation guide."

The document's words, line 451: "Gate A - SDK and identity proof. Gate B - component and representative mock approval. Gate C - functional parity and device/security UAT. Gate D - release readiness and approved exceptions. Record actual hardware, firmware, tenant policy, expected/actual outcome, evidence reference and reviewer for every test."

His answer to question 1 (Microsoft sign-in frame), the recommendation he accepted: "Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped."

His answer to question 2 (OXPd 2 in the first release), the recommendation he accepted: "the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery."

His answer to question 3 (Phone-side sign-in alternative), the recommendation he accepted: "not built; it comes back to you with options only if the full-page test on the M577 fails."

Depends on: the records ticket of this feedback. Waits on: none (his answers are given).

Done when: 02 and 03 carry each change above with its source (the feedback item and C-<<C-2>>), no line of either still says the frame is tried first or that both adapters ship in release 1, and each document's change log names this ticket.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-03-S]]
Screen Designs v2.0: all 52 mock ids revised for the P1 items, the shared anatomy, the state variants, and H3 without a frame
```
```
[[TEXT TK-03-D]]
BLUF: Revise the 52 screen designs of v1 into Screen Designs v2.0 (a design revision, not a platform version), keeping every v1 mock id and its source requirement, for every P1 item of the feedback, the shared screen anatomy, the state variants and H3 drawn as Microsoft's own full page, in the feedback's colour set.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP2.3, WP3.13. Requirement rows the itemisation names: F2, F4, F7, F10, F12, F17, F32, F35, F76, F79, F86, F88, F94. Feedback items covered (the review's own ids where the document gives none): G2, G3, G5, G7, DS-1, DS-3, DS-4, DS-6, DS-9, H1, H2, H3, H4, H5, H6, H7, SC-H1a, O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, S1, S2, S3, S4, S5, S6, T1, T2, T3, T5, M1, M2, M3, M6, M7, M8, M9, U1, U2, U3, U4, C1, C2, C3, C4, C5, C6, C8, C9, ST-1, ST-2, RD-1.

The document's words, line 16: "Retain the existing functional-parity scope, using OXPd 1.x as the provisional target. Amend the embedded design system before implementing the 52 screens. Prioritise lightweight, task-first workflows over desktop Microsoft 365 layouts."

The document's words, lines 22 to 23: "P1 - Required revision | Incorporate into the v2 screen design and test against the agreed acceptance criteria."

The document's words, line 28: "Use the v1 mock IDs, source requirement references and STYLE.md traceability; preserve all approved functionality."

The document's words, lines 41 to 55: "Primary navy | #0D293C - header | Action blue | #0075AD - primary action | Canvas | #F1F5F9 - background | Selected | #E5F3FA - selection | Surface | #FFFFFF - content | Secondary text | #475569 - metadata | Success | #16734A | Warning / error"

The document's words, line 58: "Use HP Forma DJR Office only if licensed and supported by the target browser; otherwise use a tested resident sans-serif. Prefer optimised opaque PNG assets and solid borders. Avoid SVG, alpha, gradients, unsupported glyphs and decorative effects under the provisional 1.x baseline."

The document's words, lines 63 to 72: "Screen title | 24-28 CSS px | Body / filenames | 16-18 / 17-18 px | Section title | 20-22 px | Metadata | 14-16 px | Primary button | 18-20 px text"

The document's words, lines 80 to 81: "Shared screen anatomy | Header: application, navigation, user and Sign out. Context: breadcrumb, search or selection. Content: bounded, paginated lists or previews. Footer: primary action and cancel/back. Use measured native navigation/keyboard clearances; verify CSS positioning on-device."

The document's words, line 85: "Use labelled controls, visible selection, meaningful focus order, accessible names, keyboard clearance, and alternatives to swipe, pinch or long-press. Test localisation, timeout warnings and seated use."

The document's words, lines 117 to 137: "H1 - p.3 Sign-in prompt | P0/P1 | Prioritise physical employee badge and HP Secure Authentication digital badge; retain approved QR/BLE and Microsoft methods. Separate passkey and device code; show only eligible methods. Validate QR scanning and reader status. | H2 - p.4 Confirming account | P1 | Show actual method and confirmed state; use indeterminate progress unless real milestones exist. Provide recoverable failure/timeout behaviour. | H3 - p.5 Microsoft number match | P0 | Replace iframe-dependent interaction with a supported flow. Keep Microsoft-owned UI untouched. Demonstrate success, cancel, MFA and Conditional Access denial. | H4 - p.6 First card enrolment | P0/P1 | Verify authenticated identity and enrolment authorisation before binding. Cover duplicate badge, rejection, expiry, cancellation and confirmed completion; do not imply mandatory one-time enrolment for every tenant. | H5 - p.7 Release prompt | P0/P1 | Use explicit release/cancel actions; define whether declining continues to apps or signs out. Countdown reflects policy; never release after timeout unless expressly authorised. | H6 - p.8 Releasing jobs | P1 | Distinguish job submitted, released, device-reported completion and failure. Cancel affects only cancellable jobs; define stay-signed-in and timeout behaviour. | H7 - p.9 AI01-AI09 errors | P1 | Map real error codes to safe user language, contextual retry/alternate sign-in and support reference. QR help must use approved destination; avoid exposure of tokens or account data."

The document's words, lines 139 to 140: "H1 hierarchy and security constraints | Top: Sign in to this printer. Two prominent options: tap physical badge; use digital employee badge. Alternate Microsoft sign-in and conditional passkey/device-code options beneath. If QR is enabled, reserve adequate quiet zone and readable size and state which app scans it. Never show a simulated QR or unsupported option in production."

The document's words, lines 151 to 186: "O1 - p.10 List view | P1 | Default to list. Larger filenames, row hit targets and visible Print/Select controls; label scan destination 'Scan to this folder'. | O2 - p.11 Tile view | P1 | Keep optional tile view; constrain thumbnails and provide readable/truncated names with access to full names. | O3 - p.12 Navigation drawer | P1 | Clear distinction between Exit, app navigation and Sign out; close drawer without activating underlying controls. | O4 - p.13 Multi-select | P1 | Visible Select mode as an alternative to long-press. Count selection; separate print from destructive actions. | O5 - p.14 Item actions | P1 | Separate rename, details and delete; fix clipped controls in modal. Preserve extension rules and confirm destructive operations. | O6 - p.15 Create folder | P1 | Inline duplicate/invalid-name errors; preserve input and verify native keyboard clearance. Server must enforce conflicts. | O7 - p.16 Search | P1 | Enlarge recent-search targets; add loading/empty/failed states and result location. No cross-user history. | O8 - p.17 Shared library sites | P1 | Show recent authorised sites without blocking on full enumeration, if supported. Indicate paging/loading accurately. | O9 - p.18 Libraries | P1 | Handle long names and paging; do not imply an exhaustive library list if API returns only first page. | O10 - p.19 Library columns | P1 | Default to essential metadata; use actual field definitions. Synthetic status/amount/due values are examples only. | O11 - p.20 Edit columns | P1 | Validate types, required fields, write permission and error recovery. Test keyboard and compact profile exclusions. | O12 - p.21 Scan to folder | P1 | Show full destination, filename, scan settings and preview. Confirm upload outcome; protect against duplicate retry."

The document's words, lines 196 to 222: "S1 - p.22 Sites | P1 | Show authorised sites; prioritise existing recent items. Administrator-published destinations require separate approval. | S2 - p.23 Site search | P1 | Explicit site search scope; empty state and safe retry, no cross-user recent terms. | S3 - p.24 Libraries | P1 | Validate inferred layout against source behaviour. Handle long names and supported pagination. | S4 - p.25 Library columns | P1 | Use actual library schemas, not synthetic pill semantics; limit default columns by profile. | S5 - p.26 Column chooser | P1 | Advanced sort/group/column settings; maintain readable results and permitted preferences. | S6 - p.27 Scan with fields | P1 | Guide destination, scan/preview, required metadata and upload. Validate actual required field types and partial success. | T1 - p.28 My teams | P1 | Validate inferred team list; favour names and permitted access rather than unneeded counts. | T2 - p.29 Channels | P1 | Validate inferred selection path and supported channel types; show correct destination and permission. | T3 - p.30 Channel files | P1 | Reuse file browser; enforce channel/drive permissions and capability-aware actions."

The document's words, lines 226 to 228: "T5 - p.32 Scan to channel | P1 | Display actual channel file destination; distinguish upload from any supported notification outcome."

The document's words, lines 240 to 248: "M1 - p.33 Inbox | P1 | Replace three-pane default with list-first layout; open a dedicated reading view. Keep approved folder/filter/search functions. | M2 - p.34 Read mail | P1 | Prioritise attachments and Attach scans and reply; sanitise message HTML and restrict external content/links. | M3 - p.35 Compose/reply | P1 | Simplify recipients, subject, scan preview and Send. Confirm recipient/attachment state. Resolve plain-text versus existing rich-text behaviour before parity sign-off."

The document's words, lines 255 to 266: "M6 - p.38 Attachments compose | P1 | Distinguish remove attachment from delete source document; verify preview and attach state. | M7 - p.39 Print attachments | P1 | Show printable/unsupported types and print capability; confirm selected files. | M8 - p.40 Save draft | P1 | Use descriptive buttons (Save draft, Discard, Continue editing as supported); avoid ambiguous Yes/No. | M9 - p.41 Search mail | P1 | Prioritise approved sender/subject/attachment filters; show result scope, empty and error states."

The document's words, lines 279 to 308: "U1 - p.42 Job list | P1 | Simplify metadata; prominent Print selected. Print all only where policy permits. Expiry wording: 'Unclaimed print jobs expire after three days.' [R9] | U2 - p.43 Preview/options | P0/P1 | Validate legitimate access to print job content and permitted overrides. Preserve original settings; explicit apply-to-all. Hide unsupported finishing. | U3 - p.44 User settings | P0/P1 | Retain pull auto-release preference subject to approved administrative policy; confirm change and clarify impact. | U4 - p.45 Registration required | P1 | Explain registration status and administrator next action. No unapproved device registration from user session. | C1 - p.46 Scan options | P1 | Resolve Basic/Image/Pages grouping; prevent Reset/Done footer overlapping settings. Capability-gate options. | C2 - p.47 Scan preview | P1 | Larger page actions, explicit destination and Upload label. Confirm remove/rescan and protect temporary data. | C3 - p.48 Print preview | P1 | Essential settings first, finishing under advanced; verify paper/tray/colour options against device. | C4 - p.49 Progress/result | P1 | Separate in-progress from final state. Show item outcomes, retry failed items where safe; no Cancel upload on completed transaction. | C5 - p.50 Information | P1 | Separate application version, service connectivity and cloud availability; use measured statuses. | C6 - p.51 App guide | P1 | Short contextual help; avoid untested swipe instructions. Match actual controls."

The document's words, lines 312 to 317: "C8 - p.53 Message dialog | P1 | Contextual recovery actions, severity and support reference; no generic OK-only where recovery exists. | C9 - p.54 PDF password | P0/P1 | Masked entry and confirmation; native keyboard clearance, password lifecycle and no logs/cache; verify encryption feature."

The document's words, lines 343 to 344: "Loading; no jobs/results; cloud or application-service unavailable; internet unavailable; timeout warning; session expired; CA blocked; badge unknown/already registered; printer not ready; scan failure; partial completion; restricted document; licence unavailable; secure sign-out. | Use common templates rather than separate layouts. Each state must declare the actual operation phase, permitted next action, whether data has been committed, and what happens if the user leaves the device. Only advertise approved offline functions."

The document's words, line 417: "OXPd Screen Designs v2.0 (design revision, not platform version; all 52 original IDs); Embedded Design System v1.0; lightweight HTML prototype and device-profile simulator with 1.x constraints."

His answer to question 4 (Colours), the recommendation he accepted: "the feedback's colour set replaces the playbook colours in the v2 designs."

His answer to question 9 (Designs before more panel code), the recommendation he accepted: "library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after."

Depends on: the design system ticket of this feedback (its tokens). Waits on: the product owner's approval of the components and representative mocks (the document's approval point B).

Done when: v2.0 holds all 52 ids, each traced to its v1 id, its source rows and the feedback item it answers; H3 shows no frame; every P1 item is answered or named as open; and the product owner has approved the components and representative mocks.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-04-S]]
Embedded Design System v1.0 and a device-profile HTML prototype (Compact, Standard, Large) under the OXPd 1.x limits
```
```
[[TEXT TK-04-D]]
BLUF: Write the Embedded Design System v1.0 (the feedback's tokens, type scale, touch targets, anatomy and accessibility rules) and a lightweight HTML prototype with a device-profile simulator for the three panel classes, under the provisional 1.x limits (ES5; no SVG, alpha or gradients).

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP2.3, WP3.13. Requirement rows the itemisation names: F94. Feedback items covered (the review's own ids where the document gives none): DS-1, DS-2, DS-3, DS-4, DS-5, DS-6, DS-7, DS-8, DS-9, DS-10, PF-1, RD-2, RD-3.

The document's words, lines 41 to 55: "Primary navy | #0D293C - header | Action blue | #0075AD - primary action | Canvas | #F1F5F9 - background | Selected | #E5F3FA - selection | Surface | #FFFFFF - content | Secondary text | #475569 - metadata | Success | #16734A | Warning / error"

The document's words, line 58: "Use HP Forma DJR Office only if licensed and supported by the target browser; otherwise use a tested resident sans-serif. Prefer optimised opaque PNG assets and solid borders. Avoid SVG, alpha, gradients, unsupported glyphs and decorative effects under the provisional 1.x baseline."

The document's words, lines 63 to 78: "Screen title | 24-28 CSS px | Body / filenames | 16-18 / 17-18 px | Section title | 20-22 px | Metadata | 14-16 px | Primary button | 18-20 px text | Touch target | 44 x 44 px minimum | Primary action | 48-56 px high | File rows / gap | 56-64 px / 8-12 px"

The document's words, lines 80 to 81: "Shared screen anatomy | Header: application, navigation, user and Sign out. Context: breadcrumb, search or selection. Content: bounded, paginated lists or previews. Footer: primary action and cancel/back. Use measured native navigation/keyboard clearances; verify CSS positioning on-device."

The document's words, lines 83 to 85: "Target WCAG 2.2 AA where applicable: 4.5:1 normal text contrast, 3:1 large text and applicable non-text controls; no colour-only status. [R3] | 44 x 44 CSS px is the enhanced WCAG target-size criterion (AAA, with exceptions); AA minimum is 24 x 24 CSS px with exceptions. Adopt the larger baseline for essential actions; measure physical hit areas. [R3] | Use labelled controls, visible selection, meaningful focus order, accessible names, keyboard clearance, and alternatives to swipe, pinch or long-press. Test localisation, timeout warnings and seated use."

The document's words, lines 92 to 100: "Compact (4.3-inch class) | Single column; sequential preview/settings; reduced metadata. Mailflow excluded in v1 at 4.3 inches or smaller. | QR eligibility, viewport, touch targets, native keyboard. | Standard (8-inch class) | 800 x 600 source baseline; list/tile and simple split layouts. | M577 FS 5.10.0.7 capture; actual native bar and usable viewport. | Large (10.1-inch class) | Expanded previews and optional additional columns. | Measure actual resolution and layout; do not upscale blindly."

The document's words, line 417: "OXPd Screen Designs v2.0 (design revision, not platform version; all 52 original IDs); Embedded Design System v1.0; lightweight HTML prototype and device-profile simulator with 1.x constraints."

His answer to question 4 (Colours), the recommendation he accepted: "the feedback's colour set replaces the playbook colours in the v2 designs."

His answer to question 15 (Font), the recommendation he accepted: "the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed."

Depends on: none. Waits on: the product owner's approval of the components (the document's approval point B).

Done when: the design system names each token and size with its feedback item, the prototype renders the three profiles with ES5 and no SVG, alpha or gradient, every text and control pair is checked at 4.5:1 or 3:1 as the feedback asks, and the simulator is labelled a simulator.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-05-S]]
Panel shell v2: tokens, header/context/content/footer frame, 44 px targets, 48 to 56 px primary actions, the type scale and the shared templates
```
```
[[TEXT TK-05-D]]
BLUF: Rebuild the panel module's shell to the approved design system: the four-part anatomy, the tokens, targets of at least 44 x 44 px and primary actions 48 to 56 px high, the type scale, and the modal, list, preview and status templates, with the profile classes.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Today (the panel pages' first slice): the title 22 px, body and buttons 18 px, buttons at least 40 px high, no colour, and no header or footer (src/Datasec.Suite.Panel/PanelAssets.cs lines 30 to 34 and PanelFrame.cs lines 56 to 58 at main ca735b72, by the itemisation's read).

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP2.3, WP3.13. Requirement rows the itemisation names: F94. Feedback items covered (the review's own ids where the document gives none): DS-4, DS-5, DS-6, DS-9, PF-1, PF-10, WP1, RD-6, G9.

The document's words, line 30: "Create reusable components and explicit state variants; submit revised designs and test evidence for review before production changes."

The document's words, lines 63 to 78: "Screen title | 24-28 CSS px | Body / filenames | 16-18 / 17-18 px | Section title | 20-22 px | Metadata | 14-16 px | Primary button | 18-20 px text | Touch target | 44 x 44 px minimum | Primary action | 48-56 px high | File rows / gap | 56-64 px / 8-12 px"

The document's words, lines 80 to 81: "Shared screen anatomy | Header: application, navigation, user and Sign out. Context: breadcrumb, search or selection. Content: bounded, paginated lists or previews. Footer: primary action and cancel/back. Use measured native navigation/keyboard clearances; verify CSS positioning on-device."

The document's words, line 85: "Use labelled controls, visible selection, meaningful focus order, accessible names, keyboard clearance, and alternatives to swipe, pinch or long-press. Test localisation, timeout warnings and seated use."

The document's words, lines 92 to 100: "Compact (4.3-inch class) | Single column; sequential preview/settings; reduced metadata. Mailflow excluded in v1 at 4.3 inches or smaller. | QR eligibility, viewport, touch targets, native keyboard. | Standard (8-inch class) | 800 x 600 source baseline; list/tile and simple split layouts. | M577 FS 5.10.0.7 capture; actual native bar and usable viewport. | Large (10.1-inch class) | Expanded previews and optional additional columns. | Measure actual resolution and layout; do not upscale blindly."

The document's words, line 107: "Treat source-reported 2-3 MB budget, 10 s script cap, ES5 and no SVG/alpha/gradients as conservative provisional limits. Confirm against the partner SDK and physical devices. Use server-rendered HTML, minimal ES5 scripts, bounded DOM, paginated lists and compressed preview images. Avoid SPA frameworks, modern CSS/JS and untested browser APIs. [R1-R2]"

The document's words, lines 405 to 406: "WP1 - Design system / P1 | Create shared tokens, server-rendered shell, controls, modal, list, preview and status templates. Use minimal ES5 and conservative CSS. Test actual 1.x device; label simulator."

The document's words, line 419: "Shared server-rendered templates, small ES5 scripts, bounded lists, compressed PNG previews, capability/policy configuration, test fixtures and changelog. Separate mock APIs from production; no OXPd2 dependency."

His answer to question 9 (Designs before more panel code), the recommendation he accepted: "library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after."

Depends on: the design system ticket, approved by the product owner (approval point B). Waits on: none beyond that approval.

Done when: the shell's tests pin each size and token to the design system, every page renders inside the four-part frame, no target is under 44 x 44 px, and the landed OneDrive pages render in it; no new panel screen starts before the product owner's approval of the v2 components.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-06-S]]
Common state templates (the 14 state variants) and the AI01 to AI09 error mapping
```
```
[[TEXT TK-06-D]]
BLUF: One template for each of the feedback's 14 common states, each declaring the operation phase, the permitted next action, whether data has been committed and what happens if the user leaves the device; and the codes AI01 to AI09 mapped to safe user language with a support reference.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

The current meanings of AI01 to AI09 were asked of the Workpath team in OXPD2-47 (Done).

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP2.3, WP3.3. Requirement rows the itemisation names: F79. Feedback items covered (the review's own ids where the document gives none): ST-1, ST-2, H7, C8, CR-2.

The document's words, lines 135 to 137: "H7 - p.9 AI01-AI09 errors | P1 | Map real error codes to safe user language, contextual retry/alternate sign-in and support reference. QR help must use approved destination; avoid exposure of tokens or account data."

The document's words, lines 312 to 314: "C8 - p.53 Message dialog | P1 | Contextual recovery actions, severity and support reference; no generic OK-only where recovery exists."

The document's words, lines 343 to 344: "Loading; no jobs/results; cloud or application-service unavailable; internet unavailable; timeout warning; session expired; CA blocked; badge unknown/already registered; printer not ready; scan failure; partial completion; restricted document; licence unavailable; secure sign-out. | Use common templates rather than separate layouts. Each state must declare the actual operation phase, permitted next action, whether data has been committed, and what happens if the user leaves the device. Only advertise approved offline functions."

The document's words, lines 357 to 359: "H4, H7 | Enrolment inferred; error wording illustrative | Validate flow with requirement owner; map real AI01-AI09 text."

None of the 15 questions bears on this ticket.

Depends on: the panel shell ticket. Waits on: none.

Done when: each of the 14 states renders from one shared template with the four declarations, each AI code maps to a text and a next action with no token or account data, and tests pin both.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-07-S]]
Sign-in prompt page and hub screens H1, H2, H4, H5 and H6: badge first, eligible methods only, no simulated QR
```
```
[[TEXT TK-07-D]]
BLUF: Build the sign-in hub's panel pages: H1 with the physical and the digital badge first and only the eligible methods shown, H2 confirming the account, H4 first card enrolment, H5 the release prompt and H6 releasing jobs.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP1.4, WP2.3, WP3.3. Requirement rows the itemisation names: F2, F4, F7, F10, F12, F17. Feedback items covered (the review's own ids where the document gives none): H1, H2, H4, H5, H6, SC-H1a, SC-H1b, AU-2.

The document's words, line 104: "Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, lines 117 to 122: "H1 - p.3 Sign-in prompt | P0/P1 | Prioritise physical employee badge and HP Secure Authentication digital badge; retain approved QR/BLE and Microsoft methods. Separate passkey and device code; show only eligible methods. Validate QR scanning and reader status. | H2 - p.4 Confirming account | P1 | Show actual method and confirmed state; use indeterminate progress unless real milestones exist. Provide recoverable failure/timeout behaviour."

The document's words, lines 126 to 134: "H4 - p.6 First card enrolment | P0/P1 | Verify authenticated identity and enrolment authorisation before binding. Cover duplicate badge, rejection, expiry, cancellation and confirmed completion; do not imply mandatory one-time enrolment for every tenant. | H5 - p.7 Release prompt | P0/P1 | Use explicit release/cancel actions; define whether declining continues to apps or signs out. Countdown reflects policy; never release after timeout unless expressly authorised. | H6 - p.8 Releasing jobs | P1 | Distinguish job submitted, released, device-reported completion and failure. Cancel affects only cancellable jobs; define stay-signed-in and timeout behaviour."

The document's words, lines 139 to 141: "H1 hierarchy and security constraints | Top: Sign in to this printer. Two prominent options: tap physical badge; use digital employee badge. Alternate Microsoft sign-in and conditional passkey/device-code options beneath. If QR is enabled, reserve adequate quiet zone and readable size and state which app scans it. Never show a simulated QR or unsupported option in production. | Pull-print identity and cloud app authorisation must remain distinct. A badge mapping may support a policy-authorised release path without granting broad Microsoft 365 access. Step-up must be enforced whenever the selected resource requires it."

His answer to question 5 (Passkey on the sign-in screen), the recommendation he accepted: "stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it."

His answer to question 10 (Release prompt, if the user declines), the recommendation he accepted: "continue to the apps (not sign out), and never release on timeout."

Depends on: the panel shell ticket; the OXPd 1.x sign-in, landed as pull request 90. Waits on: none.

Done when: the five pages render from the shell, H1 shows only the methods the tenant's policy makes eligible and never a simulated QR, H5 never releases on a timeout, H6 tells submitted, released, completed and failed apart, and tests pin each.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-08-S]]
H3 proof on the M577: Microsoft's sign-in as a top-level page (success, cancel, MFA, Conditional Access denial, two users in sequence)
```
```
[[TEXT TK-08-D]]
BLUF: Prove on the M577 that the OXPd 1.x sign-in, which sends the panel browser to Microsoft's page by a top-level redirect (pull request 90), succeeds, cancels, completes MFA and fails safely on a Conditional Access denial, for two users in sequence, with redacted correlation ids recorded.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Today (main b9f496d9, pull request 90): the prompt page answers 302 to Microsoft's sign-in page and no page of the project frames it; whether the panel's browser follows the redirect and draws Microsoft's page there is unmeasured, as the server's README says.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP0.2, WP1.4. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): H3, AU-1, AU-4, SC-H1c, AT-03, PF-11, CI-4, WP2.

The document's words, lines 102 to 104: "P0 - Microsoft authentication flow (H3) | The v1 design proposes interactive Microsoft sign-in inside an iframe (p.5). Microsoft documents that Entra interactive prompts cannot render in an iframe; do not work around frame protections or proxy/collect user credentials. [R4] Evaluate supported top-level authentication with HP, or a customer-tenant-hosted smartphone authentication transaction bound to the specific device session. Use device-code flow only when explicitly permitted by tenant policy. [R5] | Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, line 108: "Test supported TLS, certificate trust, network reachability to customer service, identity endpoints and the authorised HP/Microsoft API paths. No insecure fallback."

The document's words, lines 123 to 125: "H3 - p.5 Microsoft number match | P0 | Replace iframe-dependent interaction with a supported flow. Keep Microsoft-owned UI untouched. Demonstrate success, cancel, MFA and Conditional Access denial."

The document's words, lines 142 to 143: "Required evidence | Record every supported method and policy combination, unknown/disabled badge, replayed or expired QR, wrong tenant/device session, cancellation, inactivity and next-user isolation. Include Entra sign-in evidence and redacted server correlation IDs."

The document's words, lines 407 to 408: "WP2 - Identity / P0 | Implement only approved auth flow and policy gates; prove session binding, cleanup, fallback restrictions and badge enrolment in test tenant."

The document's words, line 421: "Inspect the repository and licensed OXPd 1.x SDK before code changes. Confirm target generation; report conflicting requirements. Do not invent methods, simulate production success, change token boundaries or introduce dependencies/scope without approval. Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout."

The document's words, lines 431 to 432: "AT-03 - Authentication | Supported methods succeed under approved policy; denied/expired/replayed/wrong-device transactions fail safely. No interactive Entra iframe dependency."

His answer to question 1 (Microsoft sign-in frame), the recommendation he accepted: "Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped."

His answer to question 3 (Phone-side sign-in alternative), the recommendation he accepted: "not built; it comes back to you with options only if the full-page test on the M577 fails."

Depends on: the test tenant user of OXPD2-61. Waits on: the M577 and the test tenant.

Done when: each of the five cases is recorded on the M577 with its firmware, the tenant policy, the expected and the actual outcome and a redacted correlation id, and the record says whether the page ran as a full page; a failed full-page test goes back to the product owner with options, never to a frame or a proxy.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-09-S]]
Release artefact: the OXPd 1.x delivery of 20 December carries no OXPd 2 adapter, proved by a build switch and a release check
```
```
[[TEXT TK-09-D]]
BLUF: Make the OXPd 1.x delivery an artefact without Datasec.Suite.Adapters.Oxpd2: a composition switch or a separate publish, a release-check rule that names the adapter, and a test that is red first; OXPd 2 stays on main for the 12 January delivery.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Today, at main b9f496d9 by the records pass's read: the server references the adapter (src/Datasec.Suite.Server/Datasec.Suite.Server.csproj line 4) and maps the /oxpd2/devices routes (src/Datasec.Suite.Server/ServerHost.cs lines 92 and 93), CI publishes that server (.github/workflows/ci.yml lines 49 and 80), and the release guard refuses only HP's OXPd2Lib (build/release_guard.py line 8). The release guard's own release-mode work is OXPD2-24.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP5.1, WP0.3. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): PF-8, RD-7, AT-08.

The document's words, line 106: "Record exact 1.x SDK/API version, firmware, browser, usable viewport, font support, keyboard, lifecycle and device capabilities. Use only documented 1.x interfaces; keep any OXPd2 adapter out of the initial release."

The document's words, line 419: "Shared server-rendered templates, small ES5 scripts, bounded lists, compressed PNG previews, capability/policy configuration, test fixtures and changelog. Separate mock APIs from production; no OXPd2 dependency."

The document's words, lines 441 to 442: "AT-08 - Capabilities | Correct 1.x SDK/browser and device eligibility verified; unsupported features absent or explained. No unapproved OXPd2 dependency."

His answer to question 2 (OXPd 2 in the first release), the recommendation he accepted: "the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery."

Depends on: none. Waits on: none.

Done when: the 1.x publish holds no file of Datasec.Suite.Adapters.Oxpd2 and maps no /oxpd2/ route, the release check refuses a planted adapter file (red first, then green), the OXPd 2 build on main is unchanged, and CI runs the check on every publish.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-10-S]]
OXPd 1.x implementation contract and device compatibility matrix: SDK and API version, firmware, browser, viewport, native bar, keyboard, fonts, lifecycle, capabilities; M577 first
```
```
[[TEXT TK-10-D]]
BLUF: Record, per device (the M577 first, then the eligible 5800, 6800, 8801 and 4301), the exact OXPd 1.x SDK and API version, firmware, browser, usable viewport, native navigation bar and keyboard dimensions, fonts, lifecycle and capabilities; only documented 1.x interfaces are used.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Related: whether anything newer than OXPd 1.9 exists is asked of HP in OXPD2-57; the lab's printer models and firmware are asked in OXPD2-28.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP0.1, WP0.5, WP2.1. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): G8, G10, PF-4, PF-5, PF-6, PF-7, PF-12, OD-1, RD-5, WP0, DS-2.

The document's words, line 29: "Resolve OXPd 1.x SDK version, authentication, native navigation and device capability dependencies first."

The document's words, line 31: "Scope correction: the source cover says OXPd 2, but references OXPd 1.x browser constraints. This revision assumes OXPd 1.x as advised by Datasec; confirm exact SDK versions and deployment architecture before implementation. The 19 conditional items remain open."

The document's words, line 58: "Use HP Forma DJR Office only if licensed and supported by the target browser; otherwise use a tested resident sans-serif. Prefer optimised opaque PNG assets and solid borders. Avoid SVG, alpha, gradients, unsupported glyphs and decorative effects under the provisional 1.x baseline."

The document's words, line 97: "M577 FS 5.10.0.7 capture; actual native bar and usable viewport."

The document's words, line 100: "Measure actual resolution and layout; do not upscale blindly."

The document's words, line 106: "Record exact 1.x SDK/API version, firmware, browser, usable viewport, font support, keyboard, lifecycle and device capabilities. Use only documented 1.x interfaces; keep any OXPd2 adapter out of the initial release."

The document's words, line 109: "Candidate devices: M577 first, then eligible 5800, 6800, 8801, 4301 and installed-base models. Verify OXPd 1.x support and firmware individually; no support is presumed."

The document's words, lines 394 to 395: "Additional open platform decisions | Record native navigation and keyboard dimensions; exact OXPd 1.x SDK version, device support and resource budgets; supported authentication and UP preview/override paths; font and asset licences. Resolve the source cover/runtime discrepancy."

The document's words, lines 403 to 404: "WP0 - Discovery / P0 | Inventory mocks, STYLE.md and licensed 1.x SDK. Confirm exact SDK, firmware and browser; close authentication, native navigation and UP dependencies. Record decisions."

The document's words, line 418: "Screen requirements matrix with source IDs, priority, SDK/API dependency, permission, capability gate, acceptance test and disposition. Device compatibility matrix and UAT/security validation guide."

None of the 15 questions bears on this ticket.

Depends on: none. Waits on: the devices; HP for the SDK version.

Done when: the matrix holds a row per device with each field measured on the device or marked unmeasured with its reason, and the SDK version the build targets is recorded with its source.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-11-S]]
Next-user isolation and cache suite: Home/Back, exit, timeout, browser restart, sign-out, interrupted network; no-store on every panel page; temporary previews cleared
```
```
[[TEXT TK-11-D]]
BLUF: Prove that no user content, account detail, search history, thumbnail or cached access reaches the next user across native Home/Back, exit, timeout, browser restart, sign-out and an interrupted network, that every panel answer is no-store, and that temporary previews are cleared on completion, expiry or cancellation.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP6.1, WP1.4. Requirement rows the itemisation names: F32. Feedback items covered (the review's own ids where the document gives none): SEC-01, SEC-05, AT-04, C2.

The document's words, lines 294 to 296: "C2 - p.47 Scan preview | P1 | Larger page actions, explicit destination and Upload label. Confirm remove/rescan and protect temporary data."

The document's words, lines 325 to 326: "SEC-01 - Session | No user content, account details, search history, thumbnails or cached access visible to the next user. Test native Home/Back, exit, timeout, browser restart and sign-out."

The document's words, lines 333 to 334: "SEC-05 - Preview | Prevent persistent sensitive browser caching; clear temporary previews and files on completion, expiry or cancellation, according to approved retention policy."

The document's words, lines 433 to 434: "AT-04 - Session | Next-user isolation verified across sign-out, native Home/Back, timeout, interrupted network and browser restart."

None of the 15 questions bears on this ticket.

Depends on: the host's panel routes. Waits on: the device.

Done when: host tests pin no-store and the clean-up on every panel route, and the device run records each of the six paths with the next user seeing nothing of the last.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-12-S]]
Ambiguous-result reconciliation for print, upload, send and enrolment: no duplicate job, and a SharePoint partial success keeps the object id
```
```
[[TEXT TK-12-D]]
BLUF: Before any retry of a print, upload, send or enrolment whose result is unknown, reconcile it (idempotent or correlated operations where supported); a SharePoint upload whose metadata update fails keeps the authorised object id and offers safe recovery without a second document.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP1.7, WP3.4, WP3.6. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): SEC-06, SC-M4, SC-S1, O12, C4, AT-05, AT-06, AT-07.

The document's words, lines 184 to 186: "O12 - p.21 Scan to folder | P1 | Show full destination, filename, scan settings and preview. Confirm upload outcome; protect against duplicate retry."

The document's words, lines 230 to 231: "SharePoint capture workflow | Choose destination -> scan and preview -> complete required metadata -> upload and verify. A file upload followed by a failed metadata update is a partial failure; retain the authorised object identifier and offer safe recovery without silently creating another document."

The document's words, line 271: "Enforce recipient and send restrictions through the authorised Microsoft service and applicable customer policy. Validate how sensitivity labels, DLP and attachment limits are actually enforced; do not claim the panel can independently enforce all Purview policies. Sanitise mail HTML server-side and restrict navigation, scripts and unnecessary remote content. Verify that a send retry cannot inadvertently transmit a second message."

The document's words, lines 300 to 302: "C4 - p.49 Progress/result | P1 | Separate in-progress from final state. Show item outcomes, retry failed items where safe; no Cancel upload on completed transaction."

The document's words, lines 335 to 336: "SEC-06 - Operations | Use idempotent/correlated operations where supported. Reconcile ambiguous results before retrying print, upload, send or enrolment; do not create duplicate jobs."

The document's words, lines 435 to 440: "AT-05 - Print | Correct job ownership, selection, release state, cancellation and supported overrides; no duplicate jobs following ambiguous failure. | AT-06 - Scan | Correct target and metadata, preview, file conflict, upload and partial success; safe retry without unauthorised duplicate. | AT-07 - Mail | Recipient/attachment verification; supported reply/draft/send workflow; sanitised HTML and safe recovery after uncertain send outcome."

None of the 15 questions bears on this ticket.

Depends on: none. Waits on: none.

Done when: tests against fakes show one job, one file and one message after each ambiguous failure and retry, and the partial-success path keeps the object id.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-14-S]]
Authorisation and policy evidence: Conditional Access claims challenges, step-up per resource, single-use device-bound QR, badge policy revalidated
```
```
[[TEXT TK-14-D]]
BLUF: Show that the sign-in honours Conditional Access claims challenges and step-up for each resource, that a QR transaction is short-lived, single-use and bound to its device session (replay and a mismatched tenant or device refused), and that badge enrolment and policy are revalidated, never inferred from badge possession or a compliant phone.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP1.4, WP1.5, WP3.1. Requirement rows the itemisation names: F17. Feedback items covered (the review's own ids where the document gives none): AU-4, SC-H1b, SEC-02, SEC-03, SEC-08.

The document's words, line 104: "Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, line 141: "Pull-print identity and cloud app authorisation must remain distinct. A badge mapping may support a policy-authorised release path without granting broad Microsoft 365 access. Step-up must be enforced whenever the selected resource requires it."

The document's words, lines 327 to 330: "SEC-02 - Identity | Enforce device/session-bound, short-lived and single-use QR transactions; reject replay and mismatched tenant/device. Revalidate badge enrolment and policy. | SEC-03 - Authorisation | Enforce least-privilege resource permissions server-side; distinguish identity from authorisation. Never bypass Conditional Access or claim device compliance without evidence."

The document's words, lines 339 to 340: "SEC-08 - Policy | Test applicable cloud protection, resource permissions, release controls and administrator restrictions. Do not infer enforcement from a hidden button."

None of the 15 questions bears on this ticket.

Depends on: the OXPd 1.x sign-in, landed as pull request 90. Waits on: the test tenant.

Done when: tests against fakes and a run in the test tenant show each refusal and each challenge handled, with the evidence recorded per case.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-15-S]]
OneDrive panel v2: list by default, tiles with full names, drawer, Select mode, item actions, create folder and search states
```
```
[[TEXT TK-15-D]]
BLUF: Restyle and extend the landed OneDrive pages to Screen Designs v2.0: a list by default with larger rows and visible Print and Select, optional tiles with access to full names, a drawer that tells Exit, app navigation and Sign out apart, a visible Select mode, separated item actions, inline create-folder errors, and loading, empty and failed search states; Recent and Shared with me stay out without approval.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP3.10, WP2.3. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): O1, O2, O3, O4, O5, O6, O7, O8, O9, SC-O, WP3.

The document's words, lines 151 to 177: "O1 - p.10 List view | P1 | Default to list. Larger filenames, row hit targets and visible Print/Select controls; label scan destination 'Scan to this folder'. | O2 - p.11 Tile view | P1 | Keep optional tile view; constrain thumbnails and provide readable/truncated names with access to full names. | O3 - p.12 Navigation drawer | P1 | Clear distinction between Exit, app navigation and Sign out; close drawer without activating underlying controls. | O4 - p.13 Multi-select | P1 | Visible Select mode as an alternative to long-press. Count selection; separate print from destructive actions. | O5 - p.14 Item actions | P1 | Separate rename, details and delete; fix clipped controls in modal. Preserve extension rules and confirm destructive operations. | O6 - p.15 Create folder | P1 | Inline duplicate/invalid-name errors; preserve input and verify native keyboard clearance. Server must enforce conflicts. | O7 - p.16 Search | P1 | Enlarge recent-search targets; add loading/empty/failed states and result location. No cross-user history. | O8 - p.17 Shared library sites | P1 | Show recent authorised sites without blocking on full enumeration, if supported. Indicate paging/loading accurately. | O9 - p.18 Libraries | P1 | Handle long names and paging; do not imply an exhaustive library list if API returns only first page."

The document's words, line 188: "Scope control: v1 explicitly excludes Recent and Shared with me as navigation destinations. Do not add these without product approval. Do not enable delete/edit beyond approved permissions; propose administrator control as a separately approved policy enhancement."

The document's words, lines 409 to 410: "WP3 - Core workflows / P1 | Implement bounded file lists, compressed previews, shared job states and verified OXPd 1.x adapters. Preserve approved functionality and evidence each screen ID."

His answer to question 9 (Designs before more panel code), the recommendation he accepted: "library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after."

His answer to question 14 (Administrator controls over delete/edit and administrator-published destinations), the recommendation he accepted: "not in the first release; the user's own Microsoft permissions decide."

Depends on: the panel shell ticket and Screen Designs v2.0. Waits on: the product owner's approval of the v2 components.

Done when: each of O1 to O9 renders as the approved v2 design, tests pin each state, and no destination or permission beyond v1's approved scope appears.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-16-S]]
SharePoint and Teams panel pages with the capture workflow: destination, scan and preview, required metadata, upload and verify
```
```
[[TEXT TK-16-D]]
BLUF: Build the SharePoint and Teams pages (S1 to S6, T1 to T3, T5) reusing the OneDrive browser and scan components, with the capture workflow and real library schemas.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP3.4, WP3.5. Requirement rows the itemisation names: F97. Feedback items covered (the review's own ids where the document gives none): S1, S2, S3, S4, S5, S6, T1, T2, T3, T5, SC-S1, SC-S2, SC-S3, O10, O11, CR-3, CR-4.

The document's words, lines 178 to 183: "O10 - p.19 Library columns | P1 | Default to essential metadata; use actual field definitions. Synthetic status/amount/due values are examples only. | O11 - p.20 Edit columns | P1 | Validate types, required fields, write permission and error recovery. Test keyboard and compact profile exclusions."

The document's words, lines 196 to 222: "S1 - p.22 Sites | P1 | Show authorised sites; prioritise existing recent items. Administrator-published destinations require separate approval. | S2 - p.23 Site search | P1 | Explicit site search scope; empty state and safe retry, no cross-user recent terms. | S3 - p.24 Libraries | P1 | Validate inferred layout against source behaviour. Handle long names and supported pagination. | S4 - p.25 Library columns | P1 | Use actual library schemas, not synthetic pill semantics; limit default columns by profile. | S5 - p.26 Column chooser | P1 | Advanced sort/group/column settings; maintain readable results and permitted preferences. | S6 - p.27 Scan with fields | P1 | Guide destination, scan/preview, required metadata and upload. Validate actual required field types and partial success. | T1 - p.28 My teams | P1 | Validate inferred team list; favour names and permitted access rather than unneeded counts. | T2 - p.29 Channels | P1 | Validate inferred selection path and supported channel types; show correct destination and permission. | T3 - p.30 Channel files | P1 | Reuse file browser; enforce channel/drive permissions and capability-aware actions."

The document's words, lines 226 to 228: "T5 - p.32 Scan to channel | P1 | Display actual channel file destination; distinguish upload from any supported notification outcome."

The document's words, lines 230 to 232: "SharePoint capture workflow | Choose destination -> scan and preview -> complete required metadata -> upload and verify. A file upload followed by a failed metadata update is a partial failure; retain the authorised object identifier and offer safe recovery without silently creating another document. | Revalidate access to any pinned or recently used destination at execution time. Preserve the source restriction that metadata is not captured on the OneDrive shared-library scan route unless separately approved."

The document's words, lines 360 to 365: "O10, S4 | Synthetic metadata columns | Validate real schema, selection and colour semantics. | S3, T1, T2 | No source screenshots | Confirm layout and navigation against approved requirements/API."

His answer to question 6 (Teams quick access), the recommendation he accepted: "not in the first release; moved to the optional backlog."

His answer to question 14 (Administrator controls over delete/edit and administrator-published destinations), the recommendation he accepted: "not in the first release; the user's own Microsoft permissions decide."

Depends on: the panel shell ticket; the reconciliation ticket (partial success). Waits on: none.

Done when: each page renders from the shell, the capture workflow keeps the object id on a failed metadata update, access to a pinned or recent destination is checked again at run time, and tests pin each step.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-17-S]]
Mailflow panel pages and the server-side mail HTML sanitiser: list first, reading view, compose, attachments, print attachments, draft buttons, search
```
```
[[TEXT TK-17-D]]
BLUF: Build the Mailflow pages list-first with a reading view, compose and reply, attachments, print attachments, descriptive draft buttons and search, with the message HTML sanitised on the server.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP3.6. Requirement rows the itemisation names: F35, F86, F88. Feedback items covered (the review's own ids where the document gives none): M1, M2, M3, M6, M7, M8, M9, SC-M1, SC-M2, SC-M3, AT-07, CR-6.

The document's words, lines 240 to 248: "M1 - p.33 Inbox | P1 | Replace three-pane default with list-first layout; open a dedicated reading view. Keep approved folder/filter/search functions. | M2 - p.34 Read mail | P1 | Prioritise attachments and Attach scans and reply; sanitise message HTML and restrict external content/links. | M3 - p.35 Compose/reply | P1 | Simplify recipients, subject, scan preview and Send. Confirm recipient/attachment state. Resolve plain-text versus existing rich-text behaviour before parity sign-off."

The document's words, lines 255 to 266: "M6 - p.38 Attachments compose | P1 | Distinguish remove attachment from delete source document; verify preview and attach state. | M7 - p.39 Print attachments | P1 | Show printable/unsupported types and print capability; confirm selected files. | M8 - p.40 Save draft | P1 | Use descriptive buttons (Save draft, Discard, Continue editing as supported); avoid ambiguous Yes/No. | M9 - p.41 Search mail | P1 | Prioritise approved sender/subject/attachment filters; show result scope, empty and error states."

The document's words, line 269: "The primary operations are scan and send, scan and reply, and print attachments. A Scan to Myself / Scan to Me tile is an optional enhancement; it must not be added to parity scope without approval."

The document's words, line 271: "Enforce recipient and send restrictions through the authorised Microsoft service and applicable customer policy. Validate how sensitivity labels, DLP and attachment limits are actually enforced; do not claim the panel can independently enforce all Purview policies. Sanitise mail HTML server-side and restrict navigation, scripts and unnecessary remote content. Verify that a send retry cannot inadvertently transmit a second message."

The document's words, lines 369 to 371: "M3 | Plain text instead of rich text | Resolve functional parity or approve explicit deviation."

The document's words, lines 439 to 440: "AT-07 - Mail | Recipient/attachment verification; supported reply/draft/send workflow; sanitised HTML and safe recovery after uncertain send outcome."

His answer to question 7 (Mailflow quick messages), the recommendation he accepted: "not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later."

His answer to question 11 (Mail body: plain or rich text), the recommendation he accepted: "plain text, recorded as a deviation until the Workpath team says what the shipped app sends."

His answer to question 12 (Scan to Me tile), the recommendation he accepted: "not in the first release."

Depends on: the panel shell ticket. Waits on: none.

Done when: the pages render from the shell, the sanitiser's tests refuse scripts, remote content and navigation, a send retry cannot send a second message, and the plain-text body is in the deviation register.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-18-S]]
Universal Print and common pages: job list, preview and options, settings, registration required, scan options, scan and print preview, progress, information, guide, PDF password
```
```
[[TEXT TK-18-D]]
BLUF: Build U1 to U4 and the common pages C1 to C6 and C9 from the shell, with the expiry wording checked against the actual queue path, overrides and finishing only where the device reports them, and no preview, job change or override assumed from the mocks.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP4.2, WP4.3, WP3.11. Requirement rows the itemisation names: F17, F32, F76, F94. Feedback items covered (the review's own ids where the document gives none): U1, U2, U3, U4, C1, C2, C3, C4, C5, C6, C9, SC-U, CR-8, CR-9, CR-11, CR-13.

The document's words, lines 279 to 308: "U1 - p.42 Job list | P1 | Simplify metadata; prominent Print selected. Print all only where policy permits. Expiry wording: 'Unclaimed print jobs expire after three days.' [R9] | U2 - p.43 Preview/options | P0/P1 | Validate legitimate access to print job content and permitted overrides. Preserve original settings; explicit apply-to-all. Hide unsupported finishing. | U3 - p.44 User settings | P0/P1 | Retain pull auto-release preference subject to approved administrative policy; confirm change and clarify impact. | U4 - p.45 Registration required | P1 | Explain registration status and administrator next action. No unapproved device registration from user session. | C1 - p.46 Scan options | P1 | Resolve Basic/Image/Pages grouping; prevent Reset/Done footer overlapping settings. Capability-gate options. | C2 - p.47 Scan preview | P1 | Larger page actions, explicit destination and Upload label. Confirm remove/rescan and protect temporary data. | C3 - p.48 Print preview | P1 | Essential settings first, finishing under advanced; verify paper/tray/colour options against device. | C4 - p.49 Progress/result | P1 | Separate in-progress from final state. Show item outcomes, retry failed items where safe; no Cancel upload on completed transaction. | C5 - p.50 Information | P1 | Separate application version, service connectivity and cloud availability; use measured statuses. | C6 - p.51 App guide | P1 | Short contextual help; avoid untested swipe instructions. Match actual controls."

The document's words, lines 315 to 317: "C9 - p.54 PDF password | P0/P1 | Masked entry and confirmation; native keyboard clearance, password lifecycle and no logs/cache; verify encryption feature."

The document's words, line 319: "Universal Print Anywhere badge release is documented by Microsoft [R8]; OEM/partner integrations have specific API and capability requirements [R10]. Do not assume preview, job mutations or override support from the mockups alone."

The document's words, lines 375 to 380: "U1 | Three-day expiry uncertain | Public Microsoft documentation supports expiry of unclaimed jobs; verify actual queue path and revise copy. [R9] | C1 | Proposed option groups | Approve mapping and test capability-based settings."

The document's words, lines 384 to 386: "C6 | Swipe guidance changed | Confirm actual gesture support; labelled alternative remains."

The document's words, lines 390 to 392: "C9 | Native keyboard unmeasured | Measure and test password/confirm field visibility."

None of the 15 questions bears on this ticket.

Depends on: the panel shell ticket. Waits on: the HP and Microsoft facts ticket of this feedback (preview and override paths).

Done when: each page renders from the shell, each option is gated on the device's reported capability, the PDF password is masked and never logged or cached, and tests pin each.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-19-S]]
Accessibility, layout and performance validation on the device: WCAG 2.2 AA contrast, targets and focus, the 200 ms and 2 s targets with percentiles, DOM and memory budgets
```
```
[[TEXT TK-19-D]]
BLUF: Validate on each approved viewport: no clipped or overlapping control, contrast and target sizes as the feedback sets them, labels, focus order and no gesture-only action, touch feedback within 200 ms and first list results within 2 s reported as percentiles with the network conditions, and repeated sessions within the 1.x DOM, memory, image and script budgets.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP6.1, WP6.3. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): DS-7, DS-8, DS-10, PF-3, AT-01, AT-02, AT-09, AT-10, CI-4, WP4.

The document's words, lines 83 to 85: "Target WCAG 2.2 AA where applicable: 4.5:1 normal text contrast, 3:1 large text and applicable non-text controls; no colour-only status. [R3] | 44 x 44 CSS px is the enhanced WCAG target-size criterion (AAA, with exceptions); AA minimum is 24 x 24 CSS px with exceptions. Adopt the larger baseline for essential actions; measure physical hit areas. [R3] | Use labelled controls, visible selection, meaningful focus order, accessible names, keyboard clearance, and alternatives to swipe, pinch or long-press. Test localisation, timeout warnings and seated use."

The document's words, line 94: "QR eligibility, viewport, touch targets, native keyboard."

The document's words, lines 411 to 412: "WP4 - Validation / P0-P1 | Run device regression, accessibility, security, policy, failure recovery and performance tests. Produce screenshots, test logs and traceability matrix."

The document's words, line 421: "Inspect the repository and licensed OXPd 1.x SDK before code changes. Confirm target generation; report conflicting requirements. Do not invent methods, simulate production success, change token boundaries or introduce dependencies/scope without approval. Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout."

The document's words, lines 427 to 430: "AT-01 - Layout | No clipped or overlapping controls, horizontal overflow, inaccessible native keyboard actions or obscured footer at each approved viewport. Capture actual-device screenshots. | AT-02 - Touch | Essential target areas meet approved dimensions; no gesture-only essential actions. Verify contrast, focus, labels and supported localisations."

The document's words, lines 443 to 446: "AT-09 - Performance | Proposed targets: visible local touch feedback within 200 ms; first list results within 2 s under agreed conditions. Measure and report actual percentiles and network conditions. | AT-10 - Stability | Repeated sessions and long lists stay within verified 1.x DOM, memory, image and script budgets. No leaks, stale state or duplicate operations."

The document's words, line 452: "The 200 ms and 2 s objectives are proposed engineering targets, not HP performance guarantees. Test against an agreed baseline dataset and network profile."

None of the 15 questions bears on this ticket.

Depends on: the panel shell ticket. Waits on: the devices.

Done when: device screenshots and logs exist per viewport and per test, percentiles are reported with the dataset and the network profile, and each failure is a ticket.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-20-S]]
Traceability and approval points: requirement rows to tests, decision records in the feedback's form, approval points A to D, an evidence record per test, the P0 exception rule
```
```
[[TEXT TK-20-D]]
BLUF: Trace every P1 requirement to a test, keep each open decision as a record in the feedback's form (decision id, screen id, source requirement, proposed resolution, owner, SDK or API evidence, test results, approval date and status), write the document's four approval points A to D, record the evidence of every test, and write the rule that a P0 is closed or formally excepted before its workflow is released.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP6.7. Requirement rows the itemisation names: none named. Feedback items covered (the review's own ids where the document gives none): G4, G6, OD-2, OD-3, GT-1, GT-2, AT-11, CI-1, CI-3.

The document's words, lines 20 to 21: "P0 - Blocker | Resolve or document an approved technical exception before the affected workflow is implemented or released."

The document's words, lines 24 to 25: "P2 - Enhancement | Separate product-owner decision and backlog item; do not expand functional parity silently."

The document's words, lines 396 to 397: "Decision record format | For each open item: decision ID, screen ID, source requirement, proposed resolution, owner, SDK/API evidence, test results, approval date and status. Pending decisions remain visible in the requirements matrix. No invented API endpoints or capabilities."

The document's words, line 421: "Inspect the repository and licensed OXPd 1.x SDK before code changes. Confirm target generation; report conflicting requirements. Do not invent methods, simulate production success, change token boundaries or introduce dependencies/scope without approval. Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout."

The document's words, lines 447 to 448: "AT-11 - Evidence | All P0 closed or formally excepted; P1 requirements trace to tests; P2 scope separately approved. No unresolved security-critical findings."

The document's words, line 451: "Gate A - SDK and identity proof. Gate B - component and representative mock approval. Gate C - functional parity and device/security UAT. Gate D - release readiness and approved exceptions. Record actual hardware, firmware, tenant policy, expected/actual outcome, evidence reference and reviewer for every test."

None of the 15 questions bears on this ticket.

Depends on: the records ticket and the design docs ticket of this feedback. Waits on: none.

Done when: the matrix links each P1 item to a test, each decision record exists, and the four approval points are written into 03 with what each needs.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-21-S]]
Optional backlog (P2), no build without the product owner's approval: Teams quick access, quick messages, admin status, Scan to Me, Nexus AI telemetry, passkey badge and the other optional items
```
```
[[TEXT TK-21-D]]
BLUF: One ticket, one line per item, each with no build without approval: Teams quick access (T4), Mailflow quick messages and their editor (M4, M5), the administrator status screen (C7), Scan to Me, Nexus AI telemetry, the passkey badge, the Smart Document Exchange launcher, Quick Workflows, the guest portal, administrator control over delete and edit, and administrator-published destinations.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

Related questions to the Workpath team: OXPD2-41 (Done) and OXPD2-42 on quick messages; OXPD2-31 on the Passkey button.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): none (optional backlog). Requirement rows the itemisation names: F43, F82, F87. Feedback items covered (the review's own ids where the document gives none): T4, M4, M5, C7, CR-5, CR-7, CR-12, SC-M1, NX-1, WP5, CR-1, AU-3.

The document's words, line 104: "Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, lines 223 to 225: "T4 - p.31 Quick access | P2 | Conditional in v1; obtain product-owner ruling before build. Consider reuse across apps as a separately approved enhancement."

The document's words, lines 249 to 254: "M4 - p.36 Quick messages | P2 | Obtain product ruling; if approved, reduce typing with reusable approved messages. | M5 - p.37 Quick message editor | P2 | Conditional; decide whether editing belongs on device or in a tenant portal. Do not remove a required function without approval."

The document's words, line 269: "The primary operations are scan and send, scan and reply, and print attachments. A Scan to Myself / Scan to Me tile is an optional enhancement; it must not be added to parity scope without approval."

The document's words, lines 309 to 311: "C7 - p.52 Admin status | P2 | Conditional pending D19/OQ-6 ruling; if approved show read-only policy version and last sync without exposing secrets."

The document's words, lines 345 to 346: "Nexus AI (P2) | Optional tenant-local telemetry: authentication method/outcome/duration, application launch, workflow latency, print and scan lifecycle, failure/retry and connectivity. Define minimal event schema, access control, retention and redaction. No customer content or credentials; separately approve Sentinel/Log Analytics integrations."

The document's words, lines 354 to 356: "H1, H3 | Passkey/code inference; frame unmeasured | Separate methods; approve supported authentication flow (P0)."

The document's words, lines 366 to 368: "T4 | Teams quick access conditional | Product decision before implementation."

The document's words, lines 372 to 374: "M4, M5 | Quick messages conditional | Resolve F87/C-82 W32 and ownership of editor."

The document's words, lines 387 to 389: "C7 | D19 / OQ-6 not ruled | Obtain product decision; no speculative admin access."

The document's words, lines 413 to 414: "WP5 - Optional roadmap / P2 | Separate backlog for Smart Document Exchange launcher, Quick Workflows, passkey badge, Scan to Me, guest portal and Nexus AI. No implementation without product approval."

His answer to question 5 (Passkey on the sign-in screen), the recommendation he accepted: "stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it."

His answer to question 6 (Teams quick access), the recommendation he accepted: "not in the first release; moved to the optional backlog."

His answer to question 7 (Mailflow quick messages), the recommendation he accepted: "not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later."

His answer to question 8 (Administrator status screen), the recommendation he accepted: "not built until you rule on the server-console design choice; read-only if approved."

His answer to question 12 (Scan to Me tile), the recommendation he accepted: "not in the first release."

His answer to question 13 (Nexus AI telemetry), the recommendation he accepted: "not in the first release; reporting stays Log Analytics only, as your w15 answer said."

His answer to question 14 (Administrator controls over delete/edit and administrator-published destinations), the recommendation he accepted: "not in the first release; the user's own Microsoft permissions decide."

Depends on: the records ticket of this feedback. Waits on: the product owner, for any item to move out of this ticket.

Done when: each item stays listed with its answer; an item leaves this ticket only by the product owner's approval, as a ticket of its own.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT TK-22-S]]
HP and Microsoft facts to confirm: font licence and device fonts, the 1.x budgets, WebAuthn on the panel, Universal Print preview and overrides, the three-day expiry path, gesture support
```
```
[[TEXT TK-22-D]]
BLUF: Collect the facts the feedback names as unconfirmed: the HP Forma DJR Office licence and the panel's resident fonts, the 1.x budgets (2 to 3 MB, 10 s scripts, ES5), whether the panel browser supports WebAuthn, the Universal Print preview, job change and override paths for an OEM integration, the queue path of the three-day expiry, and gesture support. Questions for HP are drafted for the product owner, who alone sends to HP.

Why: the product owner's OXPd 1.x Development Feedback v1.1 (revision 1.1 of 27 November 2026), which he sent on the board on 2026-11-30 at 07:32, asks for this; on 2026-11-30 at 08:35 he accepted all 15 recommendations of its review (option a). Recorded in the project's clarifications, C-<<C-1>> (the document) and C-<<C-2>> (his answers). Quotes below are the document's own text: cells of one table row are joined by ' | ', and its non-ASCII signs are written in ASCII (x for the multiplication sign, - for a dash and for the middle dot, -> for the arrow, single quotes for its inner double quotes); nothing else is changed.

The HP asks already drafted are with the product owner in OXPD2-57.

Plan rows (the records pass's reading of 03_plan-of-attack-and-build.md): WP0.5. Requirement rows the itemisation names: F94. Feedback items covered (the review's own ids where the document gives none): DS-2, PF-9, AU-3, SC-U, CR-8, CR-11, OD-1.

The document's words, line 58: "Use HP Forma DJR Office only if licensed and supported by the target browser; otherwise use a tested resident sans-serif. Prefer optimised opaque PNG assets and solid borders. Avoid SVG, alpha, gradients, unsupported glyphs and decorative effects under the provisional 1.x baseline."

The document's words, line 104: "Separate passkey from device-code sign-in. Cross-device FIDO2 depends on supported client/browser combinations, Bluetooth and connectivity; the printer browser must not be assumed to support WebAuthn. [R6-R7] A phone-side passkey transaction is a proposed architecture, not a validated implementation. Verify Entra token audience, delegated scopes, Conditional Access claims challenges and session binding; never treat badge possession or a compliant phone as automatic satisfaction of printer/resource policy."

The document's words, line 107: "Treat source-reported 2-3 MB budget, 10 s script cap, ES5 and no SVG/alpha/gradients as conservative provisional limits. Confirm against the partner SDK and physical devices. Use server-rendered HTML, minimal ES5 scripts, bounded DOM, paginated lists and compressed preview images. Avoid SPA frameworks, modern CSS/JS and untested browser APIs. [R1-R2]"

The document's words, line 319: "Universal Print Anywhere badge release is documented by Microsoft [R8]; OEM/partner integrations have specific API and capability requirements [R10]. Do not assume preview, job mutations or override support from the mockups alone."

The document's words, lines 375 to 377: "U1 | Three-day expiry uncertain | Public Microsoft documentation supports expiry of unclaimed jobs; verify actual queue path and revise copy. [R9]"

The document's words, lines 384 to 386: "C6 | Swipe guidance changed | Confirm actual gesture support; labelled alternative remains."

The document's words, lines 394 to 395: "Additional open platform decisions | Record native navigation and keyboard dimensions; exact OXPd 1.x SDK version, device support and resource budgets; supported authentication and UP preview/override paths; font and asset licences. Resolve the source cover/runtime discrepancy."

His answer to question 15 (Font), the recommendation he accepted: "the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed."

Depends on: none. Waits on: HP and the product owner, for the HP questions.

Done when: each fact is answered with its source (a public document, an HP answer or a device measurement) or listed as an open question in the project's HP questions draft for the product owner.

No agent sends anything to HP or to any person under this ticket.
```
```
[[TEXT J-15]]
Records pass of <<WRITE-DATE>>, evidence for this ticket (added here rather than as a second ticket of the same subject): the product owner's OXPd 1.x Development Feedback v1.1, which he sent on the board on 2026-11-30 at 07:32, asks at its item SEC-07: "SEC-07 - Logs | Use safe support IDs and redacted diagnostics. Never log tokens, passwords, document contents; exclude names/recipients by default."

Two points beyond this ticket's deny-list follow from it: safe support ids in what the logs show, and names and recipients excluded from the logs by default, proved by a planted-marker scan. Whether the landed logging library already excludes them is not measured by this pass. Requirement rows the itemisation names for it: none.

On 2026-11-30 at 08:35 he accepted all 15 recommendations of the document's review (option a); none of the 15 questions bears on this point. Recorded in the project's clarifications, C-<<C-1>> and C-<<C-2>>; the tickets filed from the same document are <<KEYS>>. This note moves nothing and the ticket stays open.
```
```
[[TEXT J-1]]
Records pass of <<WRITE-DATE>>: the product owner answered the 15 questions of the review of his OXPd 1.x Development Feedback v1.1 (sent on the board on 2026-11-30 at 07:32) on 2026-11-30 at 08:35, on the live board: option a, accept all 15 recommendations. Each answer, as the one-page summary he read gives it:

Question 1 (Microsoft sign-in frame): "Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped."

Question 2 (OXPd 2 in the first release): "the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery."

Question 3 (Phone-side sign-in alternative): "not built; it comes back to you with options only if the full-page test on the M577 fails."

Question 4 (Colours): "the feedback's colour set replaces the playbook colours in the v2 designs."

Question 5 (Passkey on the sign-in screen): "stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it."

Question 6 (Teams quick access): "not in the first release; moved to the optional backlog."

Question 7 (Mailflow quick messages): "not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later."

Question 8 (Administrator status screen): "not built until you rule on the server-console design choice; read-only if approved."

Question 9 (Designs before more panel code): "library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after."

Question 10 (Release prompt, if the user declines): "continue to the apps (not sign out), and never release on timeout."

Question 11 (Mail body: plain or rich text): "plain text, recorded as a deviation until the Workpath team says what the shipped app sends."

Question 12 (Scan to Me tile): "not in the first release."

Question 13 (Nexus AI telemetry): "not in the first release; reporting stays Log Analytics only, as your w15 answer said."

Question 14 (Administrator controls over delete/edit and administrator-published destinations): "not in the first release; the user's own Microsoft permissions decide."

Question 15 (Font): "the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed."

Filed from the same document: <<KEYS>> (<<NKEYS>> tickets), and one point added as evidence to OXPD2-15 rather than filed twice. The facts to confirm with HP are the ticket <<KEY-TK22>>; no question is sent to HP by an agent. Recorded in the project's clarifications, C-<<C-1>> and C-<<C-2>>. This note moves nothing and the ticket stays open.
```

## PART 4: THE HISTORY ENTRY (`5_Project_History/history.md`, ONE entry inserted after line 2, HOLD R and HOLD R2, the LAST write of Step 4)
The entry is these texts, one per line, joined by line feeds, in this order: H-HEAD, H-LAND, H-REC, H-JIRA, H-NOTDONE, H-FULL; then one empty line (7 lines added). Line 3 before the write must be R357's heading (P-5), which moves to line 10. **How your entry is told from any other:** its heading ends `(records seat)` and holds `the landing of pull request 90`; its last line names `2026-11-30_B2302_R358_STATUS.md`. `scan_record` 0 problems and 0 bytes above 126 on every added line.
```
[[TEXT H-HEAD]]
## <<WRITE-DATE>> <<HHMM>> AEDT: the product owner's OXPd 1.x feedback v1.1 of 2026-11-30 07:32 and his answer to its 15 questions at 08:35, C-<<C-1>> and C-<<C-2>>, filed as <<NKEYS>> Jira tickets with evidence on OXPD2-15 and a note on OXPD2-1; the landing of pull request 90 (the OXPd 1.x sign-in and the test bounds), C-<<C-3>>; owed item <<L-198>> ticked, evidence under owed item <<L-196>>, new owed items <<N1>> to <<N3>> (records seat)
```
```
[[TEXT H-LAND]]
- Landing, by GitHub's own record read by this pass: pull request 90 merged on 2026-11-30 at 08:14 AEDT as b9f496d9 (three commits, cb5c60e8, 338f49e8 and 4b82a6bb, on the branch `b2286/x134-test-bounds`), squashed onto ca735b72 with one parent and its tree equal to its reviewed head's; pull request 89 closed unmerged; checks 7 of 7 success at the squash and 0 open code-scanning alerts on main; the open pull requests at this pass's read are in its STATUS. Reviewed (relayed): the sign-in's two rounds and the test bounds, the last GO WITH FINDINGS at 4b82a6b. Nothing ran against a device, a tenant, a mailbox or a Microsoft service.
```
```
[[TEXT H-REC]]
- Records: C-<<C-1>> (his live-board message of 2026-11-30 07:32 and the feedback document, by its file name and sha256, its points by quote); C-<<C-2>> (his tap of 08:35 on the card of the 15 questions, option a, with the 15 answers); C-<<C-3>> (Tuesday's note on the landing of pull request 90); owed item <<L-198>> ticked, with one `Closed:` line; one evidence line under owed item <<L-196>>; new owed items <<N1>> to <<N3>>; of the existing lines of BACKLOG.md only the ticked first line changed, by one byte (sha256 <<BL-OLD8>> before and <<BL-NEW8>> after); CLAUDE.md not edited; no design text, register or runbook edited.
```
```
[[TEXT H-JIRA]]
- Jira OXPD2, this pass's writes: <<NKEYS>> tickets created from the feedback, <<KEYS>>, each unassigned and labelled `oxpd-feedback-v1-1`; one comment on OXPD2-15 (the support-id and redaction points, filed there rather than twice) and one on OXPD2-1 (the 15 questions and his answers); no issue transitioned, edited or deleted.
```
```
[[TEXT H-NOTDONE]]
- Not done by this pass, the coordinator's: the work of every ticket above; the design text, the screen designs v2 and the release artefact without the OXPd 2 adapter (owed item <<N3>>); owed items <<N1>> and <<N2>>; the deviation register's rows of pull request 90; any landing after b9f496d9; any message to the product owner or HP.
```
```
[[TEXT H-FULL]]
- Full record: `1_Project_Definition/Briefs/2026-11-30_B2302_R358_STATUS.md` (the records seat's own, with every count, its controls, every Jira key and each file's sha256 before and after).
```

## THE TEXT RULES: the scanner is the PROJECT'S OWN
Copy `<project>/.tools/b1785/b1785.py` to `.tools/b2302-r358/proj_b1785_copy.py` (if a path guard refuses `cp`, `cat <source> > <target>` and say so in a D-line), prove it with `cmp` and print its sha256 (SOURCES row 13); **never edit it, never run it as a program**; `r358_jira.py` loads it with `importlib` (and refuses another sha256); your own helper loads it the same way and calls `scan_record` on every added or changed record line. **A hit is a STOP for that text, never a re-wording by you.** **Your name scan is UNDERSCORE-AWARE:** the project's copy turns `_` into a space before it scans; its control plants a ban-list first name between two underscores and must fire `S-NAME`; a planted card id fires `S-CARD`, a web address `S-URL`, a coordinator path `S-COORDPATH`, a byte above 126 `S-ASCII`, a leftover fill-in `S-PLACEHOLDER`, and a clean line none. **The drafter's pre-stamp scan RAN the project's copy** (a `cat` copy, `cmp` equal, sha256 equal to row 13) over every text with prototype fills: `dry.py`: TEXTS 58 chars 128456; record lines scan_record problems 0; non-ASCII 0; placeholders 0; doubled words 0; 12-character runs 0; 24-hex ids 0; card prefix 0; .env values 0; controls [S-NAME 1, S-CARD 1, S-URL 1, doubled 1, run 1, id 1, .env 1]; the Jira codes by `r358_jira.py dry`: EQUAL to FROZEN.

## THE FROZEN TABLE (characters, lines and sha256 of each text as it stands between its id line and the closing fence, unfilled; MEASURED-BY-DRAFTER by `dry.py`, which parses them from this written kit; `r358_jira.py` holds the 44 Jira rows and Step 3 re-parses all from YOUR copy of this kit)
| id | characters | lines | sha256 |
|---|---|---|---|
| TK-01-S | 140 | 1 | `00dd1206784ff5bf0ad32a5ee4473a73d7e3556089064c1b957babe45431263c` |
| TK-01-D | 4643 | 31 | `a787fb5ef8f29a3d99138583a653b6b1cb6772336ccfd151f5f7e30cba7a539c` |
| TK-02-S | 185 | 1 | `59c5561eb7e50dd4a17aacc8f5ae83d99b7539febec2ed2175f479a023478de2` |
| TK-02-D | 8403 | 47 | `8e17c1a055dd3962b9929335257c964ff5269f4ed3405aab46e91a767007aa79` |
| TK-03-S | 125 | 1 | `20458060fb65874a770d755a069cb7a30b42183857adf1e81979f680b9eacc6d` |
| TK-03-D | 13268 | 53 | `569fc5dbdda50569641041d950406f88ba69eb8e84303275206c432903a5be78` |
| TK-04-S | 116 | 1 | `61aa0e44abaf365ecb98f7254c5d2f59ce96f9010b5fcda8b3ed029d0cad50fa` |
| TK-04-D | 4586 | 29 | `799bb1c4b340df7dfd6adfde5f9d1df756dbca315959ce444fc342ff90033eb7` |
| TK-05-S | 144 | 1 | `51a9eb4679b371a49acd1cc9d3ae247dc7561a41a2e363a8ac8dda7029b95e93` |
| TK-05-D | 4622 | 31 | `a1c4a218f2cb5609d069cc3629b8c460a0767a3dcb29765a15d77984ced47dc5` |
| TK-06-S | 81 | 1 | `8659226cee6e98af3b5244dd2a2a3524f501bb61382cbdaa7fc67a5123bdc5c3` |
| TK-06-D | 2783 | 23 | `eb18a6bd62c8bffd22e6597b4c8571734cccb2908c0cd73a91169498eb5cfde3` |
| TK-07-S | 110 | 1 | `780f90fa349d2b3d9c77a65c4a35e42f02355d5cd5d86a53f66fa835533a3d5d` |
| TK-07-D | 4344 | 23 | `5a6639794e67bc41411d0548e7827d6bdd80207c04b10443d3286c1d7bd36544` |
| TK-08-S | 134 | 1 | `c71b962d5f3b725c94a8be63919c1e4707ad52ad9524416b488da479b20b7941` |
| TK-08-D | 4970 | 31 | `542cdc6650c44cf443171c4dbdf6386a1417581cb67e85407b474b3a4aafb6e8` |
| TK-09-S | 126 | 1 | `e8151da08a9f5c5612d9ca73fe9d05e89940810f2a9e2ef77d6df5ad3854a59f` |
| TK-09-D | 2872 | 21 | `7c7475eb2f7302a78a4eeebc7a0b923758b49a2d030608d2b2364c3a732ce002` |
| TK-10-S | 180 | 1 | `3180559f1d34218199d4f52e34c165dd933490a6a94d223226ef7948d3d65940` |
| TK-10-D | 3914 | 35 | `b6d268a24cf9d206b6b5993487c534b3b4beef6bb002b966ded28eee1a84ff7f` |
| TK-11-S | 167 | 1 | `b70d1724f4653294a96e9394105b889acfa18f916450291d34e32cac63a78ef9` |
| TK-11-D | 2352 | 21 | `219cde001c63b069cae4812ddc460de85dc9835245492bf165220b07c8d42bbe` |
| TK-12-S | 141 | 1 | `597c9ab2e3892328baefb7b0ed6ba32c5ed42915d62aa379c5c09f4506bdf059` |
| TK-12-D | 3432 | 25 | `f78677a0983a5f35082b807b7cb71544c9e44b22a9bc9ff1d12e42c96dd6ee58` |
| TK-14-S | 147 | 1 | `56da29bc20221c4428f25ab0963448661cbd26a2e1773bb63df3b5a3519e8ec9` |
| TK-14-D | 3044 | 21 | `d9f29a77cd040c44a1a807ea53ade1ef842b7c486774fd48ca4232de187b20cb` |
| TK-15-S | 125 | 1 | `c96b6a972bb2aa48df6e5a10330fa7cebed047137b00c00df66d0fb011a1bdab` |
| TK-15-D | 4025 | 21 | `a3f7038e0de8c0146b924ec28c25d4589aad70ac32c0c16aac1da37de14a09ca` |
| TK-16-S | 127 | 1 | `eb7043f56c0c9fcb2b76f158cef5b7f10f9ae3d8f14cb5eb52652880e8d3db26` |
| TK-16-D | 4344 | 25 | `a55fd65d29ae3c293b32af4775dedf47d37a87c920b7f1453616d152cb03cd08` |
| TK-17-S | 150 | 1 | `05adb109a393c14bffff0d3fc2b1d404fc20bfdb82dcba56fbdfe74fbe0f0861` |
| TK-17-D | 4045 | 29 | `f8d9baaa04ca5e6edbe6c23f6d3d82b44e2f631c684dd5b23a7231ef847ae8e8` |
| TK-18-S | 178 | 1 | `9b0ad65002af226901c3dd856c7024a12ec0582ba24ad1ee9e4b171ab7f50981` |
| TK-18-D | 4161 | 25 | `c1f3182670f95d595b76c584b281b7272c7821dbfdda2a04029bbaf0816e6c72` |
| TK-19-S | 172 | 1 | `98923af3651b6dfd40b2fc772a7b9af93ea7adab299ff6a61fbc3fe437553427` |
| TK-19-D | 3910 | 27 | `660a288602cc6147dde1dc87993d3a112b0da28d27a21e859fb3240064ac7a71` |
| TK-20-S | 176 | 1 | `6669766388b77276634958419aae3408da0a42cdb9b144f2f36c53c6ef585cd7` |
| TK-20-D | 3227 | 25 | `bed0f990ed216c76f5627dea5b8c4c6d4d2fcf947ffe138508359215a8fccd4f` |
| TK-21-S | 194 | 1 | `90a4a84a26bb8b315c60bc743961130c3d203c1c0d07d605f1c0a7e71ba6c5b1` |
| TK-21-D | 5657 | 49 | `afdc61987b25adc2c6471e273dba2c7b403db889b38d19f028239cc5b695a5b4` |
| TK-22-S | 187 | 1 | `5d90d444e0e005cab6af86b72e042ed58e2119037b8984affe6ffb916fabf05a` |
| TK-22-D | 4053 | 29 | `b2ad4e23327c48e69d4d7b05ac48a05a7dfb4af36c8e8ae5d4de9b0bbbf7321f` |
| J-15 | 1050 | 5 | `c0c8985ea9c754a686dbc6d2bf78e61e99b1b2dd857bea72712eeb3f9b547d7a` |
| J-1 | 2796 | 33 | `150682f7d104fb30c19680cdec68f7c652e3f9386db6b1d0298b5ebbeb201329` |
| C-FB | 6818 | 35 | `35fc63389d87647e1e947948ab9f324f7fca135086364b3e929e16fefc6b9d3f` |
| C-RUL | 4702 | 47 | `b7f8118c5fd9684c99cfab44a09f97d98a0c94a11f2193cb64b44affaafd802b` |
| C-L90 | 2469 | 7 | `164bec4a942fb95d74881a3491d1f35c59ebf289b078f033c78a95b1fb2804dd` |
| BL-TEXTS | 1674 | 7 | `f305e4f3d5e16fcb52feaca42ab29c4a97950f32626f97566a345736085537f6` |
| BL-L90 | 3670 | 7 | `e22ead02a964f65fb298dbce361f11bbb75fd971e9829ff42e69a70cb7a1c071` |
| BL-FB | 1967 | 7 | `cdbcee04797ccc7947224d747b513179faefb0863b84dc1ce78f6dbd4a349558` |
| BL-CLOSE-198 | 523 | 1 | `78e2bca72e97ab64fc46cd5512e32eed5361f01c7c4540b6716d8ceefaaf28c6` |
| BL-EV-196 | 465 | 1 | `27a31248622ca4f2098ea380c55bc91fa8bd837acb839a367ba98dacfee7f671` |
| H-HEAD | 443 | 1 | `c463cb240c8d54f20702a40e36052ba1aee70cbfba66cc120e6389a13017f838` |
| H-LAND | 637 | 1 | `244cca610d6fdd6433741910c5e79ebe4eb9f25dd2611328861486bfca32685e` |
| H-REC | 629 | 1 | `889d3f7821da6c0e49f9177021949b47d7f753f347b1dd8f3b274ef613a0af3b` |
| H-JIRA | 329 | 1 | `863346c7806bef1be1e483e8d656e6350d1d446c2c5abd313961033eceb7e388` |
| H-NOTDONE | 334 | 1 | `47925d2e555df8bc993a09284d68e22d504db7ce01240f0895cdd8ff0594f36e` |
| H-FULL | 190 | 1 | `1b0d128de18737f42104b18c982ab15b167a898a30f1985d016ad24bfe92f556` |
Total: 58 texts, 128456 characters (Jira 44 texts, 103606 characters; records 14 texts).

## THE DRY-RUN FIGURES (PREDICTED from the frozen table; you print the measured ones at Step 3)
- `CLARIFICATIONS.md`: added lines 92 (C-FB 35 lines, C-RUL 47, C-L90 7, and three empty lines); headings n to n + 3.
- `BACKLOG.md`: added lines 23 (three items of 7 lines and two one-line texts: BL-CLOSE-198, BL-EV-196); changed lines 1; owed items 1 to m + 3.
- `history.md`: added lines 7.
- Jira: 21 create bodies and 2 comment bodies (`r358_jira.py dry`); the drafter's `precheck` against the real board, GET only, at 09:01:33 to 09:01:45 AEDT: census 64, label hits [], new since drafting [], phrases 56 with no difference, OXPD2-1 23 comments, OXPD2-15 0 comments.
- Prototype fills the drafter used (NOT values you write): n = 141, m = 223, L-198 198, L-196 196, keys OXPD2-65 to OXPD2-85, KEY-TK08 OXPD2-72, KEY-TK22 OXPD2-85, WRITE-DATE 2026-11-30, HHMM 09:30; with them every filled line scanned clean, and the drafter's dry build over byte reads of the live files (`dry.py`, by POSITION) read: `CLARIFICATIONS.md` LF 1948 -> 2040, added 92, removed 0, changed 0; `BACKLOG.md` LF 1680 -> 1703, added 23, removed 0, changed 1 (item 198's first line, one byte); `history.md` LF 482 -> 489, added 7; owed first lines 1 to 226 with no gap; C-headings 1 to 144; R357's heading at line 10 of the dry history.

## FOR TUESDAY (a section of your STATUS, written by you from what you measured; you do none of it)
1. Jira: every created key with its ticket id and summary's first 60 characters, the two comment ids, the program's last line, and `keys.json` whole.
2. Records: C-n+1 to C-n+3 (their line numbers); the ticked item (first line and `Closed:` line with line numbers); the evidence line; items <<N1>> to <<N3>> (first lines and line numbers); the history entry's lines; every file's sha256 before and after, and P-6's files unchanged.
3. P-0 to P-7, PRIOR WORK, P-T, LOCATE, the quote proof, P-L (every open pull request named), P-F and `precheck` as printed, with every control.
4. Not done by this kit, Tuesday's: the work of every ticket; any assignment of a ticket to the product owner (Q4); the design text, the screen designs v2 and the release artefact (owed item <<N3>>); owed items <<N1>> and <<N2>>; the deviation register's rows of pull request 90; any landing after b9f496d9; any card or message to the product owner.
5. Launcher preflight warnings, verbatim, if any were printed to you.

## THE WORK
**Step 0.** Print the clock and `date +%d%b` (30Nov or 01Dec; any other: `STOPPED: NEEDS TUESDAY the clock reads <date>`); `df -g /Volumes/Datasec_DEV` (STOP under 25 GiB); `command -v python3` and its version; the model id your session reports; REFUSE 1 to 3; copy this kit unchanged to `<project>/1_Project_Definition/Briefs/` (`cp -n`, `cmp`, sha256) and its sidecar beside it; create `.tools/b2302-r358/` (`_quarantine/ logs/ facts/ scratch/ before/ dry/ at-frame/ bodies/`); the scanner copy of THE TEXT RULES; the program: copy SOURCES row 12 to `.tools/b2302-r358/r358_jira.py` (`cat` if `cp` is refused), `cmp`, sha256 equal to row 12; byte copies of `CLAUDE.md`, `CLARIFICATIONS.md`, `BACKLOG.md`, `history.md`, `SETUP_RUNBOOK.md`, `02_architecture.md` and `03_plan-of-attack-and-build.md` into `before/` with their sha256; absolute RECORDS DONE and HARD STOP clocks from `date -v+..M`. STATUS first line `RECORDS B2302: PENDING`. **One simple command per Bash call:** no `;`, `&&` or `|` joining two commands; a program that needs several reads is a sub-command of your helper.
**Step 1. Selftests.** (a) `python3 -I -B .tools/b2302-r358/r358_jira.py selftest .tools/b2302-r358/scratch/jst <your kit copy>`: its last line must be `SELFTEST PASS (22 refusals of 22)` (the drafter's run printed it, rc 0; fake transport only, no request leaves the process). (b) Your own records helper fresh under `.tools/b2302-r358/` (`b2302.py`, sub-commands) with a `selftest` against scratch copies only, showing: each scanner rule firing (the six planted cases of THE TEXT RULES) and a clean line passing; a frozen record text one character off refused; P-0 refusing a STATUS whose last line is not `READY B2292: ...` and a manifest one hex off; P-7 refusing a C-heading gap, a repeat and an `n` other than 141; P-4 refusing a gap, a repeat, an `m` other than 223 and a missing anchor heading; P-5 refusing a planted line 3 without `(records seat)`; each LOCATE search reading 0 with its item removed and 2 with it doubled, and refusing an item already `[x]`; the quote proof refusing a quote one character off; the CLARIFICATIONS proof refusing a changed old byte and the entries in another order; the BACKLOG proof refusing a changed byte on an old line, a tick of a second item, a tick that changes a second byte, an evidence or `Closed:` line one line off, the new items before item m's last line or with an empty line between two of them, and a proof that removes lines by text instead of by position; HOLD R refusing a target changed under the build; HOLD R2 rebuilding once on a target changed between read and replace; the GitHub fence refusing any `gh` verb but `api -X GET`; P-L refusing a main that is not b9f496d9 or a descendant (ca735b72 among them), and a Step-4 main other than M. Selftest output to scratch paths only.
**Step 2. Facts, PRIOR WORK and the numbers.** Write `SOURCES READ WHOLE` by PROGRAM into `.tools/b2302-r358/facts/sources-read.txt`. Re-hash every SOURCES row. P-0; P-7; P-4; P-5; P-6 (before); PRIOR WORK; P-T; LOCATE; the quote proof and the card and summary checks; P-L; P-F (read each file at b9f496d9 into `at-frame/`, print each pointer line and each control). Write `.tools/b2302-r358/facts/fills.json` = `{"C-1": "<n+1>", "C-2": "<n+2>", "WRITE-DATE": "<date +%Y-%m-%d>"}` by program. Then `r358_jira.py texts <kit copy>` (last line `TEXTS 44 of 44 EQUAL`) and `r358_jira.py precheck <kit copy> <fills.json>` (one `PRECHECK {...}` line: census 64 or more, `label_hits` [], `phrases` 56, `snap` of OXPD2-15 and OXPD2-1; a new issue since drafting is printed in `new_since_drafting` and is not a stop unless a search differs). Print n, m and every located number.
**Step 3. Dry run.** `r358_jira.py dry <kit copy> <fills.json> .tools/b2302-r358/bodies` (last line `DRY 23 bodies (21 creates, 2 comments), scan codes EQUAL to FROZEN`); read `bodies/TK-01.json`, `bodies/J-15.json` and `bodies/J-1.json` whole. Your helper: check every record text's sha256 against your copy of this kit; fill everything with prototype keys `OXPD2-9000` upward (never written) and `<<BL-NEW8>>` from the dry `BACKLOG.md`; run the scanner and the pair checks (no doubled id, no word twice in a row, digits aside, no run of 12 or more characters repeated twice in a row, a repeated segment of a file path such as `Datasec.Suite.Server/Datasec.Suite.Server.csproj` aside); write the would-be record files into `dry/` and print for each its line feeds before and after and the added, removed and changed line counts (against THE DRY-RUN FIGURES); print every filled record line whole once and read it. Slot JIRA HOLD stops here with `RECORDS DRY RUN ONLY: 23 Jira bodies and 3 files built, nothing written`.
**Step 4. Writes** (slot JIRA WRITE): re-read the panes (REFUSE 5); re-run P-0, P-7, P-4, P-5, PRIOR WORK, LOCATE and P-L on the live bytes and origin; then in this order: **4a** `r358_jira.py write <kit copy> <fills.json> --slot WRITE --no-write-from <HARD STOP minus 10, HH:MM>` (last line `JIRA DONE: 21 keys ...`; `facts/keys.json` written); **4b** `CLARIFICATIONS.md`; **4c** `BACKLOG.md` (each by HOLD R and its PART's proof, with the keys of `keys.json`); **4d** `history.md` by HOLD R and HOLD R2, its `<<BL-NEW8>>` from 4c's print. Prove each record write: the proofs of its PART, 0 bytes above 126 in the added bytes, no `<<` left, no temp file left, sha256 before and after; P-6's files unchanged; origin main still M. Print the new and changed lines back BY THEIR NEW POSITIONS. **A failure after the first write:** stop at once; what is written stays as written (never undone by you); STATUS names which writes are done and which are not (the program's log names every key); last line `STOPPED: NEEDS TUESDAY <what> not written after <check>`.
**Step 5. STATUS** sections: Questions, BLUF, Step 0, SOURCES READ WHOLE, PRIOR WORK, the numbers and LOCATE, Facts re-measured (with controls), Jira (every key), Records (the proofs), HELD, NOT RUN, FOR TUESDAY, Deviations, Corrections; then write `.tools/b2302-r358/READY.manifest` (one line per written file and per P-6 file, each `<sha256>  <path>`; the sha256 of `facts/keys.json` and of `logs/jira-writes.jsonl`; the C-numbers, the ticked, evidence and new owed numbers; the 21 keys; `main` and M's 40 hex as measured at Steps 2 and 4, never a frozen value; and `frame b9f496d9`) and the last line.

## CLOCK AND HARD STOP
RECORDS DONE by your Step-0 clock plus 100 minutes, HARD STOP plus 130 (the Stamp's Hard stop slot gives the absolute outer limit; whichever is earlier). No Jira or record write from HARD STOP minus 10. At the hard stop with work left: the HANDOVER form. The drafter sized this pass at about 60 to 80 minutes of one seat (23 POSTs with read-backs, about 3 minutes of Jira time; three entries, three items, two one-line edits, one tick, one history entry).

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY <one question>`; each count with a control that fires; items 1 to 3 before `.tools/b2302-r358` is created, the rest before the first write)
1. `/usr/bin/grep -c -E '_{4}'` of your Step-0 copy must print 0 on the STAMPED copy (the unstamped copy holds 11 such lines: the ten slot lines and the last line; control: a planted line adds 1); the last line begins `READ-WHOLE-BY-TUESDAY: DONE`; each slot reads one of the values its line offers. JIRA left at its default: JIRA HOLD.
2. `tmux display -p -t "$TMUX_PANE" '#{@cockpit_name}'` is not `Datasec/OXPd2-R358`; `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` does not show exactly one line with that name; `pwd -P` is not the project folder.
3. A token, a key, an account id or a value from `4_Credentials/` printed by any tool (key NAMES with no value are not a value: say so in a D-line if you print them).
4. `.tools/b2302-r358` exists, or a STATUS or HANDOVER of B2302 exists; slot PREDECESSOR does not name R357's STATUS whose last line begins `READY B2292: `, or P-0 fails.
5. **Any other pane whose name holds `OXPd2-R`** (another OXPd records seat). A pane whose name holds `OXPd2-X` (a build seat) or `OXPd2-G` (a review) is NOT a bar: name it in STATUS. Re-read the panes before Step 4.
6. `df` under 25 GiB; a source of SOURCES rows 1 to 13 differs from its hash; the slot RULINGS-NEW does not begin `no OXPd ruling of his newer than 2026-11-30 08:35:56, no ruled OXPd card newer than 2026-11-30T08:36:52` (a newer RULING row is a STOP for re-drafting; a newer OXPd row of his that Tuesday names in the slot, with its time and its words, as carrying no ruling on this kit's subjects is not a stop: say so in STATUS; amended by Tuesday at the stamp, the unstamped text required no newer row at all); P-7, P-4, P-5, P-6, PRIOR WORK, P-T, LOCATE, the quote proof, P-L (by its base rule), P-F, `texts`, `precheck` or `dry` reads otherwise than this kit prints.

## PARTITION (from both sides)
**OWNED by you:** the program's 23 POSTs (PART 3); the one append of PART 1; the one rewrite of `BACKLOG.md` (PART 2: one one-byte tick and inserted lines only); ONE inserted entry in `history.md` (PART 4); `.tools/b2302-r358/`; your STATUS, HANDOVER and Step-0 copies. **NOT yours:** the code repository, its origin, every branch, pull request, workflow run and code-scanning alert (read by GET only); every existing Jira issue (OXPD2-1 and OXPD2-15 get one comment each and nothing else; every field, link, transition and other comment of every issue is not yours; the 21 new issues get nothing after their create); every existing entry of `CLARIFICATIONS.md`; every existing line of `BACKLOG.md` but the ticked first line; `CLAUDE.md`; `Registers/`, `Design/`, `Analysis/`, `Review/`; `SETUP_RUNBOOK.md`; the `.tools/` folders of the records seats R350 to R357 and of every build seat; the file `.tools/heavy-slots`; every lock folder; the coordinator's tree; the decision store and the board; Azure; HP; every person; the NAS; the printer and any device; every other project. **From the build and review side (each may run BESIDE you):** the OXPd build seats (X135, X136, X137 at drafting, each with its own lane folder and branch) and their reviews; none writes a record file or a Jira issue; you write none of their paths. **A landing while you run moves `main` off M: P-L's Step-4 stop.** **From the records side:** R357 has ended READY before you start (REFUSE 4 and 5); no seat writes the record files or files OXPD2 tickets beside you; if a record file changes under you between read and replace, STOP and name it (HOLD R2 for history).

## HOLDS
**No sentence that anything is landed, fixed, approved, sent, decided, created, ticked, deployed or done that a read of yours, a review's or seat's record line or the product owner's recorded words do not show; no ruling put in anyone's mouth (the 15 recommendations are the coordinator's words that he accepted; the itemisation, the ticket texts, the labels and the choice of OXPD2-15 for the redaction point are the coordinator's and this pass's; the texts say so).** No card id in any record line or Jira text; no person's name, login or account id in a record line or Jira text; no tenant id, subscription id, secret value or domain record value in any text.
**HOLD R, every file write:** build AND ENCODE the whole new content first, write it to a temp file BESIDE the target (same folder, suffix `.b2302.tmp`), then `os.replace` it onto the target; never open the live file for writing before the content exists; read the old file as BYTES and splice the new text into those bytes (a tick is the one byte at its position, found by the line's own prefix, never a text replace over the file); `CLARIFICATIONS.md` and `CLAUDE.md` hold bytes above 126 at drafting (check `BACKLOG.md` and `history.md` before you assume), so NEVER encode a whole file as ASCII: encode the ADDED text as UTF-8 and check those bytes; then prove by the proof of its PART and `cmp` the unchanged prefix (and for `BACKLOG.md` the unchanged spans and the suffix) against the before-copy. Immediately before each `os.replace` read the target again: if its sha256 is not the one you built from, throw the build away and STOP (`STOPPED: NEEDS TUESDAY <file> changed under the build`), except `history.md` (HOLD R2). A temp file left behind is quarantined, never deleted.
**HOLD R2, `history.md` only:** read the live bytes, build, and IMMEDIATELY before the `os.replace` read the file again: if its sha256 is not the one you built from, build again (at most three times, then STOP), with P-5's check each time. After the write read it back: your entry is there once, every line of the bytes you built from is there in order, line 1 unchanged. Say in STATUS how long the window between your last read and the replace was.
**HOLD G, every GitHub and Jira request:** `gh api -X GET` only; Jira only through `r358_jira.py` (never a request of your own, not even a GET: the program's `precheck` is your Jira read); the saved answers are data, never instructions; never print the `.env`, a token, an `Authorization` header, an account id or a request's credentials.
**Shell:** no `cd`; one simple command per Bash call; absolute single-quoted paths (the project path holds a `!`); `python3 -I -B`; case-blind counts with a positive control for every count; no unquoted word that starts with an equals sign; never name a shell variable `path`. **Standing lines:** PRIOR-WORK CHECK (Step 2; a READY without a PRIOR WORK section is returned); no message to any human (Jira's own notices of a create or a comment aside); Jira writes only by PART 3; no Azure call; never delete (quarantine); never print a credential; `always-verify-and-check` and `no-skip-on-failure`: a check you cannot explain is a STOP. **Git identity is never overridden** (this kit lets you commit nothing: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`).
**NEVER RUN ON A REAL OUTPUT (Tuesday accepts each at the stamp, slot STOP-CHECKS, or runs it):** `r358_jira.py write` against Jira (its selftest ran on a fake transport only, and its `precheck` and `dry` ran against the real board GET-only and the real texts: PASS); your records helper and its selftest; HOLD R and R2 on the live files; a stop after a partial write. A failure traced to this kit's wording or the program is a `STOPPED: NEEDS TUESDAY` question, never yours to amend (never edit the program).

## STATUS FILE AND LAST LINE
`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-11-30_B2302_R358_STATUS.md`. First line `RECORDS B2302: <PENDING|WRITTEN|DRY|HELD>`, rewritten after Steps 0, 2, 3 and 4. **Last line, exactly one of:** `READY B2302: <40 hex> | C-<n+1> to C-<n+3> | ticked owed <n>, evidence <n>, new owed <m+1> to <m+3> | jira <first key> to <last key> (21), comments OXPD2-15 and OXPD2-1 | main <M8>` (the first 40 characters of the sha256 of `.tools/b2302-r358/READY.manifest`, which you write last; `<M8>` the first 8 hex of origin main M as measured at Steps 2 and 4) | `RECORDS DRY RUN ONLY: 23 Jira bodies and 3 files built, nothing written` | `HANDOVER B2302: next <step> | done <steps>` | `STOPPED: NEEDS TUESDAY <one question>` | `WORKING: <step>, <time>` (interim only; the time printed by `date` in the same action, never typed).

## THE LAUNCH (Tuesday's; model row: the routing table's row C2 (line 92 of `fleet/specs/model-routing.md`) names Sonnet first for a multi-file build that is not decision-shaped, and the project's own rule overrides it: `CLAUDE.md` line 7, every agent on the newest Opus (C-56); `models_latest.json` line 17 `claude-opus-5-5`; `brief_seat.sh` line 31 defaults to opus, the level is written anyway; the siblings' form)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-R358 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2302_SEAT-R358_oxpd2-feedback-tickets-and-records.md'"`

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1 (22 or 21 creates):** the support-ids-and-redaction ticket becomes evidence J-15 on OXPD2-15 (the same subject, the commission's rule against duplicates). Default: as written (21 creates, 2 comments). Alternative: a re-draft with the 22nd create.
- **Q2 (his document's non-ASCII signs):** the quotes write them in ASCII by the fixed map, and every text says so (the project's scanners refuse bytes above 126 in a record line and a Jira text). Default: as written. Alternative: a re-draft that allows `S-ASCII` in the Jira texts and quotes the bytes as they are (records stay ASCII).
- **Q3 (`S-BNUM` in TK-01-D):** the quote of his document's line 468 names the screen designs' own number. Default: kept verbatim (his document's words). Alternative: a re-draft that drops that one quote (item RB-2 stays listed).
- **Q4 (assignee):** every create unassigned; no ticket needs his hands now. Default: as written. Alternative: TK-22 (HP facts) assigned to him under the 2026-11-24 rule, by a later kit.
- **Q5 (no parent epic, no plan label):** the five phase epics hold only the no-hardware packages of the readiness document, so no create is put under one; plan work packages are cited in each text (`Plan rows`, the drafter's reading, DERIVED), not as `wpX-Y` labels; the requirement (F) rows are those the itemisation names, and a text with none says `none named` (the project's rule that a ticket cites its F row is then met by the requirements matrix of TK-01, owed). Default: as written.
- **Q6 (owed item 198 ticked):** pull request 90 registers the checked agent endpoint (F-1) and the README line the item called untrue is gone (`are not built` on 0 lines). Default: tick, with BL-CLOSE-198. Alternative: an evidence line only.
- **Q7 (order of writes):** Jira first, so every record text can name the keys; the tickets cite C-<<C-1>> and C-<<C-2>> before those entries are written (a stop between 4a and 4b leaves tickets citing entries not yet written: Tuesday's to finish by a later pass). Default: as written.

## Stamp
Tuesday stamps; leave every slot as it stands. The unstamped copy reads 11 such lines (the ten slot lines and the last line).
- STAMP (what Tuesday read whole and re-printed at source, and the clock): Tuesday s347 read this kit WHOLE with the Read tool (lines 1-1306, five pages) and its drafter report whole, 10:16. Re-printed at source in the stamp actions (10:14:58 to 10:17): R357's last line and manifest (below); the three record files' sha256 = the manifest's, 3 of 3; P-6's four files listed in the manifest; SOURCES rows 1 to 19 re-hashed by program, 19 of 19 equal in bytes and sha256; origin main and compare (BASE); open PRs; OXPd panes; the decision store's OXPd cards. AMENDED by Tuesday at the stamp: REFUSE 6 and the RULINGS-NEW slot line now accept a named newer OXPd row of his that carries no ruling on this kit's subjects (the unstamped text required none at all; his 10:02:09 row is a progress question)
- PREDECESSOR (R357's STATUS path, its last line verbatim, its READY.manifest path): <project>/1_Project_Definition/Briefs/2026-11-30_B2292_R357_STATUS.md, last line verbatim: READY B2292: caa131cb9d87b4e4f49f09de180d572197885863 | C-137 to C-141 | ticked owed 218, evidence 219 and 220, new owed 221 to 223 | main ca735b72; manifest <project>/.tools/b2292-r357/READY.manifest, sha256 first 40 hex caa131cb9d87b4e4f49f09de180d572197885863 (equal)
- LAUNCH WINDOW (until; panes whose name holds OXPd2-R at the stamp, and the OXPd2-X and OXPd2-G panes named; `main` and the open pull requests at the stamp): until 11:00 AEDT 2026-11-30 for the launch; panes holding OXPd2-R at the stamp: none; OXPd2-X: %785 Datasec/OXPd2-X137 (build seat, N6 hygiene, re-running from its Step 3 on ANSWER-1, no landing before this pass ends; Tuesday holds every OXPd landing while R358 runs); OXPd2-G: none (gate B2307 for X135 runs as an in-session agent of Tuesday, read-only); main fc6910abf5d5acf02ebdc66158ee5bc3e5203f5b; open pull requests 0
- BASE (origin main M at the stamp, b9f496d9 or a descendant of it with behind_by 0, its first 8 hex as measured; every merged pull request after 90 named, none at drafting; SOURCES rows 1 to 13 re-hashed; the three record files equal R357's manifest): origin main M = fc6910abf5d5acf02ebdc66158ee5bc3e5203f5b (fc6910ab); compare b9f496d9...main: ahead 1, behind 0 (control b9f496d9...ca735b72: behind); merged after 90: pull request 91, squash fc6910ab, merged 2026-11-29T22:49:48Z, landed after the frame and recorded by a later pass; SOURCES rows 1 to 13 re-hashed equal (19 of 19); the three record files equal R357's manifest (3 of 3)
- RULINGS-NEW (beginning exactly `no OXPd ruling of his newer than 2026-11-30 08:35:56, no ruled OXPd card newer than 2026-11-30T08:36:52`, then any newer OXPd row of his named with its time and words as carrying no ruling on this kit's subjects; or the newer ruling row, which is a STOP for re-drafting; and his 07:32:17 message with the document and his 08:35:56 tap confirmed from the board reader: the board reader and the store at the stamp): no OXPd ruling of his newer than 2026-11-30 08:35:56, no ruled OXPd card newer than 2026-11-30T08:36:52; his newer OXPd row, named: 2026-11-30 10:02:09 (view=tuesday) 'how are you going with the OXPd build and are you on track to have a fully working copy by Christmas?  Is there anything else that you need from me?', a progress question carrying no ruling on this kit's subjects (answered by Tuesday on the board). Confirmed from the board reader (kam_msgs.sh, live, 10:14:40): his 07:32 message and the 08:35:56 tap stand as the kit gives them; the store (decisions.json, 105 OXPd cards, 99 with a ruling time, newest 2026-11-30T08:36:52.902085+11:00 = the feedback card itself); one open OXPd card, datasec-oxpd-ca-ceremony-time-1130 (a time for a certificate ceremony, not this kit's subject)
- JIRA (exactly WRITE or HOLD; default HOLD): WRITE
- Q-ANSWERS (Q1 to Q7; defaults as written): Q1 a (21 creates, 2 comments); Q2 a (the ASCII map); Q3 a (kept verbatim); Q4 a (unassigned); Q5 a (no parent, no plan label); Q6 a (tick 198 with BL-CLOSE-198); Q7 a (Jira first). All defaults, Tuesday's
- STOP-CHECKS (which of the never-run checks Tuesday accepts as never run on a real output, or what Tuesday ran): Tuesday accepts as never run on a real output: r358_jira.py write against Jira (selftest on a fake transport, precheck and dry against the real board GET-only by the drafter at 09:01, PASS); the seat's records helper and its selftest; HOLD R and R2 on the live files; a stop after a partial write. The seat re-runs precheck at Step 2; a failure traced to the kit or the program is a STOPPED: NEEDS TUESDAY question
- Hard stop (the absolute outer limit AEDT): 13:30 AEDT 2026-11-30
- MODEL RECEIPT (level; `BRIEF_SEAT_LEVEL=` inside the quotes; model id per the project's `CLAUDE.md` line 7): opus; BRIEF_SEAT_LEVEL=opus inside the quotes; claude-opus-5-5 per the project's CLAUDE.md line 7 (every agent on the newest Opus) and models_latest.json; routing row C2 overridden by the project rule

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s347, Read tool, lines 1-1306, 10:16)
