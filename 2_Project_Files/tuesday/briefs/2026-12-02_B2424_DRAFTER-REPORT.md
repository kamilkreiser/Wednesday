STARTABLE: YES

# B2424 DRAFTER REPORT - seat N212, NexusAI production-dependency audit (kit `2026-12-02_B2424_SEAT-N212_nexusai-audit-deps-ws-minimatch.md`)

## BLUF
- **All four advisories are FIXABLE by the lock alone; no exception is kitted** (the commission ADDENDUM honoured). `npm update ws minimatch --package-lock-only` changes 3 lock entries (11+/11-), `package.json` byte-equal: ws 8.21.3 -> 8.23.1, readdir-glob's nested minimatch 11.0.3 -> 11.0.10 (plus its dependency `@isaacs/nonrecursive-glob-match` 1.0.3 -> 1.1.0). CI's own two commands on lock-only copies: RED at BASE (4 FAIL + the NOTE, rc 1), GREEN at the head (`production audit passed (0 allowed by a dated exception)`, rc 0, no FAIL/NOTE/ALLOWED line).
- **The stale exception goes because GHSA-fc5q-39xc-vjpf was WITHDRAWN (2026-11-18T15:38:56Z), not because picomatch was fixed** (picomatch latest is still 4.0.7). That matters for RD-1004's records.
- **Scope finding (Q-2): removing the exception REQUIRES editing `__tests__/audit-prod-dated-exception.test.js`**, which the commission's Owned list does not name. With the new script and the BASE test file, 8 of its 11 cells fail (drafter's plain-node stand-in). The kit takes that file (frozen rewrite, still 11 cells, so the counts file does NOT change and no counts commit is needed: no collision with N209/N210's counts).
- One commit A (lock + script + test), audit red-first and green, a jest lane (red-first `P1,P3,P9,P10`, green, mutant M2 `P1`), a whole-suite plain verify on a tree with its OWN `npm ci` of the new lock, local CodeQL, one push. Sonnet builder (C2), G1 gate. About 1.5 to 2 hours of work.

## ADVISORIES (the ADDENDUM's list)
| advisory | sev | package, path | status | fixed version, path |
|---|---|---|---|---|
| GHSA-cf2h-pxjq-68xw | high | minimatch 11.0.3 via archiver 8.0.0 -> readdir-glob 3.0.0 (override `^11.0.1`) | **FIXABLE** | first patched 11.0.7; lock takes 11.0.10 |
| GHSA-c859-jr93-m5j4 | moderate | same node | **FIXABLE** | first patched 11.0.8; 11.0.10 |
| GHSA-hqmv-qgp3-jx75 | moderate | same node | **FIXABLE** | first patched 11.0.8; 11.0.10 |
| GHSA-37g9-w4hg-h9qr | high | ws 8.21.3 via openai 5.23.2 (optional peer `^8.18.0`; dev: jsdom) | **FIXABLE** | first patched 8.23.0; lock takes 8.23.1 |
| GHSA-fc5q-39xc-vjpf | high | picomatch 4.0.7 (tinyglobby, optional) | WITHDRAWN 2026-11-18 | no fix exists (latest 4.0.7); exception removed as stale |
NO FIX: none. (Instrument: `gh api -X GET advisories/<id>` fields `vulnerabilities[].first_patched_version`, `withdrawn_at`; `npm view <pkg> versions/dist-tags`.)

## FACTS RE-MEASURED (instrument, control)
1. Main `26ade8115deb28916e71fce4c1a84b8ff6f5719b` at 07:30:20 (gh GET); compare 768b7c1c...26ade811: ahead 2, HISTORY.md only; open PRs 0. Check runs on 26ade811: audit-production-deps failure (142948797294), build in_progress, the other four success.
2. BASE blobs (gh contents `.sha` = scratch `git rev-parse`): package.json `c95bea61`, lock `2d7dbece`, audit-prod.js `a51ecfa3`, test `4e3b4e4a`, counts `413e1538` (6876/442), npm-audit.yml `2980272a`, jest.config.js `fc1178d4`.
3. `audit2424.sh` base: npm rc 1; 4 FAIL lines = CI's job log; NOTE fc5q; audit-prod rc 1. Head: npm rc 0; audit-prod rc 0. Control: `audit2424.sh` REFUSED a folder holding node_modules.
4. `lockcheck2424.py`: PASS on the real change (3 CHANGED lines); FAIL on BASE-vs-BASE and on a planted axios change. A second `npm update` in a fresh folder wrote a byte-equal lock (`cmp`), only `package.json` and `package-lock.json` in the folder.
5. Callers (grep -r -i over backend/static/scripts with the three --exclude-dir flags plus node_modules/tests; control `require('express')` 6 files): ws 0 files, minimatch 0, realtime 0, glob/directory calls 0. Indirect only: minimatch via `backend/dataExport.js:47` (archiver ZipArchive; `archive.file` only, lines 247-248); ws via `backend/llm/azureOpenAIAdapter.js:21` (openai; only openai's realtime/ws.js files require ws). Loading openai+archiver: 0 ws/minimatch/readdir-glob modules in require.cache (control 103 openai entries).
6. Test-file stand-in (`fleet/state/s358/d2424/tools/shim2424.js`, NOT jest): BASE/BASE 11/11 pass; BASE test + new script 8 fail; new/new 11 pass; new test + BASE script fails exactly P1,P3,P9,P10; new + M2 fails exactly P1. `node --check` rc 0 on the three frozen JS files.
7. `static2424.py` on a stand-in repo: 18 OK, STATIC C-A PASS; planted message (a key RD-1071, "decided by", "card", B2424): 4 FAIL, STATIC C-A FAIL. Numstat 44 35 / 11 11 / 1 9. `names2252 count 4`.
8. Jira (jq.py, .env in-process, 12 JQL rows all `project = RD AND ( ... )`, 07:34:58): four new GHSA ids 0 each; fc5q 1 (RD-1004 To Do); minimatch 2 (RD-913, RD-741); nonsense control 0. RD-1004 read whole.
9. Slots (worktreeSlot formula; controls b2419b lane 10 / whole 15 match kit B2419B): b2424-nodot/lane 5, b2424-nodot/verify 9; others hold 6, 12, 10, 15, 1, 16. Bands 23200-23839 and 25760-26399: 0 listeners (control 18). Lock held by N210's `b2419b-verify-plain`, queue 0, slots-jest `2\n`. N212 free (0 brief names; control N211 2). `matching-refs/heads/b2424` 0 (control records 63).
10. `stamp_check.py <kit>`: 102 claims, 102 measured, rc 0. Unstamped kit: 5 lines with the four-underscore pattern; 175 lines.

## D-DECISIONS (the drafter's)
- D1 lock-only via npm itself, not an `overrides` edit: both existing ranges admit the fixes; smallest diff (Q-5).
- D2 the test file kept at 11 cells (P1-P11), mechanism tested with a FIXTURE list passed to `evaluate()`; `main()` tested on a clean report. Keeps the counts file untouched.
- D3 own `audit2424.sh`/`lockcheck2424.py`/`lane2424.sh`/`static2424.py` (lane2354.sh refuses a test path that exists at BASE).
- D4 VF gets its own `npm ci` (a symlink to BASE's node_modules would verify the old ws).
- D5 Lock drift tolerated by property: if a newer ws 8.x/minimatch 11.x appears before the seat runs, LOCKCHECK decides.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q-1 Sonnet builder (row C2, line 92; no dependency row exists), G1 gate (line 108, the commission's default), round 1 of 2. Default YES.
- Q-2 Take `__tests__/audit-prod-dated-exception.test.js` into scope (outside the commission's Owned list; no live lane owns it). Default YES. If NO: drop the exception removal; the audit still goes green (a NOTE does not fail), and the kit must be cut.
- Q-3 RD-1004 findings 1 (metadata cross-check) and 3 (unused `path` require, line 12) NOT done (commission: the exception list only). Default: not done; records seat comments on RD-1004.
- Q-4 The workflow step name/comments (npm-audit.yml lines 36-41) still say "one dated exception"; `.github/**` not owned. Default: Candidate only.
- Q-5 Leave the override floor `^11.0.1` and add no ws override. Default YES.
- Q-6 No ticket covers the four advisories; commit names RD-1004 only; a records seat files a new RD ticket after landing (RD-913 shape) and comments on RD-1004 (withdrawn, not fixed). Default YES.
- Q-7 Accept the newest patched releases npm picks (minimatch 11.0.10 is about 2 days old at drafting, ws 8.23.1 about 5 days) rather than pinning 11.0.8/8.23.0. Default YES.
- Q-8 HOLD 72: one recorded rerun when the only reds are rd798 LIVE/S-163 and rd523 E2 in the whole-suite run. Default YES.
- Q-9 No counts commit (11 cells -> 11). Default YES; a changed pair is a STOP.

## UNMEASURED
Every jest run (lane, whole suite), `lane2424.sh` beyond `bash -n`, `v2133.sh plain` on the new lock, `npm ci` with install scripts ON (drafter used --ignore-scripts), CodeQL, gitleaks, the push, the hosted audit on the branch, the production image's install, deploy-demo job skips (organisation variables unread).

## CHAIN (inputs produced earlier or existing at BASE)
| step | inputs (made by) |
|---|---|
| 0 | kit, frozen folder, this report, kits B2419B and B2354C ADDENDUM-1 (exist) |
| 1 | project checkout, origin (exist) |
| 2 | clone at BASE (1) |
| trees | BASE (1); clone node_modules (1); A (7) for VF |
| 3 | clone at BASE (1); audit2424.sh (0) |
| 4 | WT (2); aud/base lock (3); frozen copies, lockcheck, expected lock (0) |
| 5 | WT files (4); audit2424.sh (0) |
| 6 | LN (trees); WT files (4); lane2424.sh, m2, judge (0) |
| 7 | 5 and 6 green; static, names, msg-A (0) |
| 8 | VF with own npm ci (7); v2133.sh (0) |
| 9 | A (7); BASE (1) |
| 10 | BASE (1) |
| push | 8, 9, 10 |

## OUTSIDE-THE-FENCES DISCLOSURE
None crossed. GET only toward GitHub (`gh api -X GET` under the NexusAI GH_CONFIG_DIR) and Jira (jq.py reads `4_Credentials/.env` in-process by name; no value printed). Git in the project checkout: read verbs only (`rev-parse`, `log`, `cat-file`); one `git clone --no-hardlinks --no-checkout` OUT of it into my scratch `fleet/state/s358/d2424/clone` (writes only there). `npm update`, `npm ci --ignore-scripts`, `npm audit`, `npm view` only in scratch folders under `d2424/` (registry reads). A stand-in git repo in scratch (its own throwaway identity, scratch only). No jest, no lock taken, no `cd`, nothing deleted (a `__pycache__` from py_compile moved to `d2424/_quarantine/frozen-pycache`). Recursive greps under the project used the three --exclude-dir flags (on the scratch clone). Never opened Source_Documents/ or 3_Access_Keys/. Read-only reads: model-routing.md, models_latest.json, NexusAI CLAUDE.md line 273 and CLARIFICATIONS.md line 2067 (awk), sibling kits' text, session-tools scanlib (via names2252, stdout never printed), lock folder listing and `od` of slots-jest, tmux pane names. Wrote only: the kit, its `.measured` sidecar, this report, and scratch files under `d2424/`.

Drafter's last `date` (printed by date in the command that wrote this line): Wed  2 Dec 2026 07:44:20 AEDT
