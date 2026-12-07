From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-08_B2784A_STATUS.md` and its last line; Tuesday answers in `2026-12-08_B2784A_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (poll at each step). Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED, UNMEASURED. Drafted 2026-12-08 from 03:13 AEDT (commission B2784) read-only: no jest, no lock.

# BRIEF B2784A - SEAT-N225: NEXUSAI RD-1084, A NON-TEXT CREATED_BY IS REFUSED ON CREATE AND THE DETAIL VIEW NEVER THROWS ON ONE; ONE COMMIT, NO PR, ENDS AT READY FOR QA

## CONTEXT RULES
**The recipe is seat N224's run of the twin (RD-1083, landed as PR 303):** STATUS `1_Project_Definition/Briefs/2026-12-07_B2753B_STATUS.md` (Step 0 to Push, DEVIATIONS) and tools `.tools/b2753b/tools/` (read-only; copy what you use, `2753` renamed `2784` by program). No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N225`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md:93`), `claude-opus-5-5` (`models_latest.json:17`); gate **G1** (`:108`), round 1 of 2.
- Sweep B2781 lane NI. `CLAUDE.md:273` begins "**Tuesday can authorise:** merges"; landing C-190 (`1_Project_Definition/CLARIFICATIONS.md:2062`) item 2 (`:2067`): "Never squash, never rebase" (MERGE COMMIT: PR 303's `d4f74cd8` has two parents). **Branch only, no PR:** Tuesday opens, gates, merges through CodeQL (never bypassed).

## THE TICKET (MEASURED: Jira GET of RD-1084, 03:13:05; To Do, 0 comments)
"Proposal: refuse a created_by that is not a string on create (or store it as text) and show any non-string value as text in the detail view. Cells: an object created_by is refused or stored as text, and the detail view fills its fields."
**Who can send it (DERIVED):** any signed-in user by JSON `POST /api/feedback` (`backend/server.js:22490`); multipart fields are text (`backend/feedbackAttachments.js:317`).

## FACTS AT MAIN (MEASURED, GET, NexusAI `GH_CONFIG_DIR`, 03:13:11 to 03:18:20)
- main `d4f74cd89cb9d7cb52b47e0b37b7e4584201be8b`; open PRs 0; `matching-refs/heads/b2784` 0 (control `heads/b2753b` 1).
- Blobs: `feedback.js` `8628d3161a73`, `feedback-admin.js` `43ceda55f32b`, counts `0ea34755c6d5` (7064 tests, 459 suites). T1's path absent (tree `rd1084` 0; control `rd1083` 1).
- `feedback.js:182` destructures `created_by`; `:198`-`:200` RD-1083's refusal (P1 goes after `:200`); `:258` `created_by: created_by || 'anonymous',`.
- `feedback-admin.js:86` `selectedId = id;`; `:92` interpolates `item.created_by` (throws for `{"toString":1,"valueOf":2}`, leaving the previous item's four values: drafter's plain-node probe); `:138`-`:141` fill the four fields AFTER it.
- **`:92` holds 2 non-ASCII U+00B7**: a rewritten `:92` writes each as `·` (same runtime string), since the commit check refuses non-ASCII added lines.
- **Binding:** rd1081 (`:89`) and rd1083 (`:189`) lift `showDetail` with `esc` and `escAttr` only, so any helper is a local constant INSIDE `showDetail`.

## THE PROPERTY
Create: `created_by` absent, `null` or a string behaves as at BASE; any other JSON value (object, array, number, boolean, `0`, `false`) is refused 400 `created_by must be text` through `bail`, before triage or storage (Q-2). `showDetail` never throws: a string writes the meta line as at BASE; a falsy value writes `anonymous` as at BASE; any other value writes `(not a text name)` (Q-3); the four fields then hold that item's values. Outside: items already stored; other fields; a real browser (UNMEASURED).

## THE WORK (you write it; nothing frozen)
- **P1** `backend/routes/feedback.js` after `:200`: `created_by !== undefined && created_by !== null && typeof created_by !== 'string'` gives `bail(400, { error: 'created_by must be text' })`, with a `// RD-1084:` comment.
- **P2** `static/js/feedback-admin.js` in `showDetail`, before `:91`: a local constant for the name text; `:92` uses it.
- **T1** NEW `__tests__/rd1084-feedback-created-by-object.test.js`, the twin's form: `@jest-environment ./__tests__/helpers/rd395-jsdom-factory-env.js` (never `require('jsdom')`, twin D-1); **a fresh seed per boot** (twin D-2). Cells (indented `test(`): **S1** `{"toString":1,"valueOf":2}` and `{}` refused 400, list unchanged; **S2** array, number, `true`, `false`, `0` refused; **D1** stored `{"toString":1,"valueOf":2}` and `{}`: no throw, four fields this item's, meta holds `(not a text name)`; **D2** stored number, array, `true`: the same; **K1** CONTROL a string stored as sent, absent/`null`/`''` as `anonymous`; **K2** CONTROL a string name: meta equal to BASE's; **K3** CONTROL a falsy name: `anonymous`. Red-first PREDICTED exactly {S1, S2, D1, D2}.
- **Mutants** (`mut2784.tsv`, `mut2354.py` form): M1 drops P1 (red S1, S2); M2 restores BASE's `:92` (red D1, D2); M3 empties the fixed text (red D1, D2).
- Before the first green run, `node --check` each product file, T1 and each mutant (an error is a STOP question); print T1's describe line and one test name; a total of 0 is a STOP.
- **Neighbours** by program at BASE (the twin's two criteria and four `static/js` readers): at least rd1083, rd1081, rd801, rd988, retention-feedback; any other shape: prove the property or STOP.

## SCOPE
```OWNS-B2784A
+ backend/routes/feedback.js
+ static/js/feedback-admin.js
+ __tests__/rd1084-feedback-created-by-object.test.js        (NEW)
+ scripts/verify-expected-counts.json                        (project command ONLY)
+ .tools/b2784a/** and b2784a-nodot/**
+ 1_Project_Definition/Briefs/2026-12-08_B2784A_*
+ origin: ONE push creating refs/heads/b2784a/feedback-created-by-text
```
PARTITION: kit B2784B is in the MPS repository (disjoint by program, drafter report); live seat `Datasec/OXPd2-X339` (OXPd_2) is never touched; no NexusAI pane at 03:18 (`tmux`).

## STEPS (`K` = `.tools/b2784a`; trees `b2784a-nodot/lane` slot 18 and `b2784a-nodot/vf` slot 4, PREDICTED by `worktreeSlot()` (`__tests__/helpers/test-server.js:90`; controls b2753b 18, 0); LISTEN 0 on both bands at 03:17:50)
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or an existing `.tools/b2784a`; read the recipe.
1. Clone, BASE, `npm ci` as the twin's Step 1 (its node v24.22.2 first on PATH). BASE = origin/main (expected `d4f74cd8`); if moved, both product blobs unchanged and T1 absent, else STOP. Re-print each pointer by `grep -n` at BASE.
2. Trees; wrappers from the twin's by program (`diff` into STATUS).
3. Author P1, P2, T1, `reds2784.tsv`, `mut2784.tsv`; compile once.
4. Lane (`session-tools/nexusai-lock.sh jest`, tag `b2784a-lane`): red-first as predicted, green over T1 and neighbours, each mutant red exactly its set.
5. Counts in `vf` (`b2784a-linux-update`): VERDICT PASS, BASE's pair plus T1's cells and one suite, by program.
6. ONE commit: plain ASCII, key RD-1084 only, no seat, kit, card, person or sha; the twin's names scan, underscore-aware (`(?<![A-Za-z])<name>(?![a-z])`, control plants `_by_<name>_`); gitleaks staged. Plain verify (`b2784a-verify-plain`).
7. Local CodeQL as the twin's `## CodeQL` (`.tools/b2753b/cq/runcq.sh` copied by program): pass needs `NEW high+ 0`; rc 1 or 2 is a STOP.
8. ONE push of the typed sha40 (no force), read back by GET.
Last line while running: `WORKING: B2784A <step> <clock from date>`.

## LOCK BUDGET (the twin's answered STOP, carried: Tuesday's ruling of 2026-12-07, B2753B ANSWER-1, not the product owner's)
At most FIVE jest acquisitions: lane, linux-update, verify-plain, and up to two more lane runs ONLY to fix a slip in a cell you wrote, each: (1) test-only by `git diff --stat` before it (a product file changed is a STOP); (2) red-first exactly {S1, S2, D1, D2}, each mutant exactly its set; (3) recorded under `## DEVIATIONS` with every acquisition's name and clocks; (4) all else stands. Never a sixth: ask.

## HOLDS
No deploy, PR, merge, Jira, mail or message to any human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; never `cd`; jest only inside an acquisition; never write `slots-jest` or set `MIN_TESTS`/`MIN_SUITES`/`VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** The repo's own configured git identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_`/`GIT_COMMITTER_`. STATUS whole to a temp file, then `os.replace`. Reds of other cells: kit B2724A's HOLD 72 (its line 112) only. At about 70% context start no new step; at about 75% stop safely, write `2026-12-08_B2784A_HANDOVER.md`, last line `HANDOVER B2784A: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 03:13:18 to 03:13:22; re-read at Step 0)
567 branches: 0 match `rd-?1084|created-?by|b2784|n225` (control `b2753b` 1); PR search `RD-1084` 0, `created_by` 1 (PR 303, the twin) (control `RD-1083` 2); Briefs naming B2784 or RD-1084 0 (control B2753B 2). **A READY without a PRIOR WORK section is returned.**

## READY FOR QA
STATUS `## READY`: BASE, commit, parent, `git log --format='%h %ae | %ce'` (the configured email), diff, VERDICTs, CodeQL, PRIOR WORK, DEVIATIONS, Candidates, FOR RECORDS, NOT TESTED, Q answers used. Last line `READY FOR QA B2784A: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Questions (Tuesday answers at the stamp)
- Q-1 Level: default Opus C3, G1 round 1 of 2 (as the twin). Else Sonnet C2.
- Q-2 Refuse 400 (default, as the twin; `false`/`0`, stored as `anonymous` before, are then refused) or store as text.
- Q-3 Fixed text: default `(not a text name)`.

## Stamp
- STAMPED: 03:31 by Tuesday s478 (16-item checklist run in session: kit read whole by the Read tool; cited lines printed at main d4f74cd8 by GET: feedback.js :182 :198-:200 (:197 is the RD-1083 comment) :258; feedback-admin.js :86 :91 :92 (U+00B7 count 2 by python, :91 0) :138-:141; server.js:22490; feedbackAttachments.js:317; test-server.js:90 worktreeSlot; rd1081 test file is __tests__/rd1081-feedback-admin-text.test.js :89 and rd1083 is __tests__/rd1083-feedback-page-address-object.test.js :189, both lift showDetail with ['esc','escAttr']; CLAUDE.md:273; C-190 :2062 :2067 'Never squash, never rebase'. Blobs at main: feedback.js 8628d3161a73, feedback-admin.js 43ceda55f32b, verify-expected-counts.json 0ea34755c6d5, all = FACTS. Who decided: LOCK BUDGET is Tuesday's ruling (B2753B ANSWER-1), no product-owner ruling is claimed.) CORRECTION to FACTS 'open PRs 0' (item 16): ONE PR is open now, #304 records/b2764-history head 8fb0424a, HISTORY.md +4 -0 only; Tuesday merges it (merge commit) once its checks are green, so main WILL move during your run: that is the expected case of Step 1's moved-main rule (both product blobs unchanged and T1 absent: proceed, BASE = the new main), not a STOP.
- HEADS AT LAUNCH: NexusAI main d4f74cd89cb9d7cb52b47e0b37b7e4584201be8b (GET by Tuesday); open PR #304 (HISTORY.md only, see STAMPED). Lane ports: no listener in slot 18 or vf slot 4 bands at the stamp.
- Q-ANSWERS: Q-1 = default: Opus C3 (model-routing.md:93), claude-opus-5-5 (models_latest.json levels.opus), G1 round 1 of 2. Q-2 = default: refuse 400 'created_by must be text' (false and 0 are then refused, as the twin). Q-3 = default: '(not a text name)'. All three are Tuesday's rulings (the ticket's proposed defaults, approved by Tuesday), not the product owner's.
- LAUNCH WINDOW: now, through launch_when_cool.sh (load gate LOAD_MAX 24); jest lock queued if busy.
- HARD STOP: 07:31 AEDT 2026-12-08: at that clock stop safely and write the HANDOVER as HOLDS say.
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N225 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2784A_SEAT-N225_nexusai-rd1084-feedback-created-by-refuse.md'"`

READ-WHOLE-BY-TUESDAY: 03:31 by Tuesday s478, Read tool, 85 lines, 10238 B before the stamp.
