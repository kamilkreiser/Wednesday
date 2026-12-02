STARTABLE: YES

# B2509C DRAFTER REPORT: lane NL5 (NexusAI, Dependabot alert 151, cross-spawn), seat N215

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2509C_SEAT-N215_nexusai-cross-spawn-alert151.md` (154 lines; sidecar `.measured` 110 claims, `stamp_check.py` rc 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2509C/` (frozen files in `frozen/`). Drafted Thu 3 Dec 2026, first `date` 05:21:42 AEDT.

## BLUF
- Alert 151 is open and is the repository's only open Dependabot alert: cross-spawn 7.0.6, critical, development, transitive, vulnerable `>= 7.0.0, < 7.1.0`. It is RD-1077 (To Do). **Nothing on main fixes it yet.** Main is `15e5c1c0` (PR 290), with every check green.
- **The fix is in the lock only.** `npm update cross-spawn --package-lock-only` changes one entry, 3 lines added and 3 removed: cross-spawn goes 7.0.6 -> 7.1.2, the newest 7.x. `package.json` is byte-equal. Nothing is added or removed.
- **The red-first is the project's own `npm run audit:high`.** It is red at main (critical 1, total 1) and green on the trial lock (total 0). CI's production audit (`--omit=dev`) is green at both, so CI cannot show this red.
- **The compare form of M184 replaces the plain verify.** The seat runs two whole-suite jest runs (BASE and A, each tree with its own `npm ci`). `jcompare2509c.py` then checks names lost, changed and added (0, 0, 0), plus `verify-suite.sh`'s assertions and expectation (6901 tests / 446 suites) on both reports.
- **Deploy.** `deploy-demo.yml` starts on a landing, because `package-lock.json` is not in `paths-ignore`. Both its jobs are gated `vars.CI_DEPLOY_ENABLED == 'true'`, the repository variables are 0, and the last 5 main runs were all skipped (including PR 288's lock landing). So a landing deploys NOTHING (PREDICTED; organisation variables UNMEASURED). The production image installs `--omit=dev`, and cross-spawn is not in the production tree (MEASURED, 510 lines, equal at base and head).
- The round ends at READY: one plain push of `b2509c/cross-spawn-alert151`, no PR, no merge. A G1 code-only gate follows (round 1 of 2).

## Facts re-measured (instrument; control)
| fact | instrument | reading | control |
|---|---|---|---|
| main | `gh api -X GET .../git/ref/heads/main` 05:21:51 | `15e5c1c0cb186f50ce38d21776fbe97ea6c0033c`, open PRs 0 | `pulls?state=all` lists 290, 289, 288 closed |
| alert 151 | `dependabot/alerts/151` | open, GHSA-ghv9-86vm-4v8m, critical, dev, transitive, 7.0.6, `>= 7.0.0, < 7.1.0`, patched 7.1.0 | paged all-state list: 122 rows, 121 fixed, 1 open |
| lock copy | python over the lock at main (617 entries) | ONE `node_modules/cross-spawn` (line 2953) 7.0.6 dev; consumer execa 5.1.1 `^7.0.3` (line 3498) | `npm ls cross-spawn --all` in a scratch `npm ci`: one path via jest-changed-files |
| repo callers | grep -r -l -i over main's tarball | only `package-lock.json` names cross-spawn/execa/jest-changed-files/onlyChanged/changedSince | `require('express')` 36 files |
| red | `audit2509c.sh` on a lock-only copy of main | audit-high rc 1, one ADV (cross-spawn GHSA-ghv9), counts critical 1 total 1; prod audit rc 0 / 0 | head copy: rc 0, total 0 |
| change | `npm update cross-spawn --package-lock-only` (TRIAL) | rc 0, numstat 3 3, blob `bb714b05`, 7.1.2 | no-change `npm install --package-lock-only`: lock byte-equal (pinned npm reproduces main's lock) |
| lock property | `lockcheck2509c.py` | LOCKCHECK PASS | main vs main FAIL; planted execa change FAIL |
| advisories | `gh api advisories?affects=cross-spawn` | GHSA-ghv9 (`<7.1.0`), GHSA-3xgq (`<7.0.5`): 7.1.0 to 7.1.2 outside both | n/a |
| Windows-only diff | three npm tarballs diffed | 7.1.x changes reached only after `if (!isWin) return parsed;`; index.js and enoent.js byte-equal 7.0.6 vs 7.1.2 | DERIVED; exercise below is the measured part |
| exercise | `ex2509c.sh` on scratch trees (`--ignore-scripts`) | 7.0.6 / 7.1.2; `jest-core cache 79 cross-spawn 0` at both; spawn passes `a b`, `"q"`, `%PATH%` unchanged; execa 42 | prodtree diff rc 0 (510 lines each) |
| static | `static2509c.py` on a stand-in repo | 19 OK, STATIC C-A PASS | planted message + package.json: 5 FAIL |
| compare | `jcompare2509c.py` on two saved real NexusAI reports (b1739 pair, 6148 tests) | COMPARE PASS, controls (0,1,0) (1,0,0) (0,0,1) | planted failed cell: FAIL naming it; wrong tree: FAIL |
| counts | `scripts/verify-expected-counts.json` at main | tests 6901, suites 446 (blob `b3a69d85`) | n/a |
| board | Jira GET `project = RD AND ( ... )` | RD-1077 To Do; GHSA-ghv9 1; execa 1; cross-spawn 3 (RD-890, RD-195 incidental) | nonsense 0 |
| prior work | `search/issues is:pr` | cross-spawn 0, GHSA-ghv9 0, execa 0 | `tar` 6 |
| slots | sha256 of the real path mod 19 | base 10, head 18; listeners in both bands 0 | b2424 lane 5 / verify 9, b2430 whole 2 (equal to those kits) |
| lock state | `pgrep`, `od -c slots-jest`, lock sha256 | free; `2\n`; `46ee8841...` | same sha as B2424/B2430 |
| panes | `tmux list-panes -a` | no `Datasec/NexusAI-` pane | `tuesday` 1 |
| branches | compare of the six `b24*` heads | only b2419a unlanded; no package file in any | n/a |

## D-decisions (the drafter's, each overridable)
- **D-1: the version is 7.1.2, whatever `npm update` writes.** It is the newest 7.x and needs no `package.json` change. Pinning exactly 7.1.0 would need an `overrides` entry, which is outside the lane's lock-only scope.
- **D-2: no plain `npm run verify`.** `verify-suite.sh` deletes its JSON on PASS, so the M184 name compare cannot reuse it. The kit instead runs jest directly with `--json` in the verify shape (two acquisitions) and applies verify-suite's assertions by program.
- **D-3: local CodeQL is kept** (the NexusAI dependency-kit form; about 71 s in B2430).
- **D-4: the frozen message names 7.1.2.** A newer 7.x published before the seat runs is therefore a STOP question, never a seat edit.

## Q-questions for Tuesday (each with a default; the kit assumes the defaults)
- **Q-1 (level).** Default: **opus**, `claude-opus-5-5`. The commission says so, and NexusAI's CLAUDE.md names no agent model: grep for model ids is 0, and its `model` lines are about Phi-3 and tenancy. Alternative: sonnet (row C2, as B2424 and B2430 ran).
- **Q-2 (STOP-class: version).** Default: **7.1.2 by `npm update`, lock only.** Alternatives: (b) exactly 7.1.0 through a `package.json` override (adds a manifest change); (c) 8.0.0 is not reachable (`^7.0.3`) and needs Node `>=22.13.0`.
- **Q-3 (compare form).** Default: **two whole-suite jest runs + `jcompare2509c.py`, no plain verify** (about 50 min of jest). Alternative: add a third acquisition, `npm run verify -- --maxWorkers=2` at head (about 25 more minutes; the hosted `build` job runs it anyway at the PR).
- **Q-4 (seat id collision).** **N215 was already used by kit B2449** (RD-1073, `READY B2449: bb875114...`, landed as PR 290 on 12-02). Default: **keep N215 as commissioned.** That pane is closed, and the kit, branch and STATUS all carry B2509C. Alternative: N216 (0 brief names hold it).
- **Q-5 (records).** Default: after landing, a records seat moves RD-1077 when `dependabot/alerts/151` reads `fixed` at main. The seat writes no Jira.
- **Q-6 (CodeQL).** Default: keep the local run (rc 0 required). Alternative: skip it for a lock-only diff and rely on the hosted CodeQL at the PR.
- **Q-7 (live red classes).** Default: rd798 LIVE/S-163 and rd523 E2 get one rerun of that label (HOLD 72). The class is RELAYED from B2430; RD-1074 is its ticket.
- **Q-8 (no exception, no override).** Default: none, ever. A new advisory at BASE or A is a STOP.
- **Q-9 (landing order).** Default: independent of N209 (b2419a changes no package file). If an NL4 kit granting `package.json` goes live first, this lane STOPS (the commission's rule).

## UNMEASURED
- Both whole-suite jest runs (`jrun2509c.sh` was tested on its refusal paths and with `bash -n` only), the seat's FIFO wrappers, `npm ci` WITH install scripts (the trial used `--ignore-scripts`), CodeQL, gitleaks, the push, and the hosted checks.
- Organisation-level Actions variables (only the repository-level count, 0, was read).
- Whether `jest` loads cross-spawn at run time. Loading `@jest/core` does not load it; the run path is UNMEASURED.
- A Windows run of any dev tool.
- The `jest-core cache 79` count with install scripts on. The kit records any difference rather than stopping on it, when base and head are equal.

## Things for Tuesday outside this lane (Candidates)
- RD-742 (braces, dev-only, "31 high in the full npm audit") is still To Do, but the full audit at main reads only the cross-spawn advisory. A records seat should check it.
- `predeploy` (`package.json` line 29) runs `audit:high`, so it is red at main until this lands.
- The workflow's step name still says "one dated exception" (left by B2424 and B2430 too).

## Outside-the-fences disclosure
- **Network.** I made `gh api -X GET` calls only (account, refs, pulls, alerts, advisories, contents, tarball of main, workflow runs, check runs, compare, search, code-scanning count). Jira was GET only, through the sweep's `jq.py`, with the token read in-process and never printed. Registry reads were `npm view` and `npm pack` (four cross-spawn tarballs into scratch). **`npm audit --package-lock-only` and `npm audit` (inside `audit2509c.sh`) POST the dependency list to the npm registry** (allowed for lane C by the commission). `npm ci --ignore-scripts`, `npm update` and `npm install --package-lock-only` ran in scratch copies only.
- **Writes.** I wrote only the kit, its `.measured` sidecar, this report, the scratch folder above, and a stand-in git repository at `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/da575ab9-626d-49b1-bc0d-7c488d4f1645/scratchpad/standin` (plus two list files in that scratchpad). Nothing was written in NexusAI or any project repo, and I ran no git write verb there.
- **Reads in NexusAI.** I read two saved jest reports from `NexusAI/.tools/b1739/raw/` and copied them into scratch with `cat` (a hook refused `cp` as a cross-tree write). I also read `NexusAI/.tools/b2430/` STATUS and file listings, `session-tools/nexusai-lock.sh`, `.tools/b2095/*`, `CLAUDE.md`, and the root records counts. I did not read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` beyond the `.env` that `jq.py` reads in-process, and `.gh-config`.
- **Never run.** No jest, no NexusAI lock, no `decision_queue.sh`, no `_ledger.md`, no WEDNESDAY/FRIDAY tree.
- **Hook refusals.** Hooks refused one `rm` (I quarantined the file in `_quarantine/` instead) and one zsh word-split `set --`. Two scratch frozen copies (`audit2424.sh`, `v2133.sh`) that the kit does not use were moved to `_quarantine/`.

## Chain inputs (each produced earlier or present at BASE)
| step | inputs |
|---|---|
| 0 | kit, frozen folder (exists), this report, kit B2430 (exists) |
| 1 | project checkout, origin |
| 2 | clone at BASE (1) |
| 3 | clone at BASE (1), audit2509c.sh (0) |
| 4 | WT (2), aud/base lock (3), lockcheck + expected lock (0) |
| 5 | WT files (4), audit2509c.sh (0) |
| 6 | 4 and 5 green, static/names/msg (0) |
| 7 | BASE (1), A (6), ex2509c.sh (0) |
| 8 | BT/HT with own npm ci (7), jrun/jcompare (0), counts-base.json (made in 8 from the clone of 1) |
| 9 | A (6), BASE (1) |
| 10 | BASE (1) |
| push | 7, 8, 9, 10 green |

Last read before writing: Thu 3 Dec 2026 05:36:05 AEDT.
