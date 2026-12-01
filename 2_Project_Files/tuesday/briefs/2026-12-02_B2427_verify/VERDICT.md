GATE B2427: GO WITH FINDINGS @ beea079 on main 26ade81

# B2427 gate (G1, round 1 of 2, read-only): seat N212 head beea079dac467b8db0b705999bcbdd00d53bbe52 against main 26ade8115deb28916e71fce4c1a84b8ff6f5719b

## BLUF
- The change is what it says it is. The lock changes exactly three package entries, `package.json` is byte-equal, and every production ws and minimatch now sits outside every FAIL range. The audit script lost only its one list entry. Its logic is byte-for-byte unchanged and it still fails on any moderate+ advisory. The rewritten test has no vacuous cell: every one of P1 to P11 kills at least one mutant I planted. Nothing in production loads ws or minimatch.
- Nothing blocks landing. The findings are two Low items (a small loss of main()-level test coverage, and stale workflow wording) and three Info notes.
- The GitHub state was re-read by this gate: branch ref = beea079; main = 26ade811 (it did not move); compare ahead 1, behind 0, three files (`__tests__/audit-prod-dated-exception.test.js` +44 -35, `package-lock.json` +11 -11, `scripts/audit-prod.js` +1 -9); open PRs 0; check run `audit-production-deps` on beea079 is completed success (id 143001932199).

## Answers to the commission's questions
1. **Does the lock change only the three entries? Are ws and minimatch out of every FAIL range? Is package.json byte-equal?** YES to all three.
   - The lock was read with python at both refs (fetched raw by `gh api -X GET`). Both have 622 package keys and identical key sets. Exactly three entries differ: `node_modules/@isaacs/nonrecursive-glob-match` 1.0.3 -> 1.1.0, `node_modules/readdir-glob/node_modules/minimatch` 11.0.3 -> 11.0.10, and `node_modules/ws` 8.21.3 -> 8.23.1. The root entry is equal.
   - The new production minimatch is 11.0.10. That is above every advisory range: cf2h <= 11.0.6, c859 <= 11.0.7, hqmv <= 11.0.7.
   - ws is 8.23.1, which is >= 8.23.0 (the fix for 37g9).
   - The only other minimatch is 3.1.5, at top level and dev only. It is below c859's floor of 7.4.0 anyway.
   - `package.json` blob is c95bea61 at both refs.
   - The lock's integrity hashes for all three packages equal the registry's (`npm view <pkg>@<v> dist.integrity`).
2. **Does any production caller reach the bumped packages?**
   - Neither the whole tree (git grep at beea079, node_modules excluded) nor backend/, scripts/ and static/ requires ws, minimatch, readdir-glob or nonrecursive-glob-match: 0 files (control: `require('express')` in 36 files). There are 0 `.glob(` or `.directory(` calls and 0 `realtime` hits.
   - `backend/dataExport.js` line 47 uses `ZipArchive`, with `archive.file` and `archive.append` only (lines 247-248, 336, 360, 379, 383, 394).
   - `backend/llm/azureOpenAIAdapter.js` line 21 requires `openai`. Inside openai, only `realtime/ws.js` and `beta/realtime/ws.js` require ws.
   - I ran a scratch `npm ci --omit=dev --ignore-scripts` of the head lock, then loaded openai and archiver and ran a real `archive.file` zip. require.cache then held ws 0, minimatch 0 and readdir-glob 0 entries, with openai at 103 entries and archiver at 30 as controls. The zip had 1 entry.
   - Changelogs:
     - ws 8.22.0 to 8.23.1 release notes contain only features (`protocols`, `maxPendingAutoPongs`) and bug fixes. Nothing is breaking.
     - The minimatch v11.0.3...v11.0.10 compare shows only patch fixes, plus "drop support for node 18". That drop does not apply here: the Dockerfile base is `node:24-alpine` (line 2), and both npm-audit.yml line 29 and build.yml line 29 use Node '24'.
3. **Does the audit still fail on any moderate+ advisory? Is the test weakened? Is any cell vacuous? Is M2 real?**
   - Script logic: the diff is only the list (`Object.freeze([])`). BLOCKING, the trace check and the fail-closed paths are unchanged. npm-audit.yml is unchanged (blob 2980272a at both refs).
   - Mutants I planted, run with the drafter's plain-node shim in my scratch (not jest). The unmutated head reads 11 of 11 pass. Each mutant fails exactly these cells:
     - list re-adds the picomatch entry -> P1, P3, P9, P10
     - list adds a ws entry -> P1, P9, P10
     - evaluate ignores its list parameter -> P2, P4 to P9
     - BLOCKING without moderate -> P5
     - lapse check removed -> P4
     - Sydney day changed to UTC -> P4
     - range/package check removed -> P6
     - lastDay validation removed -> P7
     - trace check removed -> P8
     - notes never pushed -> P9
     - main() always returns 0 -> P10
     - workflow `|| true` -> P11
     - workflow `--audit-level=high` -> P11
   - Every cell kills at least one mutant, so none is vacuous.
   - M2 is real: the frozen m2 script differs from the head script in one line only (`Object.freeze([])` -> `[]`), and the lane's jest run failed exactly P1 (judge log read).
   - The lane's red-first set was P1, P3, P9 and P10, as the kit required. Green was 11 of 11. All frozen sha256 values equal the kit's table.
