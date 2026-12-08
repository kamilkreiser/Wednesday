From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2868A_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2868A_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 06:30 AEDT by drafter B2868 (read-only, no jest, no Jira read).

# BRIEF B2868A - SEAT-N233: NEXUSAI RD-1081, PATCH /api/feedback/:id REFUSES A STATUS, PRIORITY OR CLARITY THE LIST DOES NOT KNOW; ONE COMMIT, NO PR, ENDS AT READY

## CONTEXT RULES
**The recipe is seat N225's run (RD-1084, landed as PR 305):** STATUS `1_Project_Definition/Briefs/2026-12-08_B2784A_STATUS.md` and tools `.tools/b2784a/` (read-only; copy, `2784a` renamed `2868a` by program). Server cells as `__tests__/rd1083-feedback-page-address-object.test.js` (the real feedback router on a real server, `fakeStorage`, `listenOnReservedPort`). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N233`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`, input validation on an administrator write), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`), round 1 of 2. The project's CLAUDE.md names no model (MEASURED: 0 lines match opus or sonnet), so the routing table stands.
- Sweep SWEEP-0620 lane NX1; the product owner's standing order of 2026-10-24. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `1_Project_Definition/CLARIFICATIONS.md:2067` "Never squash, never rebase". **Branch only, no PR:** Tuesday opens, gates and lands through CodeQL (never bypassed).

