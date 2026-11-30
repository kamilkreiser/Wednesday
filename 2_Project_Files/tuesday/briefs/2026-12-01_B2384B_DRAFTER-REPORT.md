STARTABLE: YES

# B2384B DRAFTER REPORT: lane L1 (seat N204), RD-1063, RD-1067, RD-1068, RD-1061

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2384B_SEAT-N204_nexusai-l1-rd1063-1067-1068-1061.md` (206 lines, sha256 prefix `0f0c8d1c36b43373` at 05:24:40, 0 non-ASCII bytes, 5 four-underscore lines). Sidecar `.measured` beside it: `stamp_check.py <kit>` exit 0, 167 of 167 claims filled. Drafter: one in-session Opus drafter, read-only. First `date` 05:06:17 AEDT, last 05:24:40 AEDT (printed before this file was written). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2384B/`.

## BLUF
- Four keys, one commit each in the commission's order, then K. Three frozen product edits (`frozen/apply2384b.py`), proved on copies of main's real files: apply, refuse a second apply, check, revert to identical bytes, `node --check`. The seat writes four test files to closed cell lists (20 cells: 6, 6, 5, 3). One lane acquisition (the frozen `lane2354.sh` with B2354C ADDENDUM-1's cwd fix built into Step 5) covers red-first, green with 33 neighbours, and six mutants.
- **RD-1068's role set.** C-351 ("Keep fail closed", `CLARIFICATIONS.md` line 3389) rules how a STORED unnamed role is read by the setup status route. It does not rule what the CREATE route accepts. So the kit takes the ticket's narrower option: admin or viewer. That is the edit route's set (server.js 3697), and the permission table's header calls it "the only values the user store accepts" (capabilities.js line 42). The refusal is a code only (`ROLE_NOT_ACCEPTED`), in the RD-774 form, so it adds no new customer sentence.
- **Jest worktree slots (Tuesday's 05:2x message).** `b2384b-nodot/run` is **8** and `b2384b-nodot/vf` is **18**. Neither is 16 or 17. The same formula prints `b2384a-nodot/whole` 16 and `b2384a-nodot/lane` 17, which agree with N203's slots. The controls equal kit B2354C's figures: b2354c run 15, check 10, b2289 solo 16, b2251 m1 17.

## BASE-dependent facts (all at main `96636801d096601bfe665c1fb47db67c87ed9a0e`, `gh api -X GET` 05:07:10 and 05:18:06)
- Blobs: validators.js `5c29f07c`, cspReport.js `b4c760ce`, server.js `f12808be` (it equals B2354B's applied blob, so RD-1048 is in main), entraProvisioning.js `84864830`. API `.sha` equals the `git hash-object` of the tarball copy for each.
- Counts pair 6822/431 (blob `3cbfb244`). After K: PREDICTED 6842/435.
- Open PRs: 1. PR 282 `records/b2383d-history` touches HISTORY.md only, and the kit allows it in HOLD 20.
- Code scanning: 22 open alerts. 13 are in server.js, 2 in entraProvisioning.js, 0 in validators.js or cspReport.js.
- deploy-demo.yml: runs on a push to main. Both jobs are gated on `vars.CI_DEPLOY_ENABLED == 'true'` (lines 53 and 91), and there are 0 Actions variables. A merge therefore skips both jobs.
- Lock: sha `46ee8841`, 572 lines. `slots-jest` reads `2\n`. queue-jest 0. Same-wslot holders wait (lock header lines 115 to 117).
- The four new test paths are absent at main (404 each).
- `matching-refs/heads/b2384b` 0 (control: records 62).
- Bands 25120-25759 and 31520-32159 had 0 listeners at 05:14:26. Edge 32159 appears only in the ended records kit B2332.

## Frozen sentences and their source lines
- RD-1063 check: inserted after validators.js line 265. Its answer text is RD-1010's existing text (7 lines in server.js).
- RD-1067: replaces cspReport.js line 93.
- RD-1068: inserted above server.js line 3642 (`if (!jsonStorage)` before `// First user is always admin` at 3646).
- Mutant M6: entraProvisioning.js line 454, as the ticket's own mutation.
- Ticket quotes: Jira GET 05:07:04 (`d2384B/jira/`).
- Rulings and rules: C-351 (CLARIFICATIONS line 3389), word pack (line 2553), landing (line 2067), merges (NexusAI CLAUDE.md line 273).
- Routing: C2 (model-routing.md line 92), G1 (line 108), `claude-sonnet-5-5` (models_latest.json line 23).

## D-decisions (drafter's)
- D1: admin or viewer on create (Q-2). D2: code-only refusal (Q-3). D3: RD-1063 refuses arrays too, per the ticket's "plain object" (Q-4).
- D4: M6 is a lane-tree-only edit of a must-not-touch file (Q-5).
- D5: one lane for all four keys, and commits key by key from one all-applied WT. The intermediate commits A1 to A3 are never suite-run alone (Q-6).
- D6: tree names run/vf chosen to avoid slots 16 and 17 and the likely b2384a and b2384c run/check slots.

## Q-questions for Tuesday (each with a default)
- Q-1: Sonnet builder (C2) and G1 gate, round 1 of 2? Default yes. Opus is defensible given 20 cells, four of them HTTP-booting.
- Q-2: RD-1068 accepts admin or viewer only on create? Default yes.
- Q-3: Refusal `{ error: 'ROLE_NOT_ACCEPTED', code: 'ROLE_NOT_ACCEPTED' }`, with no new sentence? Default yes.
- Q-4: RD-1063 answers every non-plain-object body (arrays included) with the existing fixed text? Default yes.
- Q-5: M6 may edit entraProvisioning.js in the lane tree only? It is undone, and the porcelain check proves it. Default yes, because RD-1061's acceptance requires "red with the half removed".
- Q-6: one lane and one commit per key? Default yes.
- Q-7: the seat commits K and Tuesday regenerates it at later landings? Default yes.

## What I ran / NOT run
- **Ran:**
  - `gh api -X GET`: ref, contents, tarball, pulls, matching-refs, code-scanning, actions/variables.
  - Jira GET of RD-1063, 1067, 1068, 1061 and 1041 (`jira_read.py`, a copy of the sweep's `jq.py`; .env read in process, never printed).
  - Plain-node probes of cspReport.js and validators.js at main and applied. For validators.js, `joi` was read via NODE_PATH from `.tools/b2095/clone/node_modules`, read-only.
  - apply, revert and mutant do/undo on copies.
  - `static2384b.py` on the stand-in repo `proto/standin2` (each A commit 13 OK and PASS, each with a FAIL control; K 8 OK and PASS, with a FAIL control).
  - `fillk2252.py`; `stamp_check.py --init` and check; lsof; tmux list-panes; od; shasum.
- **NEVER RUN:** jest, npm, any server boot or HTTP to a booted server, the seat's test files (they do not exist), `lane2354.sh` (it ran on real seats under PRs 279 and 281), v2133.sh, gitleaks, CodeQL, the lock, the push.
- **Commands in their consuming tool:** each kit command is either taken from B2354B or B2354C or is the form the frozen header names.

## UNMEASURED
- Every red set (PREDICTED from reading and probes).
- N2's open-mode answer for a parsed `{}`.
- P2's premise: that `getSetting` reads null for the planted `ENC:` value (by reading jsonStorage lines 384 to 400 and 1458 to 1480).
- What the add-user form sends: the `newUserRole` element is not defined under static/.
- Whether N203 and N205 also use `-nodot/run` or `check`-named trees.
- Pane R369: no `Datasec/NexusAI-*` pane was listed at 05:13:53, although the commission says R369 is live.

## Chain inputs (each made by an earlier step or present at BASE)
Step 0: kit, frozen folder, report, ADDENDUM-1. Step 1: checkout and origin. Step 1b: LN and apply2384b. Step A0: WT and the form files at BASE. Step 5: A0 files, reds.tsv, frozen. Step 6: Step 5 green, static and names. Step 7: A4. Step 8: Step 7's counts. Step 9: K. Step 10: BASE. Push: Steps 8, 9 and 10.

## Outside-the-fences disclosure
- Read-only reads of NexusAI `CLARIFICATIONS.md`, `CLAUDE.md`, the lock script and its folder listing, `.tools/b2095` (listing, runlane.sh head, and node_modules/joi via NODE_PATH), `session-tools/b1375/scanlib1114.py` (only through names2252, whose stdout was never printed), and Tuesday's briefs and earlier drafters' frozen folder `s351/d2354`.
- Writes: the kit, the sidecar, this report, and the d2384B scratch only. `proto/standin` is a stand-in git repo in scratch; the first attempt failed and was left in place, not deleted.
- No project repo, Jira, card or mail write. No `cd`. Nothing deleted.
