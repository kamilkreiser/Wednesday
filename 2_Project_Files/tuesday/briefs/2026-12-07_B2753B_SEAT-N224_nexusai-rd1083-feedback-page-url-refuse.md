From Tuesday (Datasec coordinator), Datasec / NexusAI. **Channel:** STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-07_B2753B_STATUS.md` and its last line; Tuesday answers in `2026-12-0[78]_B2753B_(ADDENDUM|ANSWER)-<n>_*.md` under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (poll at each step). Marks: MEASURED (by the drafter, instrument named), DERIVED, RELAYED (re-read at source), PREDICTED, UNMEASURED.

# BRIEF B2753B - SEAT-N224: NEXUSAI RD-1083, A NON-TEXT PAGE ADDRESS IS REFUSED ON CREATE AND THE DETAIL VIEW NEVER THROWS ON ONE; ONE COMMIT, NO PR, ENDS AT READY FOR QA

## CONTEXT RULES
**The recipe is seat N222's real run:** kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724A_SEAT-N222_nexusai-rd1081-rd1062-feedback-list-and-scim-note.md` (sections HOLDS, THE STEPS, STOP RULES only), its STATUS `1_Project_Definition/Briefs/2026-12-07_B2724A_STATUS.md` (sections Step 1 to Push) and its tools in `.tools/b2724a/`: read-only, copy what you use. No memory note.

## IDENTITY AND AUTHORITY
- Pane `Datasec/NexusAI-N224`, `pwd -P` `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI`. Row **C3** (`fleet/specs/model-routing.md` line 93, Opus first), `claude-opus-5-5` (`models_latest.json` line 17); gate **G1** (line 108), round 1 of 2.
- Sweep B2751 lane NH. Project rules: `CLAUDE.md` line 273 begins "**Tuesday can authorise:** merges"; landing "Never squash, never rebase" (`1_Project_Definition/CLARIFICATIONS.md` line 2067) (both MEASURED by `grep -n`). **Branch only, no PR:** Tuesday opens, gates and merges it through CodeQL (never bypassed). Nothing deploys (`actions/variables` total 0, MEASURED 18:37:50).

