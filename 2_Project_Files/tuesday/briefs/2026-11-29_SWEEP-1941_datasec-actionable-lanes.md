# SWEEP-1941: Datasec tickets agents can work now, in lanes (read-only sweep, Sun 29 Nov 2026 evening)

Commissioned by Tuesday s341 from `2026-11-29_SWEEP-1941_COMMISSION.md`; `DRAFTER_RULES.md`, the 11-27 commission and the 11-27 answer (`2026-11-27_SWEEP-2055_datasec-actionable-lanes.md`) were read whole first; every row of the 11-27 answer was re-checked, not copied. One in-session sweep agent; first instrument call Sun 29 Nov 2026 19:41:15 AEDT, last `date` print 19:45:06 AEDT (before this file was written). **HPSM-POC not read, counted or listed (hold to the end of 2026-12-10); myPKI, CypherKey, Lead_Bot skipped; OXPd not swept.** Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/sweep1941/` (`RD.tsv`, `MPSCALC.tsv`, `PCOMP.tsv` fresh dumps; `rd_candidates.txt`, `rd_paths.txt`, `rd_tree.txt`, `rd_commits.txt`, `rd_new.txt`, `carried.txt`, `notes_2026-11-28.txt`, `pickup_head.txt`).

## BLUF

| project | open (instrument + predicate) | actionable now | lanes |
|---|---|---|---|
| NexusAI (RD) | **922** (was 916): To Do 375, Testing 331, Release Ready 199, In Progress 8, Put on Hold 7, Declined 2 (sum 922) | **68 To Do keys** (63 carried from 11-27 + RD-1052 to RD-1056, five new lock-tooling tickets); RD-455 and RD-981 LEFT the set (landed, PR 269) | 4: **L1 lock tooling (outside git)**, L2 backend, L3 static front end, L4 tests/scripts/CI |
| MPS Calculator (MPSCALC) | **165** (unchanged), all Backlog | **0** | 0. No ticket, label or stamp changed since 11-27; no commit on main since #230 |
| Security Composer (PCOMP) | **74** (unchanged), all Backlog | **0** | 0. Same: no change, main still `3222c898` |

Counts: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/board_count.sh jira <site> <email> <token> '<jql>'` (via the 11-27 `count.sh` wrapper, token sourced in a subshell, never printed). Every JQL `project = <KEY> AND ( statusCategory != Done )`; printed `TOTAL=922`, `TOTAL=165`, `TOTAL=74`, each "(limit was 5001, so this is a real count and not a cap)". The dump (`jq.py dump`, GET, every page) has the same row counts (922, 165, 74). RD per-status counts by board_count.sh with `status = "<name>"` each non-zero: 375, 331, 199, 8, 7, 2 = 922 (no zero rests on an unresolved status name).