4. **Is the picomatch advisory withdrawn, and does the audit pass without the exception?** YES. `gh api -X GET advisories/GHSA-fc5q-39xc-vjpf` gives `withdrawn_at` 2026-11-18T15:38:56Z. I ran CI's two commands on scratch lock-only copies:
   - BASE: npm rc 1, the NOTE plus four FAIL lines (the four ids), `production audit FAILED: 4`.
   - HEAD: npm rc 0, metadata total 0, `production audit passed (0 allowed by a dated exception)`, rc 0.
5. **What runs on the merge push?**
   - deploy-demo.yml lines 26-32 trigger on push to main with `paths-ignore` for `**.md`, `docs/**` and `tests/**`, so `package-lock.json` starts it.
   - Its `build` job is gated by line 53 (`vars.CI_DEPLOY_ENABLED == 'true' && ...`). Its `deploy` job is gated by line 91 (same variable, plus build success) and needs environment `demo` (line 95).
   - Variable reads: repository Actions variables total_count 0; organisation variables visible to the repository total_count 0.
   - The last three push runs of deploy-demo (768b7c1c, 2a6363b7, 1a8940d7) all concluded `skipped`.
   - Expected: the run starts and both jobs skip, so nothing deploys.
   - Also on the push: build.yml (lines 7-9, push to main; `npm ci` line 33 and `npm run verify` line 93, tests only), npm-audit.yml (lines 8-10) and gitleaks.yml (lines 32-33). deploy.yml is `workflow_dispatch` only (line 15).
6. **The PR's checks and CodeQL** are Tuesday's to read once the PR is open. The seat reported a local CodeQL run of rc 0 (NEW 0, KEPT 0, head 29 = base 29). I read that from STATUS and did not re-run it.

## Findings (ranked)
1. **LOW: main() is no longer tested with a non-empty list.**
   - FOUND: the BASE test drove `main()` through an ALLOWED line and a lapse (`late.json` at LAPSE_DAY -> 1). `main()` takes no list parameter, so with the shipped list empty, its ALLOWED print and its "N allowed" count are no longer exercised.
   - TESTED: the lapse and ALLOWED logic is still killed at evaluate() level (lapse mutant -> P4; ignore-list mutant -> P2). main()'s exit code is still killed (main-0 mutant -> P10).
   - HOW: I compared the diff of the test file and ran the mutant table above.
   - The loss is small and does not block. A follow-on could give `main()` an injectable list.
2. **LOW: the workflow text is stale.**
   - FOUND: `.github/workflows/npm-audit.yml` line 36 is still named `audit production deps (moderate+, one dated exception)`, and the comment on lines 37-41 describes the removed entry. Both are now false.
   - TESTED: P11 asserts the commands and the set +e/-e counts, not the name, so a rename is safe against it.
   - HOW: I read the file at beea079. The kit left this out of scope (`.github/**`), and the seat listed it as a candidate.
3. **INFO: minimatch 11.0.10 no longer supports Node 18.** It declares `engines` `20 || >=22`. Every runner and the image use Node 24, so there is no effect. HOW: the lock diff, Dockerfile line 2, and the workflows' node-version lines.
4. **INFO: ws is reported as extraneous after a production install.** With `--omit=dev`, `npm ls` reports `ws@8.23.1 extraneous` (devOptional, and only an optional peer of openai). The same shape was present at BASE; this change did not introduce it. npm audit still counts ws in the production tree, which is why 37g9 failed. HOW: the scratch install and `npm ls`.
5. **INFO: a critical advisory in dev dependencies, outside this lane.** A full `npm audit` (dev included) at the head still reports a critical in `cross-spawn` (GHSA-ghv9-86vm-4v8m). It is dev only, so it is outside the `--omit=dev` gate and this lane, and it is unchanged from BASE. It is for records. HOW: `npm audit --json` in scratch at both refs.

## FOR-RECORDS
The production-dependency audit on main went red because four advisories were published on 2026-12-01: GHSA-cf2h-pxjq-68xw, GHSA-c859-jr93-m5j4 and GHSA-hqmv-qgp3-jx75 in minimatch (the copy nested under readdir-glob, reached through archiver), and GHSA-37g9-w4hg-h9qr in ws (an optional peer of openai). All four are fixed by the lock alone: minimatch 11.0.10, ws 8.23.1, and minimatch's dependency @isaacs/nonrecursive-glob-match 1.1.0. package.json and its scoped override are unchanged. The dated exception for GHSA-fc5q-39xc-vjpf (picomatch <= 4.0.7) is removed because the advisory was withdrawn on 2026-11-18, not because a fix shipped. The exception list now ships empty and frozen. No exception was added. Still open for records: the stale workflow step name and comment, the remaining findings on the exception-mechanism ticket (the metadata cross-check and the unused `path` require), and the dev-only cross-spawn critical.

## Gate disclosure
- What I ran: GET only toward GitHub (under the NexusAI GH_CONFIG_DIR) and toward the npm registry (`npm view`). Read-only git verbs on the seat's clone (`cat-file`, `grep`). `npm audit` and `npm ci --ignore-scripts` only in my scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/g2427/`.
- One rule I did not keep: my probe script deleted its own temp folder (created by `mkdtemp` under the OS temp folder) with `fs.rmSync`. That is a delete of a file this gate created, not of any project or lane file, but the fence says never delete, so it is recorded here.
- Files I did not open: 3_Access_Keys, 4_Credentials (apart from GH_CONFIG_DIR) and Source_Documents.
- Searches under the project: the one recursive grep carried the three --exclude-dir flags; the rest were `git grep` on the clone at beea079.
