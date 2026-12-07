# VERDICT B2788 G1 (round 1 of 2): seat M193, Dependabot alert 14, minimatch override 11.0.8 -> 11.0.10

Reviewer: claude-opus-5-5, row G1. Read-only. GitHub GETs with the MPS GH_CONFIG_DIR at 03:58:52 AEDT 2026-12-08; `npm view` reads; local reads of the seat's out/ and logs/. The kit, the STATUS and the diff were each read whole.

## FOUND

- **Minor (process), STATUS "My own slips" section.** The seat used `cd` three times, against the kit's "No `cd`", and once ran a gh call with `HOME` still pointed at its own folder: the main re-read got a 404 and the commit in the same call went ahead anyway. Instrument: STATUS self-report, which I relay. No write came of either slip, and main was re-read (= S2) before the push. Nothing in the deliverable is affected. The kit discipline was broken.
- **Minor (kit defect), the kit's Step 6 and the m184 recipe.** gitleaks in `git` mode does not scan `package-lock.json`. Instrument: `logs/gitleaks-commit.log` reads "scanned ~257 bytes" for a commit that holds a 150339-byte lock, so I re-read and confirm the seat's FOR TUESDAY (2). The seat covered the gap by scanning the lock through `stdin` (rc 0, with a canary control at rc 1; relayed). The next kit should say this.
- **Info: base audit count.** The STATUS reports `total 1` on a cold npm cache and `total 7` on a warm one for the same single advisory, GHSA-3924-r96c-gp9w. Head reads 0 either way. I re-read: `logs/head-ci.log` says "found 0 vulnerabilities" and `logs/base-ci.log` says "1 low severity vulnerability". I did not re-run the warm-cache reading. This does not affect the verdict.
- **Info: records pointer drift.** The kit (PRIOR WORK) calls the "Alert 14 answers HTTP 404" entry C-207. The STATUS calls it C-211 at CLARIFICATIONS.md:3849. CLARIFICATIONS.md is not in the repo tree on main, and I did not find it at `<P>/CLARIFICATIONS.md`. Not resolved (see NOT TESTED).
- **Info: commit trailer and PR footer.** The commit carries a `Co-Authored-By: Claude Sonnet 5.5` trailer, and `pr-body.txt` ends with the Claude Code footer. Neither names a seat, brief or person. Keeping them is Tuesday's call at the squash.

No Blocker. No Major.

## TESTED (answers to the commission's questions)

1. **Q1 Scope. YES.**
   - Compare by GET 10e3ec3a...faebbe9f: status ahead, ahead_by 1, behind_by 0, exactly 2 files.
   - `web/package.json` changes +1/-1 at line 50 only, `"minimatch": "11.0.8"` to `"11.0.10"`, under the `@typescript-eslint/typescript-estree` override at :49. typescript-eslint is still 8.71.1 at :44. Head blob cbc091c56b9e.
   - `web/package-lock.json` changes +3/-3 at hunk @@1594, all in ONE entry, `node_modules/@typescript-eslint/typescript-estree/node_modules/minimatch`. The three changed fields are version, resolved and integrity. Head blob e4f55c8d97c9, base 0bcc262903a4.
   - Lock JSON parse of the base and head blobs, fetched by GET: 298 -> 298 entries, added [], removed [], changed exactly that one key. Its other fields (dev, license, dependencies) are equal. The new `resolved` is `https://registry.npmjs.org/minimatch/-/minimatch-11.0.10.tgz`, and no head entry resolves off registry.npmjs.org.
   - Non-ASCII lines in the head lock: 0.
2. **Q2 No vulnerable copy left. YES.**
   - Head lock minimatch copies are 3.1.5 (root), 5.1.9 (@redocly/openapi-core) and 11.0.10 (typescript-estree). None falls in `>= 11.0.6, <= 11.0.9`.
   - grep for `minimatch-11.0.[6-9].tgz`: head 0, base 1 (the control).
   - Alert 14 by GET now: state `open`, fixed_at null, minimatch, `web/package-lock.json`, development, range `>= 11.0.6, <= 11.0.9`, first patched 11.0.10, GHSA-3924-r96c-gp9w. It is the only open alert ([14]). Open PRs: 0. That is expected: the alert reads against the default branch, so it can only clear after landing.