**Top three by value across the three projects:**
1. **NexusAI L1, lock tooling (RD-1053, RD-1054, RD-1055, RD-1056, then RD-1052's last step).** The rd490 port-band fix is on main (PR 270), so the only things between one jest holder and three are these four follow-ups and writing `slots-jest`. The ticket's own measurement (2026-11-27): three verifies at once cost at most 3% each, "about 2.9 times the work an hour". Every NexusAI build lane below waits on one lock until this is done.
2. **NexusAI L2, backend (RD-1010 with RD-1050, RD-1048, RD-1049, RD-820, RD-387).** RD-1010: 30 body-read handlers that 500 on a body no parser read (security label). RD-1050 and RD-1049 are security-labelled gate findings; RD-1048 is a stale-query bug.
3. **NexusAI L3, static front end (RD-1038 then RD-1014 kit 2).** RD-1038: a contrast failure that keeps the e2e contrast suite red; RD-1014: 165 unescaped HTML or `data-arg` writes (Medium, security label), builds on RD-1016's landed `escapeHtml`.

**What changed since the 11-27 sweep** (programs: `comm` of key lists, `join` of status and `updated` stamps over the two dumps, control: 916 of 916 old keys joined; `gh api -X GET compare`):
- RD: gone none; new **RD-1051 to RD-1056** (six, all To Do). No status and no `updated` stamp changed on any of the 916 old keys, so the 290 carried exclusions have no Jira change since.
- NexusAI main moved `d2aeecf8` to **`e98b6fd9`** (merge of PR 270 at 2026-11-27T15:39:26Z; `gh api -X GET commits`, 8 commits ahead, 8 files). PR 269 (RD-455, RD-981, merged earlier) and PR 270 (RD-1051) are the only landings; open pull requests 0. Files the compare touched: `backend/routes/entraProvisioning.js`, `backend/services/entraProvisioning.js`, `backend/simpleDb.js`, `__tests__/helpers/test-server.js`, `__tests__/rd490-open-access-banner-browser.test.js`, two new tests (`rd455-...`, `rd981-...`), `scripts/verify-expected-counts.json`. **`backend/server.js`, `static/**`, `scripts/**` (other than the counts file) and `backend/services/cspReport.js` did not change**, so every file and line pointer of 11-27 for those stands.
- MPS main `c295071b` and Composer main `3222c898`: unchanged (`compare ... identical`, ahead 0), open pull requests 0 in both.
- Tuesday notes: `daily_tuesday/2026-11-28.md` and `2026-11-29.md` name no MPSCALC or PCOMP key (scan: `grep -o -E 'MPSCALC-[0-9]+|PCOMP-[0-9]+'` over both notes plus the pickup head, 0 hits; the same scan finds `RD-1053` 7 times, so the instrument fires). The only RD keys they name are RD-1051 to RD-1056. No DROPPED or HELD line names any key in the actionable set (word-boundary count per key over pickup lines 1-140 and the two notes: 0 for every candidate except RD-1053 to RD-1056, whose hits were read: they are the lock follow-ups' own creation and the install report).

---

## 1. NexusAI (Jira RD, repo `datasecau/Reporting_Dashboard_Au`)

### 1.1 Frame
- Origin main `e98b6fd984bf7eaaf55fa0302dac222b5e6ee5f3`; tree read by `git/trees/<sha>?recursive=1`, `truncated` false, 1087 blobs; control: `rd1045-boot-folders-are-persistent` found (1). Local `2_Project_Files` checkout was not read (stale). Every file path in the 68 tickets' descriptions and newest five comments was tested against that tree by program (`rd_paths.txt`): every repo path exists; the not-found strings are evidence-report paths outside the repo, `express.json` (a symbol), `session-tools/nexusai-lock.sh` (outside git, read directly) and `Launch_Claude.command` (outside git).
- Authority: C-224 demo-deploy hold stands (card `nexusai-demo-deploy-c224-1123`); the demo-environment reviewer gate (card `datasec-nexusai-demo-env-reviewer-1127`, delivered 18:20 today by N189: environment `demo` with one required reviewer, nothing deployed) does not change it. **No deploy from any lane below.** Production, money, external comms need Kam. Authority text of `CLAUDE.md` not re-read today (11-27's reading stands).
- Sizes: S under 1.5 h, M 1.5 to 4 h, L more. J = needs a jest holder at verify.

### 1.2 Jest lock state, measured today (the commission asked for it)
- **B2175's rd490 fix LANDED**: PR 270 merged, main `e98b6fd9` (note 02:39 on 11-28; compare above shows `rd490-open-access-banner-browser.test.js` +22 -6 and `test-server.js` +3 -2 on main). The main push Build read `VERDICT: PASS 6655/6655 tests across 421 suites` (11-28 notes).
- **Live lock** `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/session-tools/nexusai-lock.sh`: sha256 begins `52713e55` (`shasum -a 256`), 498 lines; the candidate installed by N188 (B2202) at 03:15 on 11-28. Lock base `session-tools/locks-laptop-1017/`: no `nexusai-jest.lock` directory, `queue-jest` empty, **`slots-jest` ABSENT** (`ls`: No such file), so the lock still allows **one** jest holder. `ps` shows no jest process. (The older `session-tools/locks/nexusai-jest.lock` dated 2026-09-23 sits in a base the script does not use by default; its owner pid names a 2026-09 seat on a different volume: not the live base, not touched.) The pickup (line 77, written 11-29 evening) says "NO NexusAI seat live".
- **Serial or parallel:** until `slots-jest` is written, every lane's `npm run verify` is serial (one holder). The rd490 collision itself is gone on main, but a tree from before PR 270 must still run alone (RD-1053). **May run beside the lock (no jest in the seat):** kit drafting for any lane; the NexusAI records pass R346 (kit B2203, drafted, 280 KB, unstamped, owed to a fresh seat per pickup line 91/100); static read-first measurements that need a browser but not jest (UNMEASURED whether a browser and one jest holder may share the machine); L1's shell-level proofs of the lock (its own jest proof arm, if any, takes a holder).

### 1.3 Actionable (To Do, buildable now)

#### L1, lock tooling (value 1; owns `session-tools/nexusai-lock.sh` and the file `session-tools/locks-laptop-1017/slots-jest`, both OUTSIDE git; no repo file)
| key | title (short) | size | what it touches |
|---|---|---|---|
| RD-1053 | a test tree from before the RD-1051 port-band change must run alone | S-M | lock lines ~108-160 (the worktree-slot read, `wslot=`); either record `unknown` when the caller's rd490 wrapper still holds `PORT_BAND = { start: 38900`, or require `git merge-base --is-ancestor` for the RD-1051 merge. **Blocks writing `slots-jest`.** (A fix-shape choice is in the ticket; either is the seat's, recorded.) |
| RD-1054 | callers declare the worktree slot of the tree they run, not of their working folder | S-M | lock side: honour `NEXUSAI_WORKTREE_SLOT` (already read at lines 130-137); the wrapper half (export it from the target tree's own `worktreeSlot()`) lives in kit/launch text, which is Tuesday's: UNMEASURED which wrapper files exist |
| RD-1055 | owner file records the holder's process start time; stale test compares it | S | lock line ~484 (owner write, now has no `pstart=`), stale test (line ~224 already does this for queue tickets) |
| RD-1056 | waiting message names free slot 1 | S | message text only |
| RD-1052 | counted jest slots: the last step is writing `slots-jest` = 3 and repeating the 3-at-once measurement | S (after the four above) | `slots-jest` file; one real run of three `npm run verify -- --maxWorkers=2` at once (needs three trees; load, 18 cores) |
Order: RD-1053, RD-1054 (lock half), RD-1055, RD-1056, then RD-1052. Install by atomic rename with the old copy kept beside it (as N188 did, `nexusai-lock.sh.pre-b2175-20261127T161121Z`). **Install while the lock base shows no holder** (it shows none now). Needs a jest holder only for its three-at-once measurement and any jest proof arm. Never deletes; the older copy is kept.
Why value 1: it multiplies the throughput of L2 to L4 (three concurrent verifies instead of one). Filing: RD-1052 to RD-1056 all exist; nothing to file.

#### L2, backend (value 2; owns `backend/server.js`, `backend/services/scimProvisioning.js`, `backend/services/cspReport.js`, `backend/seedDemoData.js`, `__tests__/rd759-796-csp-intake-edges-and-typed-fields.test.js`, `__tests__/rd293-seed-runs-on-local-boot-path.test.js`, and ONE NEW test file per key; J)
| key | title (short) | why actionable | size | files (read at `e98b6fd9`; `server.js` unchanged since 11-27) |
|---|---|---|---|---|
| RD-1010 | 30 body-read handlers answer a body no parser read with a 500 | list is in the ticket; census over HTTP first, then early check keeping each field-read line byte-identical; order of 400 versus 403 taken from each route's own answer and recorded | M | `backend/server.js` (many regions as ticketed) + census script/cells (new file) |
| RD-1050 | a refused SCIM token with a body the JSON parser refuses writes no audit row | ticket cites mount `server.js:22444-22446` and limiter `scimProvisioning.js:128`; fix: token check before the parser, or an error handler writing the same thin row | S | `backend/server.js`, `backend/services/scimProvisioning.js` + 1 test with the real mount |
| RD-1048 | PUT `/api/risk-conditions/:id` keeps the old `kql_query` when the text changes | proposal in the ticket (clear when `condition_text` differs) | S | `backend/server.js` (PUT; ticket cites 21397; readers 5141, 21544, 21613) + 1 test |
| RD-1049 | CSP intake: a `data:` authority-form address keeps an at-sign; two wordings owed | the product owner's 2026-11-11 ruling on RD-759 is the authority; move the refusal above the host branch (a new cell is needed: the review's mutant turned no cell red) | S | `backend/services/cspReport.js` (96-99 as ticketed), the rd759 test header lines 10-11, 18 |
| RD-820 | `validateConditionWithAI`'s own AI-off gate has no cell | extract with injected deps, add a cell and a mutant; leave the Azure/Ollama body alone | M | `backend/server.js` (:5926 and :6969 as ticketed; line numbers unmeasured today) + one new backend module + 1 test |
| RD-387 | RD-293 gate residue: seed warning has no guard, near-miss `SEED_DEMO_DATA` values silent, two boots double-seed | now in the same lane as `server.js`, so the 11-27 straddle is gone; do it AFTER RD-1010 | M | `backend/seedDemoData.js`, `__tests__/rd293-seed-runs-on-local-boot-path.test.js`, the seed call site in `backend/server.js` (UNMEASURED which file holds the warning) |
Order: RD-1010 (Opus-class review; census first), RD-1050, RD-1048, RD-1049, RD-820, RD-387. Changes since 11-27: RD-455 and RD-981 are gone (landed); the old "L2" files `entraProvisioning.js` (service and route) and `simpleDb.js` are now on main with those fixes and are owned by nobody here.

#### L3, static front end (value 3; owns `static/**`, `tests/e2e/**`, `backend/services/riskAlertScheduler.js` for RD-396 only, and the guard wrapper `__tests__/rd490-open-access-banner-browser.test.js`; J + a real browser for first-run and contrast keys)
Sizes and files as in the 11-27 file section 1.3 L3; every path re-tested at `e98b6fd9` (exists), stamps unchanged, no held or dropped line. In order:
| key(s) | size | files |
|---|---|---|
| RD-1038 (High Risk label contrast) | S | `static/css/index-styles.css`, `static/css/dark-mode.css`, contrast baselines; prior rulings on brand chrome and badge label colour apply (11-27 list), the seat records the token it picks |
| RD-1014 kit 2 (165 unescaped writes) | L | `static/js/index.js`, `first-run-setup.js`, `settings.js`; builds on RD-1016's single `escapeHtml` (landed) |
| RD-117, RD-188, RD-220 (CSP-refused inline styles) | M (one measure-first kit) | `static/js/first-run-setup.js`, `static/first-run-setup.html`, `static/js/index.js`; first step: one real-browser count at main |
| RD-259, RD-416, RD-687 (first-run and console errors) | S-M each | `static/index.html`, `static/index-offline.html`, `static/js/first-run-setup.js`, `static/css/first-run-setup-styles.css`; RD-416 part (3) (502 to 4xx) EXCLUDED |
| RD-144, RD-351, RD-164, RD-222, RD-261, RD-483, RD-613, RD-832 (dashboard and chrome) | S to S-M | `static/index.html`, `static/js/index.js`, `static/css/index-styles.css`, `dark-mode.css`, `first-run-setup-styles.css`, `brand-buttons.css`, `static/admin.html`, `static/legal.html`, `static/js/admin.js` |
| RD-371, RD-373, RD-176, RD-151, RD-396 (revoke UI and settings) | S-M each | `static/js/entra-provisioning-ui.js`, `static/settings.html`, `static/js/settings.js`, `static/css/*`, `backend/services/riskAlertScheduler.js` (RD-396); RD-151 adds one cell to `__tests__/settings-cost-form.test.js` (L4's file: coordinate) |
| RD-512, RD-513, RD-515 (banner guard) | M, one owner | `tests/e2e/open-access-banner-guard.js`, `static/first-run-setup.html`, the rd490 wrapper (**PR 270 changed this wrapper and `test-server.js` since 11-27: the seat must start from main `e98b6fd9`**) |
| RD-145 (vendor CDN files) | L, last | all `static/*.html` + new vendored files (licence line per file) |

#### L4, tests, scripts, CI, package (value 4; owns `scripts/**`, `.github/**`, `package.json`, `JIRA.md`, `__tests__/helpers/**` and every EXISTING `__tests__/*` file except the three named for L2 and L3 (rd759, rd293, rd490 wrapper); J)
Same keys as 11-27 section 1.3 L4, all re-tested: RD-1046 then RD-249 (`scripts/qa-surface-up.sh`, `__tests__/rd1044-qa-surface-first-boot-block.test.js`); RD-348 (`.github/workflows/build.yml`); RD-394 (`JIRA.md`, `scripts/lib/jira-site.sh`; launcher half EXCLUDED); RD-586 (`scripts/jira-query.sh`); RD-397 (`scripts/build-commit-sha.sh`); test-only residues RD-345, 352, 355, 378, 379, 384, 540, 566, 572, 595, 597, 599, 600, 623, 726, 757, 829, 1018, 1024, 1027, 426, 320 (S to M each; files as 11-27); RD-134 (new files per scheduler, `backend/services/schedulers/` has 13 files, read only); RD-668 with RD-918 (`package.json`, lockfile, jest config; one owner); RD-1047 last (58 existing test files; **it lists the rd490 wrapper, rd759 and rd293 test files, so it runs ALONE after L2 and L3**; also `__tests__/helpers/persistent-temp-root.js`). Order: RD-1046, RD-249, RD-348, RD-394, RD-586, RD-397 (not jest), test-only residues, RD-668 with RD-918, RD-134, RD-1047.
`__tests__/helpers/test-server.js` changed in PR 270: L4 owns it; the seat starts from `e98b6fd9`.

### 1.4 Lanes: both sides (file-disjoint, by value)
1. **L1** owns `session-tools/nexusai-lock.sh` and `slots-jest` (outside git). MUST NOT touch any repo file, any other file in `session-tools/`, or the `locks*` directories except its own proof copies in a scratch base.
2. **L2** owns `backend/server.js`, `backend/services/scimProvisioning.js`, `backend/services/cspReport.js`, `backend/seedDemoData.js`, the rd759 and rd293 test files, new test files. MUST NOT touch `static/**`, `scripts/**`, `.github/**`, `package.json`, `backend/services/entraProvisioning.js`, `backend/routes/entraProvisioning.js`, `backend/simpleDb.js`, other existing test files.
3. **L3** owns `static/**`, `tests/e2e/**`, `riskAlertScheduler.js` (RD-396 only), the rd490 wrapper. MUST NOT touch other `backend/**`, `scripts/**`, `__tests__/helpers/**`, any other existing test file (RD-151's one cell in `settings-cost-form.test.js` is the named exception, agreed with L4).
4. **L4** as above. MUST NOT touch `backend/**` (the one `accessAudit.js` comment line of RD-1024 excepted), `static/**`, `tests/e2e/**`, the rd759, rd293 and rd490 test files.
Partition checked by name, not by a program over diffs: shared paths only (a) `__tests__/settings-cost-form.test.js` between L3 and L4, (b) `package.json` and `scripts/verify-expected-counts.json` (the second regenerated by Tuesday at landing, never listed), (c) RD-1047 against L2 and L3 (hence last). New test files per key are additive.

### 1.5 EXCLUDED (To Do 375 = 68 actionable + 12 landed + 5 earlier exclusions + 290 carried; assigned 375, missing 0, extra 0, by program, `comm` over the dump; controls: every named key is a To Do key (`comm -13` printed 0); the 290 carried keys equal yesterday's 290 exactly (`diff` empty))
- **Landed on main, records only (12):** RD-455, RD-981 (PR 269), RD-1051 (PR 270) are NEW today; the nine of 11-27 stand: RD-893, RD-1009, RD-744, RD-745, RD-750, RD-759, RD-824, RD-1015 (part 1; parts 2 and 3 need a real spreadsheet and a byte-change choice), RD-1016. The board still reads To Do for all twelve; a records pass owns the move.
- **Earlier exclusions unchanged (5):** RD-728 (targets not on main), RD-810 (product owner ruled to leave the alert open), RD-353 and RD-580 (launcher outside the repo), RD-539 (harness lives in QA evidence).
- **Carried exclusions (290):** unchanged by key set and by Jira stamps: needs a ruling or word 38, dropped by Kam (RD-1035), diverged unmerged branch (RD-967), landed per the 11-25 sweep records only 22, Roles UI chain 30, not agent work 61, operations and gate-finding residue read by title only 132, needs-decision RD-368, brand palette residue 10, CodeQL baseline RD-806. Full key lists: section 6 of the 11-26 file. Re-read today: none beyond the stamp comparison.
- **Statuses that are not work:** Testing 331, Release Ready 199, In Progress 8 (RD-49, 81, 427, 431, 432, 450, 643, 662, not re-read), Put on Hold 7, Declined 2.
- **Not lane work (agent work held by one writer):** the NexusAI records pass R346 (kit B2203, covers PRs 267 to 270; stamp owed, Tuesday's, after a re-read of NexusAI main `e98b6fd9`); it holds the Jira write, `CLARIFICATIONS.md` and `HISTORY.md` alone. It must now also record RD-455, RD-981 and RD-1051 as landed.

---

## 2. MPS Commercial Calculator (Jira MPSCALC, repo `datasecau/MPS-Commercial-Calculator`)
- Open **165**, all Backlog (board_count.sh `TOTAL=165`, dump 165). Main `c295071b` (#230, 2026-11-25T23:30Z), `compare c295071b...main` identical, open pull requests 0.
- Key set, status, label and summary text identical to 11-27 (`comm`, `join`, `diff`: all empty; control: the RD dump diff over the same programs printed the six new RD rows). Newest `updated` stamp anywhere in the project: 2026-11-26 (the five landed keys' records notes).
- **Actionable now: 0.** MPSCALC-233, 316, 120, 135, 297 landed (#229, #230) and still stay open for the product owner's or the coordinator's reading (not agent-buildable: words and rulings; 233 derived-clone reference rule, 316 the two sibling messages' sentence, 120 which contract changes the version rule covers, 135 whether a skip counts as green, 297 whether a hosted phone-width run is required). MPSCALC-272 stays held (card `datasec-mps-mpscalc272-tiles-1124`, until MPSCALC-315's figures exist; stamp 2026-10-20). Notes of 11-28 and 11-29 name no MPSCALC key.
- **EXCLUDED 165** = the 5 above + 160 carried classes (epics 15, spec-seed umbrellas 42, question-for-kam 10, needs-ruling 10, later phase 5, held by Kam 1, owner approval of exact words 18, lane-v words or client data 28, built and open records reading only 22, hosted/deploy/secret/device/external 7, blocked 2) as listed in the 11-26 file section 3 and re-confirmed by unchanged stamps only.
- **Lanes: none.** UNMEASURED: the 160 carried keys' reasons beyond stamps; local price-book counts; the unlocated runbook (MPSCALC-223).

## 3. Security Composer (Jira PCOMP, repo `datasecau/Datasec-Security-Composer`)
- Open **74**, all Backlog (`TOTAL=74`, dump 74). Main `3222c898` (#134), `compare` identical, open pull requests 0. Newest `updated` stamp 2026-11-23.
- Key set, labels, summaries identical to 11-27. No Composer key in the 11-28/11-29 notes.
- **Actionable now: 0.** EXCLUDED 74 = epics 4, held label 19, needs-kam 2, needs ruling or words 6, held by comment or Tuesday 2, reviewer-round hold / content release / L1-L9 chain 22, device / SM tool / deploy / VM / environment / ops / guide 15, built records only 4 (sum 74, as 11-27, unchanged by stamps). **Kam's hold stands:** no deploy of a changed content release without his own card; any ticket whose only end is a deploy or whose work changes the content release (the L1-L9 chain, PCOMP-8 example rebuild, customer words) is EXCLUDED on it; none reopened. `CONTENT_HASH` files not re-read today (UNMEASURED; #134 names no content path).
- **Lanes: none.**

---

## 4. WAITING-ON-KAM (each with its question and the card that carries it; card states were NOT re-read today except where stated, ids are from the 11-27 reads and today's notes)

| id | question | card |
|---|---|---|
| W1 NexusAI RD-1041 | which roles may read which fields of `/api/setup/status` | no card yet (the 11-25 card `datasec-nexusai-datasources-all-roles-fields-1125`, ruled a, covers the data-sources route; whether it covers this one is Tuesday's reading) |
| W2 NexusAI RD-1042 | text-or-test choice | no card yet |
| W3 NexusAI RD-1015 parts (2) and (3) | may CSV bytes change for a leading space or look-alike before an equals sign and for a negative amount with a currency sign (needs a real spreadsheet) | no card yet |
| W4 NexusAI demo deploy | any deploy of the merged work | `nexusai-demo-deploy-c224-1123` ruled a (hold stands); `datasec-nexusai-demo-env-reviewer-1127` ruled a and **delivered 18:20 today** (environment `demo`, reviewer gate; nothing deployed) |
| W5 MPS words pack for the v13.4.1 lanes (28 lane-v tickets) | new customer and staff words, client data, approval values | no card found (the pickup of 11-19 lists it as not yet posted) |
| W6 MPS MPSCALC-233, 316, 120, 135, 297 | the five readings in section 2 | no card found for any of the five |
| W7 MPS MPSCALC-272 | review summary tiles | `datasec-mps-mpscalc272-tiles-1124` ruled a (hold until MPSCALC-315's figures exist) |
| W8 Composer: has the reviewer's current round ended (30 tickets wait on that answer) | release of the held content-release chain and the Guided hold | `composer-review-round-ended-1120` WITHDRAWN (11-27 read); no live card found; `composer-pr85-land-held-deploys-1120` ruled a (deploys of a changed content release stay refused) |
| W9 Composer PCOMP-46, 94, 123, 128, 129, 11, 36, 65 | confirmations, words, one measurement left as the owner's choice | no card found |
| W10 NexusAI lock: when `slots-jest` may be set to 3 | the ticket (RD-1052) already says "then three, with the measurement repeated once" once RD-1053 is done; a machine-wide change to how many jest runs share the Mac Studio | no card; Tuesday's call under the load rule (default: proceed when RD-1053 to RD-1056 are in, measured load stays under the LOAD_MAX 24 the 11-29 notes cite) |

## 5. Questions for Tuesday (each with a default)
1. **Lock first or build first?** One jest holder today. Default: start L1 (RD-1053, RD-1054, RD-1055, RD-1056 as one kit, then RD-1052) and, while it runs, draft and stamp L2's first kit (RD-1010 and RD-1050) so a build seat can take the lock the minute it frees; do not start two build seats on one holder.
2. **Which build seat takes the single lock first** if L1 is not stamped yet? Default: L2 (RD-1050, RD-1048, RD-1049 as one small security batch, then RD-1010), then L3 (RD-1038, then RD-1014 kit 2), then L4 starting RD-1046; RD-1047 last.
3. **R346 records pass.** Default: stamp it after one re-read of main `e98b6fd9`, as a single-writer seat beside the lock (no jest), with RD-455, RD-981, RD-1051 added to its landed list.
4. **MPS and Composer have no lane for a second sweep in a row.** Default: no further sweep of either until a ruling card lands, a new ticket opens, or main moves.
5. **Where do the lock wrappers live (RD-1054's other half)?** Unmeasured here. Default: the lock-side seat reports which kit text sets `NEXUSAI_WORKTREE_SLOT`; Tuesday edits the kit text, never a project file.

## 6. Method, UNMEASURED and disclosures
- Instruments: `board_count.sh` via the 11-27 `count.sh`; `jq.py` (the 11-27 read-only copy, GET only, credentials read in process from each project's `.env`, never printed) for dumps and issue reads (RD-1051 to RD-1056, RD-1047, RD-1010 opening); `gh api -X GET` under each project's own `GH_CONFIG_DIR` for commits, compare, pulls, git trees; `shasum`, `ls`, `ps` for the lock state; `/usr/bin/grep`, `awk`, python, `comm`, `join`, `diff` over the dumps. Controls named inline.
- UNMEASURED: whether any `wip/*` or `records/*` NexusAI branch carries unmerged work; the 132 operations residue, 10 brand and 1 CodeQL keys beyond title and label; files of carried L3 and L4 keys beyond ticket text and path existence (no code was read for them today; line numbers are the tickets' own); the `CONTENT_HASH` files; whether a browser and a jest holder may share the machine; the wrapper files for RD-1054; which 4xx RD-416 part (3) wants; whether any decision-shaped ticket has a prior card (`decision_queue.sh prior` was NOT run today: no ticket in the 68 is new decision-shaped; the five lock tickets are tooling the install seat created itself); card states of W1 to W9 (not re-read).
- Writes: this file and the scratch folder only. No Jira, GitHub, card, mail, az, ssh, docker, hosted-host, test or build action; no `cd` (one Bash call was refused by the hook for containing a `cd` and was re-issued without it, nothing ran); nothing deleted. Credentials sourced in subshells, never printed. No agent was commissioned.
- READ-WHOLE-BY-TUESDAY: ____
