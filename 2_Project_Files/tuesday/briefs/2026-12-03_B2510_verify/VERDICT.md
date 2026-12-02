# B2510 G1 gate (code only), Security Composer seat C117: Dependabot alert 29

Reviewer: independent read-only G1 reviewer, Opus 5.5, round 1 of 2, 2026-12-03 (about 06:05 to 06:20 AEDT).
Subject: `datasecau/Datasec-Security-Composer` branch `b2509d/composer-minimatch-alert-29` = `67522b6e6512d04eb95d90dddfe134c1607e2159` on main `58ccf1343afd7550cbf320c4c02862276575c6bd`.
Scratch work (all of it): `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/da575ab9-626d-49b1-bc0d-7c488d4f1645/scratchpad/` (tarballs of base and head from `gh api -X GET .../tarball/<sha>`, host Node v24.22.2 / npm 11.19.1 from the drive-local toolchain, scratch HOME and npm cache). No docker, no write in the project, on GitHub or on Jira.

## BLUF
The diff is exactly THE PROPERTY. I reproduced the head lockfile byte for byte from the base with the kit's command, my own parse finds 0 minimatch copies in alert 29's range, the production tree is identical, the pin-move refutation holds, and lint is still a real gate at ESLint 10.16.0. The only findings are in the seat's evidence files (landing line uses relative paths; the PR body footer lacks the emoji), both corrected in `landing.txt` here. GO WITH FINDINGS.

## The read state (GET, at about 06:05)
- `git/ref/heads/b2509d/composer-minimatch-alert-29` = `67522b6e6512d04eb95d90dddfe134c1607e2159`; `git/ref/heads/main` = `58ccf1343afd7550cbf320c4c02862276575c6bd` (not moved); open PRs 0.
- `compare 58ccf134...67522b6e`: status ahead, ahead 1, behind 0; files exactly `package-lock.json` +97 -125 blob `d1b88edf6de573150aba844dc5d26647e67fd411` and `package.json` +0 -8 blob `7e6304c142dd19b84c3e6e044d7f9a2c17ad0872`.
- `commits/67522b6e`: one parent `58ccf134...`; author and committer `kamilDatasec <88359143+kamilDatasec@users.noreply.github.com>`.
- Whole-tree: `diff -rq` of the base and head tarballs names only `package-lock.json` and `package.json`.
- Alert 29 by GET: open, GHSA-cf2h-pxjq-68xw, `>= 11.0.0, <= 11.0.6`, first patched 11.0.7, development, transitive, `package-lock.json` (= FACT 2).