3. **Q3 Registry. YES.**
   - `npm view`: 11.0.10 is a patch release of `minimatch` inside major 11 and is the `latest` dist-tag. It was published 2026-11-30, after 11.0.9 on 11-16 and 11.0.8 on 11-11.
   - Dependencies are identical to 11.0.8's (`brace-expansion ^5.0.12`, `@isaacs/nonrecursive-glob-match ^1.1.0`), and so are engines (`node 20 || >=22`).
   - The registry's `dist.integrity` for 11.0.10 (sha512-L3/cjhQ5...WQs9Tw==) equals the lock's new integrity byte for byte, and its tarball URL equals the lock's `resolved`.
4. **Q4 Base = head runs. YES.**
   - Re-read from the seat's JSON files (my own parse):
     - vitest: base 151 files / 1759 tests / 1759 passed / 0 failed, and head the same. 1759 name keys on each side. Lost 0, added 0, changed 0.
     - Playwright stub on: expected 263, skipped 17, unexpected 0, flaky 0 on both sides. By test identity lost/added/changed 0/0/0.
     - Playwright stub off (apioff): expected 162, skipped 1, unexpected 0, flaky 0 on both sides, 0/0/0.
   - Re-read from the logs:
     - `base-rc.txt` and `head-rc.txt`: every step rc 0 (ci, audit-prod, ls-minimatch, lint, vitest, e2e-stub, e2e-apioff, build, check-bundle, ls-prod).
     - audit-prod: "found 0 vulnerabilities" on both.
     - check-bundle: "dist: 8 files, 1114625 bytes; markers found 0/57" on both.
     - `npm ls minimatch`: base `11.0.8 overridden`, head `11.0.10 overridden`. 3.1.5 and 5.1.9 are unchanged.
     - The head vitest JSON paths are under `clone/web` and the base ones under `base/web`, so the runs were not mixed up.
   - Relayed, not re-derived: `vcompare.txt` (0,0,0, with its controls firing), the `diff -r` of the two dist folders, `npm ls --omit=dev` equal, and the claim that the working-tree files tested at head are the committed blobs. Size 150339 matches, and the STATUS says committed-lock checks equal Step 3's.
5. **Q5 Commit. YES.**
   - One commit, faebbe9f, whose single parent is S2 10e3ec3a.
   - Subject exactly `Raise the typescript-estree minimatch override to 11.0.10 (clears Dependabot alert 14)`, as the kit gives it.
   - Author and committer are both `Kam Kreiser <kamil.kreiser@datasec.com.au>`, which equals the checkout's `git config user.name` / `user.email` (read locally). This is the repo's configured identity.
   - The body names no seat, brief or person. Its only trailer is the Claude co-author line.
   - Ref `heads/b2784b/m193-minimatch-11-0-10` reads faebbe9f by GET. Main is still 10e3ec3a.

## NOT TESTED

- I did not re-run anything (no install, test, build or audit, by commission).
- Linux and hosted CI, and CodeQL. They need the PR, and the seat ran everything on macOS.
- The dotnet and python jobs. They are not touched by the two files.
- The warm-cache `total 7` base audit reading.
- The C-207 / C-211 numbering in CLARIFICATIONS.md (the file was not found at the checkout root or in the repo tree).
- The seat's gitleaks `stdin` scan, which is relayed.
- Alert 14 reading `fixed`, which is only possible after landing.

## HOW

- `gh api -X GET` for compare (with the patches), the contents of both lock blobs and the head package.json (raw), git refs for the branch and main, `dependabot/alerts/14`, the open alerts and open PRs, and the main commits for the identity baseline.
- `git hash-object` on the fetched blobs to check they equal the compare's shas.
- A python `-I` JSON diff of `packages`.
- `npm view minimatch@11.0.8|11.0.10` for dependencies, engines, integrity and tarball, plus `dist-tags` and `time`.
- A python parse of `out/{base,head}-vitest.json` and `out/{base,head}-e2e-{stub,apioff}.json`.
- Reads of `out/*-rc.txt`, `out/vcompare.txt` and `logs/*-{ci,audit-prod,lint,check-bundle,ls-minimatch}.log`, `logs/gitleaks-commit.log`.

The property holds: (a) to (d) are all MET. The findings are process and kit items only, and none blocks the PR.

GATE B2788-M193: GO WITH FINDINGS