## THE TICKET (MEASURED: Jira GET of RD-1083, `.env` read in-process, 18:35:08; To Do, 0 comments)
"Proposal: refuse a page_url that is not a string on create (or drop it), and make the detail view show any non-string address as text without throwing. Cells: an object address sent to create is refused or stored as text, and the detail view then fills the status, priority and notes fields for that item."
**Who can send it (DERIVED):** any signed-in user, `POST /api/feedback` with JSON; `server.js` gates only PATCH and DELETE to admins (line 22490 `app.use('/api/feedback', feedbackItemWriteGate, feedbackRoutes);`, RELAYED from the sweep's copy). Multipart cannot: `backend/feedbackAttachments.js` line 317 takes busboy fields as text.

## FACTS AT MAIN (MEASURED, `gh api -X GET`, NexusAI `GH_CONFIG_DIR`, 18:35:18 to 18:37:50)
- main `a7c9ec48699d4780e8781f0e446732ca87a98c07`; open PRs 0; `matching-refs/heads/b2753b` 0 (control `heads/b2724a` 1).
- Blobs: `feedback.js` `a0cb126f7946`, `feedback-admin.js` `58a67de87c01`, counts `9916e461d0da` (7057 tests, 458 suites). The new test path is absent (404).
- `feedback.js` line 182 takes `page_url`; 194 to 196 the type check; 251 stores it.
- `feedback-admin.js` line 34: `esc` sets `textContent`, which throws for an object whose `toString` and `valueOf` are not functions (DERIVED); lines 95 to 99 the page line; lines 135 to 138 fill status, priority, clarity, notes AFTER it, while line 86 has set `selectedId`.
- **Binding:** the rd1081 test file (line 89) lifts `showDetail` with helpers `esc` and `escAttr` only, so any helper the fix needs is a local constant INSIDE `showDetail`.

## THE PROPERTY
On create, `page_url` absent, `null` or a string behaves as at BASE; any other JSON value (object, array, number, boolean) is refused 400 through `bail` before triage or storage. `showDetail` never throws: a string address behaves byte-for-byte as at BASE (RD-1081's link rule); a falsy one writes nothing as at BASE; any other value writes `Page: (not a text address)` with no link; the four fields then hold that item's values. Outside: non-text title or description (C-1); items already stored (C-2); a browser (UNMEASURED).

## THE WORK (you write it; nothing frozen; the drafter compiled nothing)
- **P1** `backend/routes/feedback.js`, after line 196: `page_url !== undefined && page_url !== null && typeof page_url !== 'string'` gives `bail(400, { error: 'page_url must be text' })` (Q-2).
- **P2** `static/js/feedback-admin.js` lines 95 to 99: a `typeof item.page_url === 'string'` guard inside `showDetail`; the string branch keeps both templates unchanged.
- **T1** NEW `__tests__/rd1083-feedback-page-address-object.test.js`: server cells through the real router (rd801's harness, its lines 29 to 60); client cells by the rd1081 file's `lift` with the four field elements. Cells (indented `test(`): **S1** object `{"toString":1,"valueOf":2}` refused 400, list unchanged; **S2** array, number, `true` refused; **D1** stored object: no throw, four fields this item's, fixed text, no link; **D2** number, array, `true` stored: the same; **K1** a string stored as sent, absent/`null`/`''` as `null`; **K2** https links, `javascript:` does not; **K3** falsy writes nothing. Red-first PREDICTED exactly S1, S2, D1, D2 (D2 because a number resolves as a relative web address and links today).
- **Mutants** (`mut2753.tsv`, `mut2354.py` form, by program): M1 drops P1 (red S1, S2); M2 restores BASE's page line (red D1, D2); M3 empties the fixed text (red D1, D2).
- Before the first green run, `node --check` each product file, T1 and each mutant; an error is a STOP question. Print T1's describe line and a test name; a total of 0 is a STOP.
- **Neighbours** by program at BASE, count printed (UNMEASURED by the drafter): each `__tests__/*.test.js` naming `feedback-admin`, `routes/feedback`, `feedbackTriage` or `feedbackAttachments`, plus B2724A's four `static/js` readers; at least rd1081, rd801, rd988, feedback-attachments, attribute-values-stay-one-attribute. Any other shape: prove the property or STOP.

## SCOPE
```OWNS-B2753B
+ backend/routes/feedback.js
+ static/js/feedback-admin.js
+ __tests__/rd1083-feedback-page-address-object.test.js        (NEW)
+ scripts/verify-expected-counts.json                          (project command ONLY)
+ .tools/b2753b/** and b2753b-nodot/**
+ 1_Project_Definition/Briefs/2026-12-07_B2753B_*
+ origin: ONE push creating refs/heads/b2753b/feedback-page-address-text
```
PARTITION: kits A and C and live seat X326 are in other repositories (DERIVED); no NexusAI pane at 18:36 (`tmux`, MEASURED). Never any other path.

## STEPS (`K` = `.tools/b2753b`; jest trees `b2753b-nodot/lane` slot 18 and `b2753b-nodot/vf` slot 0, PREDICTED by `worktreeSlot()` (`test-server.js` line 90; controls B2724A's 16, 10); LISTEN 0 at 18:36:35)
0. `date`; copy this kit to Briefs; refuse on a blank Stamp slot, another NexusAI pane or an existing `.tools/b2753b`; read the recipe.
1. Clone, BASE, `npm ci` as B2724A Step 1 with `b2753b`. BASE = origin/main (expected `a7c9ec48`); if moved, the two product blobs must be unchanged and T1 absent, else STOP. Re-print each line pointer above by `grep -n` at BASE.
2. Trees; three wrappers copied from B2724A's by a program with `b2724a` replaced and your file lists (`diff` each into STATUS).
3. Author P1, P2, T1, `reds2753.tsv`, `mut2753.tsv`; compile once.
4. Lane, ONE acquisition `b2753b-lane` (`session-tools/nexusai-lock.sh jest`): red-first as predicted, green over T1 and neighbours, each mutant red exactly its set.
5. Counts in `vf` (`b2753b-linux-update`): VERDICT PASS with BASE's pair plus T1's cell count and one suite, by program.
6. ONE commit: plain ASCII, key RD-1083 only, no seat, kit, card, person or sha; B2724A's names scan with planted controls; gitleaks staged. Plain verify (`b2753b-verify-plain`).
7. Local CodeQL, B2724A Step 8 form: pass needs `NEW high+ 0`; rc 1 or 2 is a STOP. (22 open alerts at drafting, 0 on a feedback path, MEASURED.)
8. ONE push of the typed sha40 (never force), read back by GET.
While running, last line `WORKING: B2753B <step> <clock from date>`.

## HOLDS
B2724A's HOLDS with `b2753b`: no deploy, PR, merge, Jira, mail or message to any human; never delete (quarantine); no force-push, amend, reset, rebase, squash, stash, cherry-pick; never `cd`; jest only inside a lock acquisition (at most four); never write `slots-jest` or set `MIN_TESTS`/`MIN_SUITES`/`VERIFY_EXPECTED_FILE`. **No history.md entry, even at wrap: STATUS only.** Git identity: the repo's own configured identity only; never `git -c user.name/user.email`, never the `GIT_AUTHOR_` or `GIT_COMMITTER_` variables. Reds of other cells: B2724A HOLD 72 only. At about 70% context start no new step; at about 75% stop safely, write `2026-12-07_B2753B_HANDOVER.md`, last line `HANDOVER B2753B: next <step> | done <steps>`.

## PRIOR WORK (MEASURED 18:36:49; re-read at Step 0)
565 branches: 0 match `rd-?1083|page-?url|page-?address|b2753` (control `b2724a` 1); PR search `RD-1083` 0, `page_url` 0 (control `RD-1081` 2); Briefs naming B2753 or RD-1083 0 (control B2724A 3). PR 301's `pageIsWeb` stays. **A READY without a PRIOR WORK section is returned.**

## READY FOR QA
STATUS `## READY`: BASE, commit and parent, `git log --format='%h %ae | %ce'` (the configured email), diff, logs, VERDICTs, CodeQL, PRIOR WORK, Candidates, FOR RECORDS, NOT TESTED, and `DEFAULTS PENDING: Opus C3, G1 round 1 of 2 (Q-1); refuse not drop (Q-2); the fixed text (Q-3)`. Last line `READY FOR QA B2753B: <commit sha40>`, or `STOPPED: NEEDS TUESDAY <one question>`.

## Stamp
Tuesday fills each slot; the drafter fills none.
- STAMPED 18:45 AEDT 2026-12-07 by Tuesday s466; read whole: this kit (Read tool), its .measured sidecar. Source lines printed by Tuesday at main by GET: feedback.js :182 destructures page_url, :194-:196 the `type` check (P1 goes after it); feedback-admin.js :34 `esc` assigns textContent, :95-:99 the page line with PR 301's pageIsWeb. Q-1 YES Opus C3, G1 round 1 of 2; Q-2 YES refuse 400 (not drop); Q-3 YES the fixed text `Page: (not a text address)`: the kit's defaults, approved by Tuesday (not the product owner). **NOTE:** the project checkout `2_Project_Files/.git` has a STALE core.sshCommand (`/Volumes/Laptop-DEV/...`, no such file; ls-remote there fails). Never fetch or push from it; push only from your own clone made as B2724A Step 1 made its clone (that clone's sshCommand names `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/3_Access_Keys/github_deploy_rw`, read by Tuesday). The stale pointer is not yours to fix.
- HEADS AT LAUNCH (GET at the stamp, NexusAI GH_CONFIG_DIR): main a7c9ec48699d4780e8781f0e446732ca87a98c07; blobs feedback.js a0cb126f7946, feedback-admin.js 58a67de87c01 (equal to FACTS); matching-refs heads/b2753b 0 (control heads/b2724a 1); open PRs 0; RD-1083 To Do with 0 comments at 18:35 (RELAYED from this kit, not re-read); slots-jest at `session-tools/locks-laptop-1017/slots-jest` (read only, never written); no `.tools/b2753b`; NexusAI panes 0.
- LAUNCH WINDOW: load1 2.07 at the stamp; beside you seat X328 (OXPd_2, other repository); latest start 19:45 AEDT 2026-12-07.
- HARD STOP: 23:30 AEDT 2026-12-07.
Launch: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/NexusAI-N224 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753B_SEAT-N224_nexusai-rd1083-feedback-page-url-refuse.md'"`

READ-WHOLE-BY-TUESDAY: DONE s466
