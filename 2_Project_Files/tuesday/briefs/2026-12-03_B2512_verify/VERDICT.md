# B2512 G1 VERDICT: NexusAI seat N215 (alert 151, cross-spawn 7.0.6 -> 7.1.2 in the lock)

Reviewer: independent G1 (Opus 5.5), read-only, round 1 of 2, 2026-12-03 about 06:40-07:00 +1100.
Instruments: `gh api -X GET` under the NexusAI `GH_CONFIG_DIR` only; base and head files fetched by `contents?ref=` into my session scratchpad (each `git hash-object` equal to the expected blob); `npm view` with Node v24.22.2 / npm 11.19.1 in scratch; python3 -I over the two locks and over the seat's two jest reports. No clone, no npm install, no jest, no write outside this folder.

## Heads (GET)
- main `15e5c1c0cb186f50ce38d21776fbe97ea6c0033c` (unchanged). Branch `b2509c/cross-spawn-alert151` = `097b2de50097b5b17c483e904b43b43ce53696d5`.
- compare base...head: status `ahead`, ahead 1, behind 0, merge base = main; ONE file `package-lock.json` modified +3/-3, blob `bb714b0544ea5dd44f474ef8bae0870fdca575dd` (= the kit's predicted blob). One commit, parent `15e5c1c0`, author and committer `88359143+kamilDatasec@users.noreply.github.com`. Open PRs: 0.
- At head, blobs equal to base: `package.json` 4755a7a7, `Dockerfile` f0367f12, `deploy-demo.yml` 597b3487, `build.yml` 1abf0458, `npm-audit.yml` 2980272a.

## (a) The diff equals THE PROPERTY: YES
- FOUND: my parse of both locks: 617 -> 617 entries, added [], removed [], changed exactly `['node_modules/cross-spawn']`; fields changed only `version` 7.0.6 -> 7.1.2, `resolved` .../cross-spawn-7.1.2.tgz, `integrity` sha512-8BPK2r+...AtDEOgPg==; `dev` true at both; `dependencies` equal (`path-key ^3.1.0`, `shebang-command ^2.0.0`, `which ^2.0.1`); lockfileVersion 3 both; `package.json` byte-equal (cmp).
- Registry: `npm view cross-spawn@7.1.2 dist.integrity` = `sha512-8BPK2r+sKWC8sDinRwLwrFMq2lXTBBwzYYEB9LiCznfMurOi4FOvQflq3XOLGG+HPdMSVpe+k/s96+AtDEOgPg==` (equal to the lock), `dist.tarball` equal to `resolved`; dist-tags `7x` 7.1.2, `latest` 8.0.0 (so 7.1.2 is the newest 7.x; 8 is outside execa's `^7.0.3`). Control: 7.0.6's registry integrity equals the BASE lock's value.
- TESTED: by GET + python + npm view. NOT TESTED: that npm itself wrote the file (the blob equals the drafter's npm-written blob, which is strong evidence; I did not re-run npm update).

## (b) No copy in either advisory's range: YES
- Alert 151 by GET: state `open`, GHSA-ghv9-86vm-4v8m, critical, scope development, transitive, version 7.0.6, range `>= 7.0.0, < 7.1.0`, first patched 7.1.0.
- `/advisories?ecosystem=npm&affects=cross-spawn`: two, none withdrawn. GHSA-ghv9-86vm-4v8m ranges `>= 7.0.0, < 7.1.0` AND `< 6.0.7`; GHSA-3xgq-45jj-v275 (high) `>= 7.0.0, < 7.0.5` and `< 6.0.6`.
- My parse: every cross-spawn copy (key ending `node_modules/cross-spawn` or `name` cross-spawn): BASE one copy 7.0.6, IN range (the control fires); HEAD one copy 7.1.2, in none of the four ranges. One consumer at both: `node_modules/execa` `^7.0.3`. `grep -c -i cross-spawn` 3 lines in each lock.
- Note: the 6.x ranges were not in the kit's text; there is no 6.x copy, so they do not apply (Info F4).

## (c) The deploy: a landing STARTS `Deploy demo` and, on what can be read, deploys NOTHING
- `deploy-demo.yml` at head lines 26-32: `on: push: branches: [main]`, `paths-ignore` `'**.md'`, `'docs/**'`, `'tests/**'`: `package-lock.json` is not ignored, so a merge starts it.
- Both jobs gated: line 53 (`build`) `if: ${{ vars.CI_DEPLOY_ENABLED == 'true' && ... }}`, line 91 (`deploy`) `if: ${{ always() && vars.CI_DEPLOY_ENABLED == 'true' && ... }}`; even if enabled, `deploy` waits on `environment: demo` (line 95).
- Variables: `repos/.../actions/variables` total_count 0; `repos/.../actions/organization-variables` (organisation variables shared with this repo) total_count 0; `orgs/datasecau/actions/variables` -> HTTP 403 (needs org admin): **an organisation variable named CI_DEPLOY_ENABLED could exist at the org level, and I cannot read the org list directly**; the repo-scoped view of org variables reads 0. `environments/demo/variables` 0 (a job-level `if` cannot see environment variables anyway).
- Run history: last five `Deploy demo` runs on main (incl. `15e5c1c0` and `f2981bd1` = PR 288's merge) all `completed/skipped`.
- Image: `Dockerfile` line 2 `FROM node:24-alpine AS base`, line 35 `RUN npm ci --omit=dev && npm cache clean --force`. cross-spawn is `dev: true`, so it is not installed in the image; the seat's ex logs read `prodtree ... cross-spawn 0` at base and head (relayed, consistent with my parse: the only consumer chain is jest -> @jest/core -> jest-changed-files -> execa, all dev).
- **Plainly: a landing starts `Deploy demo`; both of its jobs read skipped as on every recent push to main; nothing is built in ACR and nothing reaches the demo. Were the switch on, the image would be rebuilt (the lock file is a COPY input) with an identical production node_modules, and the deploy would still wait on the `demo` reviewer.** Tuesday reads that run after landing.

## (d) The compare is real: YES
- `compare.out` read whole: base and head each `suites 446 tests 6901 passed 6901 failed 0 pending 0 todo 0 success True keys 6901`; 0 outside the tree; equal to the counts file (6901, 446); `lost/changed/added (0, 0, 0)`; controls `flip (0, 1, 0) | drop (1, 0, 0) | add (0, 0, 1)` fired; last line `COMPARE PASS`.
- `run-base.out` / `run-head.out` read whole: lock acquired by `b2509c-base` / `b2509c-head` after 0s; node v24.22.2; trees `b2509c-nodot/base` and `b2509c-nodot/head`; `cross-spawn in tree 7.0.6` / `7.1.2`; `jest base rc=0` / `jest head rc=0`; `lock-wrapper rc=0`; base 05:46:00-06:09:50, head 06:10:02-06:33:49 (sequential, about 24 min each).
- Independent re-check (mine): `counts-base.json` byte-equal to main's `scripts/verify-expected-counts.json` fetched by GET. My own parse of `base.json`/`head.json`: 446 suites, 6901 tests, 6901 passed, success True at both; every suite path under its own tree only; keyed by (relative path, fullName, occurrence): lost 0, added 0, changed 0, all 6901 head statuses `passed`. `base.log`/`head.log`: `Tests: 6901 passed, 6901 total` and `Test Suites: 446 passed, 446 total` at both, `EADDRINUSE` 0 (control: one `Tests:` line each). Worktrees on disk: `base` HEAD = `15e5c1c0...`, `head` HEAD = `097b2de5...`, porcelain empty, installed cross-spawn 7.0.6 / 7.1.2. So the expectation pair is met and the two runs are of the right trees.
- NOT TESTED: I ran no jest (fence); I did not re-run the frozen `jcompare2509c.py` controls, my own compare stands in for it.

## (e) The commit message: accurate, clean
- Subject `Full audit clean: cross-spawn 7.1.2 in the lock (GHSA-ghv9-86vm-4v8m)`, 24 lines. Each claim checks out against GET/registry/logs: the advisory id, critical, range `>=7.0.0 <7.1.0`, first patched 7.1.0, published 2026-12-01 (alert: 2026-12-01T02:58:48Z); dev-only chain jest -> @jest/core -> jest-changed-files -> execa 5.1.1 (`^7.0.3`); one entry changed, none added or removed, `package.json` unchanged; 7.1.2 the newest 7.x (dist-tag `7x`); production audit 0 before and after (`aud-base.out`/`aud-head.out`: counts total 0, `production audit passed`); the full audit at base rc=1 with the single ADV, head rc=0 total 0.
- No person, no ticket (`RD-`), no seat (`N215`), no brief/kit number (`B25..`) in the message (read whole). Author is the repo's noreply address.
- "Windows code path ... on Linux and macOS cross-spawn still returns the command and its arguments unchanged" is the drafter's DERIVED source reading plus the TRIAL/seat exercise (`spawn status 0 out a b|"q"|%PATH%` at both); I did not diff the tarballs myself.

## (f) UNPROVEN until the PR's hosted checks (named)
1. `build` job of `build.yml` (`npm ci` line 33, `npm run verify -- --maxWorkers=2` line 93) on `ubuntu-latest`, Node 24: runs only on `pull_request` to main / push to main (lines 3-9), so it has NOT run on the branch. The Linux whole-suite run on the head is unproven.
2. CodeQL (default setup, `configured`, suite `extended`, languages actions, javascript-typescript, python): runs on the PR; the ruleset's `code_scanning` rule (CodeQL, errors / high_or_higher) gates the merge. Local CodeQL NEW 0 is the seat's claim (relayed, not re-run).
3. `Gitleaks Scan` `scan` (on `pull_request`, gitleaks.yml line 34): not yet run on this head.
4. `audit-production-deps` on the `pull_request` event (the branch-push run already reads `completed success`, check-run read by GET on `097b2de5`).
5. Dependabot alert 151 moving to `fixed`: only after landing on main.
6. A Windows run of any dev tool through cross-spawn 7.1.2 (UNMEASURED anywhere; not exercised by CI).

## Findings
- **F1 (Info) The ruleset does not require `build`.** FOUND: `rules/branches/main` = deletion, non_fast_forward, code_scanning (CodeQL), required_status_checks with an EMPTY list. TESTED by GET. HOW it matters: `gh pr merge --merge --match-head-commit` would succeed with `build` red or still running; only CodeQL is enforced. Tuesday must read `build` (and `scan`, `audit-production-deps`) = success on head `097b2de5` with her own GET before running the merge.
- **F2 (Info) Commit A is unsigned** (`verification.verified` false). TESTED by GET; PR 288's head `79ed6e8f` is also false and the ruleset has no signature rule. No action.
- **F3 (Info) Organisation variables cannot be read directly** (`orgs/datasecau/actions/variables` 403); the repo-scoped organisation-variables list reads 0, repo variables 0, `demo` environment variables 0. The "deploys nothing" call rests on those reads plus the last five runs `skipped`; read the `Deploy demo` run after landing.
- **F4 (Info) GHSA-ghv9-86vm-4v8m also covers cross-spawn `< 6.0.7`** (not stated in the kit, which quotes the alert's 7.x range only). TESTED by my parse: no 6.x copy at base or head, so nothing changes.
- **F5 (Info) Carried, out of this lane:** `npm-audit.yml` step name `audit production deps (moderate+, one dated exception)` and its comment ("allows through 2026-12-18") are stale while `scripts/audit-prod.js`'s exception list is empty (kit's LEFT FOR OTHERS 2; the log line reads `0 allowed by a dated exception`). A Candidates line, unchanged by this diff.

## Landing (from CLARIFICATIONS.md line 2067 and PR 288)
- `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/CLARIFICATIONS.md` line 2067 says: "2. Merge path: open a PR from the gated branch, wait for CodeQL (a background wait that EXITS), then land the SAME commit. Never squash, never rebase ([[C-68]]). The exact landing step is confirmed by Tuesday once M's pilot (merge 1, RD-681, PR #32) lands."
- PR 288 (title "Production audit green again: tar 8.0.4 through the tar override (GHSA-25mm-r35j-6hgm)", head `b2430/audit-tar8` = `79ed6e8facb16129481431031e62547a43d97272`, merged 2026-12-02T00:41:01Z) landed as merge commit `f2981bd177fa0fd341371fc9e13b05bb9283b105`, parents (GET) `d7105916672b49431898e36657de0f01ed98350d` (main) and `79ed6e8facb16129481431031e62547a43d97272` (the PR head): a true two-parent MERGE commit, not a squash or rebase. Its check-runs: CodeQL Analyze x3 success, scan success, audit-production-deps success, build success, Deploy demo build/deploy skipped.
- The landing text is in `landing.txt` beside this file; Tuesday fills `<PR-NUMBER>` after opening the PR, and runs the merge only after F1's reads.

GATE B2512: GO @ 097b2de
