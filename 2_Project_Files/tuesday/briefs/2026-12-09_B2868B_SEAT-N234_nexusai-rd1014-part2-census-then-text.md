From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-09_B2868B_STATUS.md` and its last line; Tuesday answers in `2026-12-09_B2868B_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-09 from 06:30 AEDT by drafter B2868 (read-only, no jest, no Jira read).

# BRIEF B2868B - SEAT-N234: NEXUSAI RD-1014 PART 2, A CENSUS FIRST, THEN THE OUTSIDE VALUES IT FINDS ARE WRITTEN AS TEXT; ONE COMMIT, NO PR, ENDS AT READY (OR AT THE CENSUS)

## CONTEXT RULES
**Two gates in one kit.** Step 2 is a CENSUS (size S) and ends in a frozen list; the edit (Step 4) runs only when that list holds 1 to 30 sites. 0 sites: write the census as FOR RECORDS and end `STOPPED: NEEDS TUESDAY census 0 sites, RD-1014 may be closed by records`. Over 30: `STOPPED: NEEDS TUESDAY census <n> sites, split`. **Recipes:** seat N201's run (RD-1014 setup and settings, PR 281: STATUS `1_Project_Definition/Briefs/2026-11-30_B2354C_STATUS.md`, tools `.tools/b2354c/`) and seat N197's (PR 274, index.js: `2026-11-30_B2290_STATUS.md`, `.tools/b2290/`), read-only, copied and renamed `2868b` by program. Cells in the form of `__tests__/rd1014-page-values-are-text.test.js` (shipped functions lifted brace-balanced, run in jsdom; MARK adds no element, BREAKOUT adds no attribute, the value reads back exactly). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N234`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`, output escaping on a security surface), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`), round 1 of 2 on the output-escaping class. The project's CLAUDE.md names no model.
- Sweep SWEEP-0620 lane NX2; the product owner's standing order of 2026-10-24. `CLAUDE.md:273` "**Tuesday can authorise:** merges"; `CLARIFICATIONS.md:2067` "Never squash, never rebase". **Branch only, no PR.**

## THE TICKET (RELAYED; the drafter did not read Jira)
SWEEP-2240 quoting RD-1014: "scan file names, print-log user names and printer host names in data-arg (the review's census lists 165 sites in three scripts)". Landed under it already: #274 (34 writes in index.js, C-347), #281 (setup page and settings user list, C-353), #297 (data-arg host names, C-363), #299 (job table, C-368); split out and landed: RD-1070, RD-1071, RD-1064, RD-1065, RD-1080. C-353 (`CLARIFICATIONS.md:3401`) and C-354 (`:3407`) say RD-1014 stays open "for the rows of its own list this pass did not re-read". **Step 0 reads RD-1014's own text and comments** with the project's Jira read path (token in-process, never printed) and lists the rows its own list names; no read path: STOP. Who else can call this with a value they choose (DERIVED): any source of a printed file name, user name or host name (a print log, a scanner, a directory sync) writes text the page renders to an administrator.

## FACTS AT MAIN (MEASURED by GET at 06:31 to 06:45)
- main `5891b7e039b09b0d38c80f6bf27a3f716a3d551e`, open PRs 0, hosted Build `VERDICT: PASS — 7079/7079 tests passed across 461 suites`. Blobs: `static/js/index.js` `996c4e35ef4b` (9430 lines), `first-run-setup.js` `f3dc8c876e95`, `settings.js` `f54d846dc449`.
- Helpers: `index.js:113` `function escapeHtml(text) {`, `:143` `function escapeAttrValue(text) {`, `:6264` `function userNameWithInfo(userName, userClass) {`.
- **Chat region (RD-1008, C-310 `:3138`, PR 238), OUT:** functions from `addAIMessage` (`index.js:3184`) to the end of `askAIAssistantStreaming` (`:3352`, the next function `formatAIResponse` at `:3592`). The seat re-derives the bounds from PR 238's own hunks by GET and uses the wider of the two.
- **A coarse frame, NOT a census (drafter's `census_nx2.py`):** interpolations `${...}` not opening with an escape or number call, on lines holding a tag, outside the chat region: index.js 141, first-run-setup.js 119, settings.js 8 (268); a planted `<td>${...}</td>` line in a copy of settings.js FIRED (8 to 9). Most are numbers, ids, constants or values escaped earlier; the real set is unknown.
- Existing cells: `rd1014-page-values-are-text.test.js` (32 indented `test(`, column-1 count 0) and `rd1014-setup-and-settings-values-are-text.test.js` (16, column-1 0). Neighbours at least: rd778, rd861, rd1016, rd1026, rd1039 (2), rd1064-a, rd1065-a, rd1070, rd1071, rd1080, `attribute-values-stay-one-attribute`.

## THE CENSUS (Step 2; the property first)
**Property:** a SITE is one place in the three scripts, outside the chat region, where a value that came from outside the page (a server response, a stored setting, a file the administrator chose, a URL) reaches an HTML sink (`innerHTML`, `outerHTML`, `insertAdjacentHTML`, a template string or concatenation later given to one) as element content without the file's `escapeHtml`, or inside an attribute without `escapeAttrValue` (or the file's own attribute form). At least these classes: raw `${x}` content, `escapeHtml` inside a double-quoted attribute, a value inside `data-arg`. Any other shape: prove it meets the property or leave it out, saying why.
- Instrument: a program of yours over the three files at BASE that lists every candidate (`file:line`, expression, sink), then each candidate read and classified SITE / NUMBER / CONSTANT / ESCAPED-EARLIER / INTERNAL, with its reason. **Positive control:** plant one raw outside value in a scratch copy of each file: each must be listed as a SITE. A census of 0 is a suspect until the controls fire.
- Freeze the list in STATUS (`## CENSUS`, one row per site) before any edit; RD-1015's CSV writers and `feedback-admin.js` are outside it.

## THE WORK (only with 1 to 30 sites)
- **P1** each SITE through the file's own helper (content `escapeHtml`, attribute `escapeAttrValue`; settings.js and first-run-setup.js use their own `escapeHtml` (`settings.js:2430`, `first-run-setup.js:2946`, whose `:2951` writes the double quote as an entity, so it serves attributes too, as RD-1039's record notes)). No new helper unless a file has none; ordinary text reads exactly as before.
- **T1** NEW `__tests__/rd1014-part2-outside-values-as-text.test.js`: one S cell per site (MARK adds no element, BREAKOUT adds no attribute, exact read-back) and one K cell per touched function (ordinary text unchanged).
- **Mutants:** revert each site's escape one at a time (red exactly that site's S cell). Red-first at BASE: every S red, every K green (PREDICTED).
- `node --check` each changed file and mutant; print T1's describe line and one test name; a selector total of 0 is a STOP. The drafter ran nothing.

## SCOPE
```OWNS-B2868B
M static/js/index.js, static/js/first-run-setup.js, static/js/settings.js   (the census's sites only)
A __tests__/rd1014-part2-outside-values-as-text.test.js                     (NEW)
M scripts/verify-expected-counts.json                                       (project command ONLY)
+ .tools/b2868b/** and b2868b-nodot/**, 1_Project_Definition/Briefs/2026-12-09_B2868B_*
+ origin: ONE push creating refs/heads/b2868b/rd1014-part2-outside-values
```
Not owned: the chat region, every existing test file (a needed change there is a STOP naming the line), `feedback-admin.js`, `backend/**`. PARTITION (drafter's `partition2868.py`, planted control FIRED): no live or queued kit owns these files; the counts file is shared with N229, N230, N231 and B2868A (one at a time). RD-1015 waits for this lane.

## STEPS (`K` = `.tools/b2868b`)
0. `date`; copy this kit to Briefs (`cp -n`, `cmp`); REFUSE AT ONCE: four underscores in a row in your copy; another NexusAI pane; `.tools/b2868b` exists; `heads/b2868b` by GET not 0 (control `heads/b2853d` 1). Read RD-1014.
1. Clone, BASE, `npm ci` as the recipe (node v24.22.2 from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin` first on PATH; print `node --version`). BASE = origin/main by GET; moved: the three blobs unchanged and T1 absent, else STOP. Re-print every pointer by `grep -n`.
2. THE CENSUS (no lock; reads only). Gate as CONTEXT RULES.
3. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2868b-lane`): T1 red-first at BASE; P1; T1 green; T1 plus every neighbour green; each mutant red exactly its cell.
4. Counts (`b2868b-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite (measure BASE's pair).
5. CHECKS: changed paths exactly SCOPE's (`git diff --name-status --no-renames BASE`, plant `README.md`: fires); added bytes above 126 beyond those of the lines each hunk removes: 0, counted per hunk over `git diff -U0` (EXEMPTION: a site line may already hold non-ASCII text, an emoji or a dash, and the fix must keep it; the drafter counted 15 such candidate lines in index.js, 2 in first-run-setup.js, 0 in settings.js); no hunk inside the chat region (by program on the bounds of Step 1).
6. Whole verify (`b2868b-verify-plain`): VERDICT PASS.
7. ONE commit, key RD-1014 only, no seat, kit, card, person or sha; underscore-aware names scan of the commit text and every ADDED line (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_` fires; removed lines exempt); gitleaks staged; local CodeQL (`.tools/b2831a/cq/runcq.sh` copied): `NEW high+ 0`.
8. ONE push of the typed sha40 (no force), read back by GET. While running, last line `WORKING: B2868B <step> <clock from date>`.

## LOCK BUDGET
At most FIVE jest acquisitions: lane, linux-update, verify-plain, plus two lane re-runs for a slip in your own cell only. Never a sixth: ask.

## HOLDS
ONE NexusAI seat at a time (jest lock): **this lane and B2868A (NX1) run one after the other, never side by side**; start only on a main holding the previous NexusAI lane's merge. No deploy, PR, merge, Jira write, mail or message to a human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; no `cd`; jest only inside an acquisition; never touch `slots-jest`, `MIN_TESTS`, `MIN_SUITES`, `VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_`/`GIT_COMMITTER_`). STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At ~70% context start no new step; at ~75% stop safely and write `2026-12-09_B2868B_HANDOVER.md`, last line `HANDOVER B2868B: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 06:41)
571 branches by GET: `rd-?1014|outside-values|b2868` matches 3, all landed lanes (`b2290/l3-rd1014-kit2` #274, `b2354c/l3-rd1014-kit3`, `b2374d/l3-rd1014-kit3-on-main` #281); control `b2853d` 1. No RD-1014 kit drafted as B2831B exists. A READY without PRIOR WORK is returned.

## READY
STATUS `## READY`: BASE, the CENSUS table, commit, parent, `git log --format='%h %ae | %ce'`, diff, red-first and mutant tables, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, FOR RECORDS (which of RD-1014's own rows are now met, which stay open), NOT TESTED, Q answers. Last line `READY B2868B-N234: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions
- Q-1 Level: default Opus C3, G1 round 1 of 2.
- Q-2 Edit bound: default 1 to 30 sites; over 30 a STOP to split.
- Q-3 Census 0: default STOP with the census for records (no commit).
- Q-4 Chat bounds: default the wider of PR 238's hunks and `:3184`-`:3591`.
- Q-5 Sequence: default after B2868A has landed.

## Stamp
- STAMP (Tuesday, time, what Tuesday read, Q-ANSWERS Q-1 to Q-5): ____
- HEADS AT LAUNCH (main, the three blobs, refs/heads/b2868b, open PRs, NexusAI panes): ____
- LAUNCH WINDOW (load1, seats beside you, latest start): ____
- HARD STOP (absolute AEDT): ____
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N234 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2868B_SEAT-N234_nexusai-rd1014-part2-census-then-text.md'"`

READ-WHOLE-BY-TUESDAY: ____
