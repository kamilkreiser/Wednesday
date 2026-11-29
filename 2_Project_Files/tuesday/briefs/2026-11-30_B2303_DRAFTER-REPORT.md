STARTABLE: YES (kit 1, SEAT-C111, hint words, run tag B2303A) | YES (kit 2 lane X1, SEAT-C112, cut proof, run tag B2303B; kit 2 as a whole is a PLAN of three lanes, X2 and X3 not drafted)

# B2303 DRAFTER REPORT (read-only Agent-tool drafter, Opus, for Tuesday s346)

Files written (only these, plus scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2303/`):
- `2026-11-30_B2303_SEAT-C111_composer-hint-words.md` + `.measured` (stamp_check.py rc 0, 90 of 90 claims)
- `2026-11-30_B2303_COMPOSER-RELEASE-CUT-PLAN.md`
- `2026-11-30_B2303_SEAT-C112_composer-release-cut-proof.md` + `.measured` (stamp_check.py rc 0, 55 of 55 claims)
- this report

## BLUF
1. **Kit 1 (C111, small, G2 proposed).** One string literal at `ControlDetail.tsx:767` at main `3222c898` (re-measured: same line, blob `987db592`), changed by a frozen tool (`hint_edit.py`). It checks the starting blob, needs the anchor to occur exactly once, and checks the result blob `93eb461f`. A census over all 992 blobs of main found **0 tests that pin the old hint**, so the red-first proof is a NEW DOM test (`b2303-justification-hint-dom.test.tsx`, 261 lines). On the host it fails 4 of 5 without the edit and passes 5 of 5 with it. Four mutants are each killed. The whole `apps/web` test set goes 1528 → 1533 (lost 0, added 5). One commit, push of branch `b2303a/justification-hint-words`, no PR, nothing deployed.
2. **Kit 2 is a PLAN.** The release is already BUILT on main: pull request 85 landed as `3638da61` (C-158). Labels are derived from the hash by code, and the repo has no tag, version file or deploy workflow. So **"cut" = a proof plus a record, not an edit.** "Rebuild the examples" means engagements in the DEMO's database (C-09; PCOMP-8), which can only be finished after a deploy. On main that part becomes a rehearsal on a local stack. The plan has three disjoint lanes: X1 cut proof (drafted), X2 examples rehearsal, X3 records.
3. **New fact found (DERIVED, host):** with the SOW text supplied, the E8 citation test passes 4 of 4 on main's draft release. This settles C-158 (4)'s open question, pending X1's in-image re-run.
4. **The 22 tickets** (plan section 2): 5 CUT (31 and 34 fully; 32, 33 and 35 in part), 0 REBUILD, 17 NEITHER. PCOMP-8 is the REBUILD ticket. PCOMP-19, 92 and 91 are NEITHER (mapping review, new words, deploy).

## Facts re-measured, with instruments
- Main `3222c898f6b6057edd91b7d137a4b7d56cf34791`, unchanged 08:52 to 09:10 (`gh api -X GET commits/main`). 0 open PRs, 0 open alerts, checks success. Its tree equals B2113's head tree, so B2113's CI counts apply (RELAYED).
- Jira: PCOMP open 74 by `jq.py dump`, identical to SWEEP-0600's dump (`diff` empty). Every JQL used the `project = PCOMP AND ( ... )` form. Control PCOMP-9999 returned 0.
- Both cards were read with `decision_queue.sh show <id>` into scratch: both `ruled`, `choice='a'`. No `list` was run.
- Host prototypes: vitest, prettier, eslint and tsc ran from a copy of the stale project `node_modules` on node v26 (not the pin). `tsc -b tsconfig.build.json` fails rc 2 on the host (apps/api). The two packages needed (content, db) built with rc 0.
- Release identities come from the project's own `releases.js`. Main demo is `SYNTHETIC DEMO 5db37614db639330` / `capabilities-cabbc60bef210813`. The release the demo runs by the records (b4681297) is `SYNTHETIC DEMO 05070f1de8f964a6` / `capabilities-699fb1ad4ab6145e`.

## D-decisions (the drafter's)
- D1: Two runtime tags, **B2303A** and **B2303B**, so the two seats never share a STATUS file or a `.tools` tree. The kit file names keep B2303, as the commission asked.
- D2: The error sentence at `model.ts:741` ("A justification is required for a custom value or an exclusion.") is NOT changed. It is a different sentence, it shows only when a justification is needed, and no ruling covers it.
- D3: X1 commits nothing. Its output is a CUT RECORD file that the deploy card and X3 quote.
- D4: Seat ids C111 and C112. File-name census: 0 hits for SEAT-C111 to SEAT-C119 in both briefs folders (control SEAT-C110: 3 and 1). A full-text content scan of the 7227-file Tuesday folder was started, ran over 10 minutes and was stopped, so it is UNMEASURED.

## Q-questions for Tuesday (each with a default)
- **Q-1 Gate tier for kit 1.** Default **G2**: one ruled sentence, no logic, nothing deployed. G1 only if Tuesday counts client-visible words as "handed to a client tester".
- **Q-2 The cut is a proof plus a record, not an edit.** Default: yes, X1 then X3. If PCOMP-92's name change belongs in the cut, it needs a words card first.
- **Q-3 "Rebuild on main" is a local-stack rehearsal (X2).** The real rebuild happens on the demo after the deploy card. Default: yes. X2 is drafted after X1 reports READY.
- **Q-4 X1 copies the SOW text into its network-less container,** the way `scripts/ci.sh` does. Default: yes. It is never printed.
- **Q-5 PCOMP-31 and PCOMP-34 move to Done at X3.** Default: yes. PCOMP-32, 33 and 35 stay open with their clauses.
- **Q-6 Run C111 and C112 side by side** on the one heavy lock. Default: yes (the kits say they alternate). Load reached 26 during drafting, so expect waits.

## UNMEASURED
- What the demo actually runs, and which of its engagements would become read-only. This is the deploy card's measurement, for Tuesday (plan section 5).
- Every in-image run: no docker was used. The scripts marked NEVER RUN are `run_job`, `heavy`, both chains and `head_chain`.
- The browser e2e specs.
- The full-text seat-id census (stopped).
- Whether PCOMP-45 and 48 are buildable now. They were noted as a sweep question, not assessed.

## Outside-the-fences disclosure
- No project, Jira, GitHub, board or mail write. No az, ssh, docker or hosted HTTP.
- The drafter passed the SOW file's path to the project's citation test on the host (read in-process, never printed or copied). A symlink attempt was refused by the path guard and created nothing.
- Scratch only. The only "delete" attempted was refused by a hook, and nothing was deleted. A planted test file was moved to scratch `quarantine/`.
- All Composer reads were read-only: gh GET under the project's own `GH_CONFIG_DIR`, and `git --no-optional-locks` reads of the local checkout and the `.tools/b2113/clone` config.