## (a) The diff equals THE PROPERTY. PASS
- FOUND: #127's squash `c2b231fada1a9a7d44c3e6a3f9ad733a12ab2b9b` has one parent `9c8d2cdb8a24046497739308f42b041bd7aec444`; `contents/package.json?ref=9c8d2cdb...` is blob `7e6304c142dd19b84c3e6e044d7f9a2c17ad0872` = the head manifest blob. The manifest is byte-equal to its pre-#127 form.
- FOUND: parsed base manifest minus `overrides` equals parsed head (True), key order equal (True); `diff` shows exactly the 8 lines of the block (and the closing-brace/comma shape), nothing else.
- FOUND (own python parse of both locks from the tarballs): top-level keys other than `packages` equal; changed set exactly 18 keys, the 18 of FACT 6(c) with the stated versions (added `node_modules/minimatch` 11.0.10; removed the three nested 11.0.1; changed `@eslint/config-array` 0.23.5 -> 0.23.7, `eslint` 10.10.0 -> 10.16.0, `@typescript-eslint/eslint-plugin/node_modules/ignore` 7.0.9 -> 7.0.17, eleven typescript-eslint packages 8.70.0 -> 8.74.0); every one `dev: true` on both sides where present; root `""` entry equal.
- FOUND: lock 11.0.10 integrity `sha512-L3/cjhQ5...WQs9Tw==` equals `npm view minimatch@11.0.10 dist.integrity` re-read now. `ignore@7.0.17` exists on the registry.
- TESTED (independent reproduction): base tarball's 12 manifests + base lock in scratch, head `package.json` dropped in, `npm update eslint typescript-eslint --package-lock-only --ignore-scripts --no-audit --no-fund` rc 0 -> lock blob `d1b88edf6de573150aba844dc5d26647e67fd411`, `cmp` against the committed head lock rc 0. The lock is npm-written, not hand-edited. Registry has not moved (`eslint@^10.10.0` -> 10.16.0, `typescript-eslint@^8.70.0` -> 8.74.0, minimatch latest 11.0.10).
- Side note, Info: `@isaacs/nonrecursive-glob-match` 1.1.0 (added by #127) is unchanged and still required by minimatch 11.0.10 (`^1.1.0`); `brace-expansion` 5.0.12 satisfies 11.0.10's `^5.0.12`. No orphan, no missing dependency.
- Severity: none.

## (b) No minimatch copy in alert 29's range. PASS
- FOUND: own parse (path suffix `node_modules/minimatch`, plus any entry whose `name` field is minimatch: 0 aliases): base 4 copies, three 11.0.1 in range; head 2 copies (`@redocly/openapi-core/node_modules/minimatch` 5.1.9, `node_modules/minimatch` 11.0.10), 0 in range.
- HOW: semver tuple compare against `>= 11.0.0, <= 11.0.6` from the alert re-read by GET.

## (c) Consumers and production tree. PASS
- FOUND: head consumers 4: `eslint` `^11.0.5`, `@eslint/config-array` `^11.0.5`, `@typescript-eslint/typescript-estree` `^11.0.1` (all resolve to hoisted `node_modules/minimatch` 11.0.10: no nested copy remains), `@redocly/openapi-core` `5.1.9` (its own copy).
- TESTED: `npm ls --package-lock-only minimatch --all` at head rc 0: `minimatch@11.0.10` under eslint, `deduped` under config-array and typescript-estree; at base rc 0 with three `11.0.1 overridden`.
- TESTED: `npm ls --package-lock-only --omit=dev --all` at base and head: rc 0 each, 163 lines each, `diff` after line 1 rc 0; 0 lines naming eslint or minimatch in the production tree.

## (d) Removing the override is the smaller correct change. PASS (FACT 5 not refuted)
- TESTED: on a scratch copy of base, both pins moved `11.0.1` -> `11.0.8` by a python replace (count 2), `npm install --package-lock-only --ignore-scripts --no-audit --no-fund` printed `up to date`, numstat 17/34 (= FACT 5); the lock then holds hoisted 11.0.8 plus `@typescript-eslint/typescript-estree/node_modules/minimatch` **11.0.1** (in range), and `npm ls minimatch --all` reports `invalid: "11.0.8" from node_modules/@typescript-eslint/typescript-estree` / `ELSPROBLEMS`. (The rc I echoed for the install was a pipeline's tail rc: I rely on npm's own output line, not that rc.)
- DERIVED: removing the block without updating the parents is not enough (FACT 6(b)); and the base parents (eslint 10.10.0 etc.) declared minimatch 10.x, which would reopen alert 28's range, so the parent update is required, not scope creep. NOT TESTED: the other pin forms of FACT 5 (`^11.0.8`, 11.0.10, npm 11.21.3, dedupe): one cheap refutation attempt was the brief's ask.

## (e) The new eslint 10.16.0 / typescript-eslint 8.74.0 under lint. PASS
- FOUND: seat logs `runs/base.log:10` and `runs/head.log:10` read `=== RC lint 0`, and the lint step prints nothing but the npm banner at both (0 problems, 0 warnings). Config `eslint.config.js` (unchanged) uses `js.configs.recommended` (`@eslint/js` not among the 18, so the recommended rule list is unchanged) and `tseslint.configs.recommended` (8.74.0 is a minor in-range bump).
- FOUND: the seat did NOT repeat the planted-violation control (STATUS "NOT RUN" says so; it was the drafter's host TRIAL). In-image evidence nonetheless exists: the whole vitest at head ran `packages/engine/test/purity-lint.test.ts` (5) and `w3r2-minor4-purity-lint.test.ts` (15), which call `new ESLint({cwd: repoRoot}).lintText(...)` against the project config with planted engine-purity violations: 20/20 passed at base and 20/20 at head (`runs/*_whole.json`). So the project's custom rules still fire under 10.16.0 in the Node 22 image.
- TESTED (my own control, host Node 24, `npm ci --ignore-scripts` of the head tarball rc 0, `added 303 packages`): `eslint --version` v10.16.0; a planted `apps/web/src/zz_planted.ts` (unused const, `any` param) -> rc 1, `@typescript-eslint/no-unused-vars` and `@typescript-eslint/no-explicit-any` errors; plant moved out, `eslint . --max-warnings 0` rc 0.
- Assessment: code that passed before still passes (0 problems at both); a rule loosening between minors cannot be ruled out in general, but the recommended sets and the project's purity rules demonstrably still fire. Lint is still a real gate. Severity: Info (seat skipped the plant; covered here and by the in-suite ESLint controls).

## (f) The content release. PASS
- FOUND by GET: compare files under `content/` count 0; `content/release-demo/CONTENT_HASH` blob `23cd95f58dd0ceabecac0c3f5796aeba9b0edd62` at base and head; `content/release-draft/CONTENT_HASH` blob `09d597c64f07d19c98aeb0859086499ea74300b7` at base and head.
- FOUND in seat logs: `content_check` / `demo_check` print the same `is current` lines with `5679855b...` and `5db37614...` at base (`base.log:663,666`) and head (`head.log:685,688`), rc 0 each. Production tree unchanged (c). The change cannot change what the demo serves; nothing is deployed.

## (g) The commit message. PASS
- FOUND: committed message (GET) equals `squash-subject.txt` + blank + `squash-body.txt` byte for byte (`cmp` rc 0). Every number in it matches the lock (versions, ranges, alert range, advisories). No person, ticket key, card, seat or brief number. Exactly one trailer, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, as the last line with a single trailing newline, the same form as #127's squash `c2b231fa...` (read by GET).

## (h) What remains UNPROVEN, and the seat's docker proofs
- Seat RC lines read raw (not the summary): `base.log` and `head.log` each: versions 0 (v22.23.2 / 10.9.8), lint 0, format_check 0, typecheck 0, build 0, vitest_whole 1, content_check 0, demo_check 0, hash_values 0, ls_minimatch 0, exercise 0, `RC=0`; Test Files `1 failed | 325 passed (326)` at both; exercise at head `FROM ... -> node_modules/minimatch 11.0.10 true false` x3 and `estree loads`. `testdb-base.log` / `testdb-head.log`: `Test Files 39 passed (39)` and `83 passed (83)` at both, heavy `rc=0` at both. Head and base `*_whole.json` both 3345 tests, the same 20 lint tests passed. The proofs are real. NOT TESTED by me: any docker run (fenced); I did not re-run vitest or test-db.
- UNPROVEN until the PR exists: hosted CodeQL default setup, `Analyze (javascript-typescript)` and `Analyze (csharp)` (0 runs exist for the branch head; JSON-only diff, so a new code-scanning alert is not expected, but only that run proves it). UNPROVEN until landing: Dependabot alert 29 reading `fixed` at main.

## Findings
1. **Minor** (evidence, `landing.txt`): the seat's merge line uses relative `--subject "$(cat squash-subject.txt)" --body-file squash-body.txt`; run from any other cwd it fails or reads the wrong file. FOUND by reading the file; TESTED: no (no merge run). HOW: corrected here with absolute single-quoted paths (the path holds `!`).
2. **Minor** (evidence, `pr-body.txt`): footer `Generated with [Claude Code](...)` without the emoji the attribution requires (the seat said so, ASCII rule). HOW: the body in this folder's `landing.txt` ends with the full footer; open the PR from that body.
3. **Info**: FACT 8's predicted `ls_minimatch` 1 -> 0 did not show in the image (rc 0 at base: npm 10.9.8 marks the copies `overridden`); the seat named it. I see the same with host npm 11.19.1 (`overridden`, rc 0). BACKLOG row 481 item (5) is not reproduced in the image; the records pass should say "cause removed", not "fixed a reproduced error".
4. **Info**: the seat skipped the planted lint control; covered by my host plant and by the 20 in-image ESLint purity tests (e).
5. **Info**: process disclosures by the seat (one `cd /`, one `docker ps` census outside heavy.sh, an uncaptured fetch rc) change no product byte; the pushed ref and blobs are verified by GET above.
6. **Info**: `cross-spawn` GHSA-ghv9-86vm-4v8m (critical) remains in npm audit; not a Dependabot alert here, not this lane.

## What Tuesday must read on the PR before landing
- The PR's head sha is `67522b6e6512d04eb95d90dddfe134c1607e2159` and files are exactly the two paths.
- Both CodeQL check runs (`Analyze (javascript-typescript)`, `Analyze (csharp)`) completed `success`, and 0 new code-scanning alerts on the PR.
- Main still `58ccf134...` (else re-check per A MOVED MAIN: mergeability and the two blobs).
- After landing: `dependabot/alerts/29` reads `fixed`.

GATE B2510: GO WITH FINDINGS @ 67522b6
