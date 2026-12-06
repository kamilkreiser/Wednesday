STARTABLE: YES - the four reads refuse the end user and the two partner roles; decide Q-2 at the stamp, because all four routes came out as refusals
READ LIST: 112084 bytes (target under 220 KB), by program over what Step 0 and Step 1 name: kit 28463, this report 7012, 16 frozen files 50253, N221's wrappers 4443 and STATUS sections 11482, source excerpts 8847, CLARIFICATIONS lines 1584

# DRAFTER REPORT B2724 lane B: NexusAI RD-1069, seat N223

## BLUF
- **The change:** one rule, `refuseSetupReadForRole`, and one guard line as the first statement of each of the four handlers in `backend/server.js` (24 lines added, 0 removed). New test file, 51 cells: 40 are one per role per route. Counts +51 tests, +1 suite.
- **The test file ran against the real server** of main `acf8d166`, on loopback, with a plain-node runner (not jest). At main exactly the 17 predicted cells fail; with the change all 51 pass; each of the 7 mutants fails exactly its predicted set.
- **The reading per route is "refuse" four times.** That is the same outcome as the card's option b, which Kam did not pick. Option a allows it ("a refusal where they need nothing"), and b's stated risk was a page that might break "(not checked yet)". It is now checked: the dashboard is the only live page caller, and it loads on a refusal. See Q-2.
- `stamp_check.py`: 53 claims, 53 measured, exit 0.

## Callers (whole tree, case-blind)
| route | live page caller | reading |
|---|---|---|
| log-analytics/diagnostics | two links in the wizard's save-error box; the save is administrator-only | refuse |
| service-check | the dashboard, each load | refuse (Q-2) |
| setup/validate-all | two in the wizard script; the elements they need are in no page | refuse |
| models/active | none; `start-local.sh` calls it with no session | refuse |

Tests also drive these routes (rd395, rd464, rd523): as administrator or in the open window, so none changes.

## Questions (each has a default; none is STOP-class)
- **Q-1 Tier.** Default: Opus builder (C3), G1 gate, round 1 of 2.
- **Q-2 service-check: refusal or flags?** Default: refusal. The dashboard uses the answer only for a notice with Run Setup and Settings buttons. I ran the page's own function on cut-down answers: `allHealthy` alone throws inside the dashboard load; with an empty issue list it reads "0 issue detected". Flags would therefore need a page change too. Cost of the refusal: those roles lose that one notice (the banner from the public health read remains), and each dashboard load writes one more REQUEST_DENIED audit row. If you want flags, do not stamp: the kit needs a redraft.
- **Q-3 A role the table does not name.** Default: refused. Kam ruled "Keep fail closed" for RD-1041 (card `datasec-nexusai-rd1041-unnamed-role-reading-1130`); applying it here is my reading of "Same rule as RD-1041".
- **Q-4 Refusal text.** Default: "Setup and service details are not available to this role", with no `code` field, so the dashboard's session-expired prompt stays closed (cell F1).
- **Q-5 Names.** Default: branch `b2724b/four-reads-roles`; trees `b2724b-nodot/cells` (slot 1) and `whole` (slot 11). I avoided `lane`: it hashes to slot 3, the same as `b2724a-nodot/whole` if lane A uses that name.
- **Q-6 Main moves by lane A's landing.** Default: the seat rebuilds its branch on the new main with the same programs, once (Step 9b, about 55 minutes), with no merge or rebase. If lane A lands after this seat's push, Step 9b runs on your ADDENDUM and pushes to a second ref.
- **Q-7 Landing and records.** Default: `--min-checks 7` (relayed from kit B2620D); records into STATUS only.

## WAIT LINES
None planned: the seat does not hand back mid-run except on a stop. The fixed last lines are:
- `STOPPED: NEEDS TUESDAY <one question>`
- `HANDOVER B2724B: next <step> | done <steps>`
- `READY B2724B: <K sha40>`

## Stamp checklist items 11 and 13 to 16
- **11 (outside the frame).** Three things not in the tested shape: the other 28 `config.read` GET routes that still reach their handler for `end_user` (listed as C-1, not fixed); the sign-in-unproven mode; enforced sign-in with no store. Each is a named limit in the kit. HEAD, other spellings and unnamed role strings are cells.
- **13 (frozen rules against each other).** Pairs checked by running them: the static checker on the frozen product diff, test file and both messages (A 16 OK, K 9 OK; 6 planted lines each FAIL); each mutant on the applied file (old text once, new text 0) and its red set against the cells; the wrapper maker on N221's files; the applier's `apply`, `check`, `revert`.
- **14 (each REFUSE on a correct state).** Run now: slot count is 5 before the stamp and 0 once filled; trees absent; account check 1; `heads/b2724b/` 0 (control 1); `CHECK2724B BASE`; none fires.
- **15 (the other lane's paths; who chooses the input).** Lane A's kit did not exist when I checked, so its five paths come from the commission and the sweep, not a compare GET. Through `main2724b.py` they read REBUILD, not STOP; planted `backend/server.js` reads STOP. Re-run it on lane A's real path list at the stamp. The rule's only input is the stored role; no request field reaches it.
- **16 (moved main).** Main at my last read: `acf8d1662aab9c84fe43f4d34fda640fee7bbb83`, unmoved, so no frozen text is stale. The committed texts name no landing or lane.

## Last pass
- Every path and sha256 pair the kit makes a STOP was hashed by program in this last pass: **16 pairs, 0 different** (control fired). The 3 git blobs a seat must match (test file, `server.js` at BASE, `server.js` applied) were re-hashed too: 3 of 3 equal.
- The chain table in the kit lists each step's inputs; every one exists now or is made by an earlier step.

## Differences from the commission and sweep
None in the heads, the four line numbers, the ticket or the card. Added: the sweep did not name the unnamed-role ruling; RD-1069 has 0 comments.

## UNMEASURED
jest itself (the lane, both whole-suite verifies), `npm ci`, CodeQL, the push, Step 9b, real Linux, a real browser. Two of the 18 neighbours (rd441, rd464-ai-readiness-service) need jest; the other 16 and rd523 ran green with the change. Answers with a real workspace set were read from source, not run.

## Disclosure
- Writes: the kit, its sidecar, this report, and scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s458/d2724b/`.
- I booted main's server many times from scratch on loopback, with outbound connections refused by the project's own preload and `node_modules` linked read-only from `.tools/b2620d/clone`. One server left over by a runner was stopped by pid. The test data folders stay in scratch `rt/`.
- I tried `git init` on a stand-in tree in scratch; the hook refused it and the commission allows read verbs only, so I used a stub for the lane script's git reads instead. No git write ran.
- GitHub and Jira by GET only; one card shown by id. No project file, ticket, mail, card or board was written.

LAST READ: Mon  7 Dec 2026 06:54:21 AEDT