## THE TICKET (RELAYED; the drafter did not read Jira)
C-366 (`CLARIFICATIONS.md:3449`): "the ticket's check on PATCH /api/feedback/:id is not built (that route stores status, priority and clarity_status as sent), so the list-side write is what landed". **Step 0 reads RD-1081's own acceptance text** with the project's own Jira read path (its token stays in-process, never printed); if the ticket asks for anything other than a refusal of a value outside the known sets on that route, or no read path answers: `STOPPED: NEEDS TUESDAY`.
**Who else can call this with a value they choose (DERIVED):** any caller the administrator gate admits on PATCH, and any script holding an administrator session; the list page writes these values into class names (RD-1081's list side), so a stored unknown value is what that fix had to defend.

## FACTS AT MAIN (MEASURED by GET at 06:31 to 06:40)
- main `5891b7e039b09b0d38c80f6bf27a3f716a3d551e`, open PRs 0, hosted Build log: `VERDICT: PASS — 7079/7079 tests passed across 461 suites`. Blobs: `backend/routes/feedback.js` `c63001ef2d0c`, rd988 test `773f3c471d46`, rd801 test `e7a602e7e9ea`.
- `feedback.js:345` `router.patch('/:id', express.json(), async (req, res) => {`; `:349` the destructure; `:360` `if (status) {`, `:366` `if (priority) item.priority = priority;`, `:368` `if (clarity_status) item.clarity_status = clarity_status;`; `:370` `saveFeedbackItems`. The RD-1083 refusal form: `:199` `return bail(400, { error: 'page_url must be text' });`.
- **The known sets (CORRECTION to the sweep: clarity holds THREE values):** status `open`, `in_progress`, `done`, `dismissed` (`feedback.js:61`; `static/feedback-admin.html:91`-`:94`); priority `low`, `normal`, `high`, `critical` (`:85`; html `:100`-`:103`); clarity `pending`, `needs_info`, `clear` (html `:109`-`:111`; `static/js/feedback-admin.js:32`). The admin page's Save sends all four fields every time and sends `pending` for an item with no clarity (`feedback-admin.js:142`, `:164`-`:168`); triage writes only `clear` or `needs_info` (`backend/feedbackTriage.js:19`).
- **Census of committed cells that PATCH a value (frame: the 7 files under `__tests__/` holding both the upper-case word PATCH and `api/feedback`, each PATCH line read):** two turn red under this change (PREDICTED-MINIMUM; Step 5's whole verify is the measurement):
  - `rd988-feedback-triage-admin-only.test.js:129` sets clarity `rd988-marker` (asserted `:205`, `:206`, `:210`);
  - `rd801-feedback-log-injection.test.js:75` cell `:363 a status carrying CR/LF ...` expects 200 (`:79`) and `status=open[Feedback]` in the log (`:83`).
  - The others send `{}` (rd958 x2, rd966) or are refused by the gate before the router (rd990, rd1012): unchanged.
- Source readers of `feedback.js` that a new helper could move: `rd978-handler-span-scan.test.js:89` and `scripts/role-capability-inventory.js:673` (route count 9 for this file in `docs/role-capabilities.json`). The change adds no `router.<verb>(` registration; neither file is touched.

## THE PROPERTY
A PATCH whose `status`, `priority` or `clarity_status` is a value that would be stored (truthy) and is not a string of its set answers 400 `{ error: '<field> must be one of <the set, comma-separated>' }` (Q-2), BEFORE the store is read, and stores nothing (all four fields untouched, even a valid one beside it). Every value of each set, and an absent or falsy field, behave exactly as at BASE (the admin page's Save keeps working). An own-property lookup is never used (a value such as `constructor` is refused).

## THE WORK (you write it; nothing frozen)
- **P1** `backend/routes/feedback.js`, the PATCH block (`:344`-`:378`) only, plus at most one helper and three const sets directly above `:344`. Plain ASCII in every added line.
- **T1** NEW `__tests__/rd1081-feedback-patch-values.test.js` (the rd1083 harness): **V1** each field x {unknown word, `constructor`, a number, an object, `true`}: 400 naming the field, item unchanged; **V2** a valid status with an unknown priority: 400, status unchanged; **K1** CONTROL every value of every set: 200 and stored; **K2** CONTROL the admin page's body (all four fields, clarity `pending`): 200; **K3** CONTROL absent and empty-string fields: 200, unchanged as at BASE.
- **E1** `rd988-...test.js` lines `:127`-`:129`, `:206`, `:210` only: the marker becomes `pending` (a known value triage never writes, FACT 3); the comment says so. **E2** `rd801-...test.js` the `:363` cell (`:75`-`:85`) only: it becomes a CONTROL that the forged status is refused 400 before the log line (no `Updated item` line), in the form of that file's `:474` cell. No other line of either file.
- **Mutants** (`mut2868a.tsv`, in the lane only, never committed): MA1 drop the priority check (red V1 priority rows, V2); MA2 check clarity against `needs_info`/`clear` only (red K1 `pending`, K2); MA3 run the checks after the store write (red V2); MA4 accept any string (red V1 word rows). Red-first at BASE: T1's V rows red, K rows green (PREDICTED).
- Before the first green run: `node --check` on every changed file and each mutant's text; print T1's describe line and one test name; a selector total of 0 is a STOP. The drafter ran and compiled nothing.

## SCOPE
```OWNS-B2868A
M backend/routes/feedback.js                                 (PATCH block :344-:378 and one helper above it)
A __tests__/rd1081-feedback-patch-values.test.js             (NEW)
M __tests__/rd988-feedback-triage-admin-only.test.js         (E1 lines only)
M __tests__/rd801-feedback-log-injection.test.js             (E2 cell only)
M scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2868a/** and b2868a-nodot/**, 1_Project_Definition/Briefs/2026-12-09_B2868A_*
+ origin: ONE push creating refs/heads/b2868a/rd1081-patch-values
```
Not owned: `backend/server.js`, `static/**`, `docs/role-capabilities.json`, every `__tests__/helpers/` file. PARTITION (drafter's `partition2868.py`, planted control FIRED): no live or queued kit owns these paths; the counts file is shared with N229, N230, N231 and lane B2868B (one at a time).

## STEPS (`K` = `.tools/b2868a`)
0. `date`; copy this kit to Briefs (`cp -n`, `cmp`); REFUSE AT ONCE: a run of four underscores in your copy; another NexusAI pane; `.tools/b2868a` exists; `heads/b2868a` by GET not 0 (control `heads/b2853d` 1). Read RD-1081 (THE TICKET).
1. Clone, BASE, `npm ci` as the recipe's Step 1 (node v24.22.2 from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin` first on PATH; print `node --version`). BASE = origin/main by GET; if it moved: the three blobs above unchanged and T1 absent, else STOP. Re-print every pointer by `grep -n`.
2. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2868a-lane`): T1 red-first at BASE as predicted; P1, E1, E2; T1 green; T1 plus neighbours (rd801, rd988, rd1081, rd1083, rd1084, rd822, rd978, feedback-attachments, retention-feedback) green; each mutant red exactly its set.
3. Counts (`b2868a-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite (measure BASE's pair; never copy 7079/461).
4. CHECKS: changed paths exactly SCOPE's five (`git diff --name-status --no-renames BASE`, plant `README.md`: fires); added bytes above 126: 0 (removed lines may hold any byte); `rd988-marker` on 0 lines of the head (control: 3 at BASE).
5. Whole verify (`b2868a-verify-plain`): VERDICT PASS; any red outside SCOPE's files: STOP naming it.
6. ONE commit, key RD-1081 only, no seat, kit, card, person or sha; underscore-aware names scan of the commit text and every ADDED line (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_` fires; removed lines are exempt); gitleaks staged. Local CodeQL (`.tools/b2831a/cq/runcq.sh` copied by program): `NEW high+ 0`; rc 1 or 2 is a STOP.
7. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2868A <step> <clock from date>`.

## LOCK BUDGET
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs ONLY for a slip in your own cell (`## DEVIATIONS`). Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock): **this lane and B2868B (NX2) run one after the other, never side by side**, and each starts only on a main holding the previous NexusAI lane's merge (the counts file). No deploy, PR, merge, Jira write, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Loopback only, made-up names. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2868A_HANDOVER.md`, last line `HANDOVER B2868A: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 06:41)
571 branches by GET: 0 match `rd-?1081|patch-values|b2868` (control `b2853d` 1). PR titles (308, all states): RD-1081 only in #301 (the list side, landed); the PATCH check is in none. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (configured email), diff, the ticket's acceptance as read, red-first table, mutant table, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS (C-366's "not built" is now built; the created_by label of C-369 stays open), NOT TESTED (hosted), Q answers. Last line `READY B2868A-N233: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Level: default Opus C3, G1 round 1 of 2.
- Q-2 Refusal words: default `<field> must be one of <values>` (the RD-1083 form names the field; these are developer-facing API errors the page shows as `Update failed`).
- Q-3 Falsy values (`''`, `0`, `null`, `false`): default unchanged (ignored, as at BASE); alternative: refuse every present non-member.
- Q-4 E1/E2 (two neighbour files the sweep did not own): default yes, as scoped; else STOP the lane.
- Q-5 Sequence: default after N229, N230, N231 have landed, then this lane, then B2868B.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-5): ____
- HEADS AT LAUNCH (main, the three blobs, refs/heads/b2868a, open PRs, NexusAI panes): ____
- LAUNCH WINDOW (load1, seats beside you, latest start): ____
- HARD STOP (absolute AEDT): ____
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N233 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2868A_SEAT-N233_nexusai-rd1081-patch-refuses-unknown-values.md'"`

READ-WHOLE-BY-TUESDAY: ____
