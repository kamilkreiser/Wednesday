PR 2302: GO WITH NOTES (at head 54e085b1b3a1700179a4b735c915b22bc4d4fb08; tier 1)

Gate 433 (tier 1, Opus 5.5), 2026-12-01 17:51 to 18:18 AEDT. Findings only: nothing was fixed, pushed, posted, commented, mailed, merged, or written to Linear or GitHub. The head did not move: it is the pinned 54e085b1b3a1700179a4b735c915b22bc4d4fb08 at all three reads.

**Pins** [R: `git ls-remote origin`, read-only, through the Blockchain checkout's own config]:
- 17:52:31 AEDT (before the first measurement), 18:11:34 and 18:17:04 AEDT (before this verdict):
  - refs/pull/2302/head = refs/heads/feature/ks-2395-advisory-bump-cross-spawn-706-ghsa-ghv9-86vm = 54e085b1b3a1700179a4b735c915b22bc4d4fb08;
  - develop = 013afdf5ed42a813cd3fb13ab30b1df1a4d58faf;
  - refs/pull/2099/head = 8967de8b17558890dc4ace2732cb8350768df601.
- Nothing moved. **develop did not move since the seat's cut** (013afdf5ed42 = the seat's base), so there is no moved range to check against a lock.
- The PR body was read at 17:56 and again at 18:11: byte-identical (`cmp` rc 0), 14629 characters, 220 lines, GitHub `updated_at` 06:51:48Z.

**BLUF.** The lock change is exactly what the PR says it is, and it does the job.
- 17 locks; only the cross-spawn and glob entries change; every new entry equals the registry. All 17 install clean.
- Legs 6 and 7 fail on develop and pass at the head, reproduced in my own trees.
- Neither package is loaded by any shipped entry, before or after.
- The cross-spawn 7.0.6 to 7.1.2 code change does nothing on a non-Windows host.
- **The minimatch-floor question is ACCEPTABLE.** glob 14.0.7 applies the `ignore` limit on minimatch 11.0.3. The probe was reproduced on the PR's own installs, and 11.0.5 gives the same results. The 11.0.3 to 11.0.5 diff touches nothing the fix calls.
- No Major or Medium finding. One Low (the body's GitHub Actions section is stale) and four Notes.

## FOUND

**G433-2302-1 (Low; the PR body's GitHub Actions section is stale; no CI failure was caused by this PR).** Where: PR body lines 194 to 200.
- **What the body says:** "`pr` (platform suites) and `PR Security Gates` were still running; their results are not recorded here".
- **What I read at 18:11 AEDT** [R: `api.github.com` check-runs and runs for the head sha; job logs through `gh api .../jobs/<id>/logs`]:
  - **`PR Security Gates (KS-168)` (run 46593366677) FAILED** at step 12, "shell suites: 123 passed, 7 failed, 4 skipped (of 134)": six `Blockchain/Dev/scripts/__tests__` suites and one systemTest package_format_gate case (a SIGTERM timing case). The logged causes are the job's environment: "tsx not installed … run: npm ci" (3 hits), "packages/shared is not built", a jq-link suite. That job runs no root `npm ci`, and its log names cross-spawn, glob and minimatch 0 times.
  - **`Security Scanning` / `Dependency Audit` FAILED** at step 7: "tests 75, pass 68, fail 7", `ERR_MODULE_NOT_FOUND` for `semver` from `scripts/audit/audit-locks.mjs` (the workflow never installs `scripts/audit`). Its step 6 read "4 distinct advisories reported, 5 baselined.". The body reports this one correctly.
  - **`pr` (run 46593367157):** `build / Build + push platform images (fresh)` **succeeded** (06:48:59Z to 07:09:53Z), so the images built on CI at this head; `Migration behaviour (KS-667)` succeeded;
    - read again at 18:14 AEDT, three platform suites had FAILED, each on its harness or environment, none on a lock:
      - `Akto suite (PR)`: "REFUSED: config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.49.1 (KS-2266, mandatory)";
      - `Playwright suite`: the static gate stopped at "systemTest/oxlint is not installed";
      - `Performance suite (k6 smoke)`: logins answered HTTP 401, which the log attributes to unseeded accounts (`ALLOW_DEFAULT_SEED_PASSWORDS` / `ENABLE_DEMO_SEED` unset).
    - `Schemathesis suite` **succeeded** (07:09:56Z to 07:16:59Z, read 18:17 AEDT); the `pr` run concluded failure.
  - **Success:** `PR — Lockfiles` (clean-room OK for every standalone lock), `pr-premerge-ack` ×2, `Linear ticket present` ×2, `Secret Detection`, `Infrastructure Security Scan`, `Security Summary`.
- **No CI baseline on develop:** the develop push run at 013afdf5ed42 (46332210637) concluded failure with no steps run, so "not caused by the PR" rests on the logged causes.
- **Smallest change:** one body PATCH paragraph quoting these conclusions and their logged causes, plus the image build success. **It does not block:** every failure names a harness, environment or pin cause outside the 17 locks. The PR touches no `systemTest/` or `.github/` file.

**G433-2302-2 (Note; THE minimatch FLOOR question: ACCEPTABLE).**
- **The behaviour** [R: `_work/probe.cjs` run on five installs]. Files a b c; `ignore: '{a,b,c}'`; then `braceExpandMax: 1`. The results:

  | Install | glob | minimatch | no ignore | ignore, default max | ignore, max 1 | control: pattern `{a,b,c}` with max 1 |
  |---|---|---|---|---|---|---|
  | develop anchoring lock | 14.0.3 | 11.0.3 | [a,b,c] | [] | **[]** | [a] |
  | PR anchoring lock | 14.0.7 | 11.0.3 | [a,b,c] | [] | **[b,c]** | [a] |
  | PR nft-certificate lock | 14.0.7 | 11.0.3 | [a,b,c] | [] | **[b,c]** | [a] |
  | probe at 14.0.6 | 14.0.6 | 11.0.3 | [a,b,c] | [] | **[b,c]** | [a] |
  | probe at the declared floor | 14.0.7 | **11.0.5** | [a,b,c] | [] | **[b,c]** | [a] |

  - A no-brace control (`ignore: ['a','b','c']` with max 1) gives [] on all five.
  - The PR-lock installs' minimatch entry is `resolved` minimatch-11.0.3.tgz with `integrity` sha512-iny/40PE…Ca8Nw==, equal to the PR lock's own entry and to the registry.
  - The seat's result (14.0.3 gives [], 14.0.7 gives [b,c]) reproduces exactly.
- **(a) The code** [R: `npm pack` tarballs, `diff -u` of src and `diff -r` of the package trees]:
  - glob 14.0.3 to 14.0.7 changes three src files. `src/ignore.ts` adds `braceExpandMax = 10_000` to the minimatch options of every ignore pattern and escapes the root with `magicalBraces: true`; `src/walker.ts` adds the option type and a lazily registered abort listener; `src/glob.ts` fixes a typo.
  - **minimatch 11.0.3 already has both features that path needs:** `dist/esm/index.js:95` `expand(pattern, { max: options.braceExpandMax })` and `dist/esm/escape.js:13` `magicalBraces`.
  - `diff -r` of 11.0.3 and 11.0.5 differs only in `index.*`, README and package.json (`escape.js` identical). The 272-line `index.js` diff (read whole) makes the `**/..` split throw a RangeError instead of stopping silently, matches numeric `{lo..hi}` ranges of 100+ values instead of expanding them, and rewrites the second-phase dedupe. package.json: nonrecursive-glob-match `^1.1.0`; engines drop Node 18. None of this is what the glob fix calls.
- **(b)** Behaviour at the floor 11.0.5 is the same as at 11.0.3 (table, last row).
- **(c) Other paths to glob options** [R: `/usr/bin/grep -rIl` over the head tree, excluding node_modules, dist and .git]: 0 files import or require `glob`, `rimraf`, `cross-spawn`, `execa` or `foreground-child` (controls: `express` 650, `child_process` 91). glob 14.0.7's consumers are rimraf 6.0.1 (via the blockfrost openapi package), which calls glob only when given `options.glob`, and in the root node-pg-migrate, which passes `ignore` only under `useGlob`. The `migrate*` scripts pass no `--use-glob`; the 16 `useGlob|ignorePattern` hits are lint configs and their tests.
- **(d) Judgement: ACCEPTABLE.**
  - The fix takes effect on the installed 11.0.3.
  - No advisory lists minimatch 11.0.3 today [R: the feed's `affects` query for minimatch 11.0.3 gives 0; the newest minimatch id, GHSA-g3hv-75wg-m249, is `>= 7.0.0, < 11.0.1`].
  - The follow-up is named in plain words at body line 45: "the `minimatch` override floor lets a package run below the range it declares".
- **Context the body does not give: the override's reach is wider than glob 14** [R: `_work/ranges.cjs`, semver over every parent range in the 17 head locks; controls `^11.0.5`/11.0.3 false, `^11.0.1`/11.0.3 true]. The one minimatch 11.0.3 already sits under parents declaring `^10.2.x` (eslint and its config-array, typescript-estree, readdir-glob) and `^3.x` (test-exclude, jest's glob 7.2.3). That predates this PR. The follow-up is the override as a whole, not only glob's floor. No ticket for it exists [C: seat HANDOVER "nothing filed beyond KS-2395"].
- **glob 14.0.6 instead?** [R: `npm view`] 14.0.5, 14.0.6 and 14.0.7 all declare `minimatch ^11.0.5`, so no patched 14.x avoids the floor. 14.0.6 to 14.0.7 changes only `walker` (38-line src diff), and 14.0.7 is the `v14-legacy` tag. 14.0.6 would have been a one-file-smaller step with the same floor. Not a finding.
- **Why it does not block:** the advisory's fix is in effect (measured), nothing in the repo reaches glob options (measured), and the floor gap is part of a wider override that predates this PR.

**G433-2302-3 (Note; the title form).** Where: PR title.
- The title is "KS-2395: lock-only bump, cross-spawn 7.1.2 and glob 14.0.7, to pass audit legs 6 and 7". It starts with the ticket key, as the seat's brief asked.
- On develop, 15 of the 15 latest first-parent subjects start `Refs KS-NNNN:` [R: `git log --first-parent -15`]. Gate 350 recorded that a merge kit asserts `Refs KS-…:`.
- I found no Secuura merge kit in a bounded search (`fleet/` and `briefs_staged` names and text, the gate 350 folder): **NOT ESTABLISHED** whether one asserts the prefix today.
- CI `Linear ticket present` passed twice on this title.
- **Smallest change, if the merge seat's kit wants it:** retitle to `Refs KS-2395: …` at merge. Whether Linear's branch link moves KS-2395 on merge: NOT ESTABLISHED (the READY flags it too).

**G433-2302-4 (Note; two body wordings, true but loosely framed).**
- **(a) Line 20:** "1511 of the 1954 root-lock entries carry no `resolved`". At develop [R: JSON parse], 1511 is the count over the **1921** `node_modules/` keys; over all 1954 keys it is 1543. The numerator and denominator come from different sets.
- **(b) Line 9:** GHSA-ghv9 is given as "from 7.0.0 up to 7.1.0". The advisory also covers `< 6.0.7`. My census finds no cross-spawn below 7 in any of the 47 locks, so nothing is missed.
- Neither changes a conclusion.

**G433-2302-5 (Note; the mobile lock).**
- `Blockchain/Dev/mobile/secuura-app/package-lock.json` is byte-identical at base and head (sha256 96939e69…) and keeps `cross-spawn` 7.0.6 (prod flag) [R: census].
- It is not in the 17-lock union. Leg 7 excludes it by name (KS-1981, expires 2027-01-01) [R: the audit-locks line]. Body line 208 states it.
- Not a "vulnerable copy left in a union lock".

No finding against: lock integrity, markers, the census, integrity and source, the 17 installs, the audit legs, the hook's legs 5 to 7, reachability, the cross-spawn diff, the two suites I ran, merge-tree, the self-hold rule, the DOCS sentence, or the stale-baseline sentence.

## TESTED

**Q1 Subject and diff shape** [R: my own full clone, `_work/lockdiff.py`, `_work/q1extra.out`]:
- **One commit**, parent 013afdf5ed42 (= develop = merge-base); author and committer kksecura, 2026-12-01T17:22:38+11:00; trailer `Co-Authored-By: Claude Sonnet 5.5`. It is the seat's 54e085b1b3a1: no develop merge, no amend after mail 05.
- `git diff --name-only develop...head`: exactly the 17 paths, 0 non-lock paths. `--numstat`: 3 3 on 14, 4 4 on anchoring and nft-certificate, root 11 9. Control: a lock with planted edits gives 4 4 (`git diff --no-index --numstat`), so the instrument moves.
- Blob sha256 equal at base and head: root, anchoring, nft-certificate, mcp-server and originate `package.json`; `scripts/audit/audit-baseline.json` d6e7f1ed1175cec9… (= body line 83); `.githooks/pre-push`; the test-discipline SKILL.md.

**Q2 Each lock touches only the target entries** [R: `_work/lockdiff.out`, a JSON structural diff of all 17 locks at base and head]:
- lockfileVersion 3 to 3 in all 17; top-level keys 0 differ; `packages` counts equal (root 1954 = 1954); 0 keys added, 0 removed.
- **Changed entries:** `node_modules/cross-spawn` in the 14 plus root. `node_modules/glob` in anchoring and nft-certificate (prod). Root `node_modules/node-pg-migrate/node_modules/glob` (dev) and `node_modules/rimraf/node_modules/glob` (prod).
- **Fields:** cross-spawn {version, resolved, integrity}; glob also `dependencies.minimatch` `^11.0.2` to `^11.0.5`. The root cross-spawn entry had no `resolved` at base (hence 11 9). Every changed entry's `dependencies` and `engines` equal the registry packument.
- dev/peer/optional/devOptional/libc/os/cpu/bin/license are unchanged on every touched entry; platform-marker counts are equal per lock (root 137 to 137).
- **TOTAL PROBLEMS 0.** Five planted controls on the root lock are each caught: another entry's version, an `os` marker, a wrong integrity, an added key, and a reverted glob `dependencies`.
- **Census** [R: `_work/census.out`, every tracked `package-lock.json`, 47/47 parsed]. Planted controls are caught: a nested copy, cross-spawn 6.0.6, glob 14.0.5 at the edge; cross-spawn-async and globby are ignored.

  | Ref | cross-spawn rows | vulnerable | glob rows | vulnerable |
  |---|---|---|---|---|
  | develop | 16 (7.0.6 ×16) | 16 in 16 locks | 13 (7.2.3 ×7, 14.0.3 ×4, 13.0.0, 10.5.0) | 4 in 3 locks |
  | head | 16 (7.1.2 ×15, 7.0.6 ×1) | **1: mobile only** | 13 (14.0.7 ×4, the others unchanged) | **0** |

  The develop row reproduces the 16 and the 4 (the control). minimatch is 11.0.3 alone in the root, anchoring and nft-certificate at both refs.

**Q3 Integrity and source** [R: `npm view` at 17:53 AEDT; `npm pack` tarballs; `openssl dgst -sha512`]:
- cross-spawn 7.1.2: sha512-8BPK2r+s…EOgPg==.
- glob 14.0.7: sha512-ob8P0Vby…OGVJw==.
- In each case the registry `dist.integrity`, the lock entry, the `npm pack` integrity and the tarball's own sha512 are equal. Each lock's `resolved` is `https://registry.npmjs.org/<pkg>/-/<pkg>-<v>.tgz` = `dist.tarball`.

**Q4 Install from each changed lock** [R: `_work/q4.py`, `_work/q4_head.out`; Node v26.8.1, npm 11.19.0; own npm cache]:
- **Method:** 16 isolated member copies (package.json + lock only, no root above). The root came from a `git archive` copy of `Blockchain/Dev`, with its `.npmrc`.
- **17 of 17:** `npm ci --ignore-scripts` rc 0 (root "added 1793 packages"), and the lock byte-identical to the head blob afterwards.
- `npm ls cross-spawn glob minimatch --all`: rc 0 in all 17; 0 invalid or missing. The on-disk union holds cross-spawn 7.1.2, glob 14.0.7 and 7.2.3, and minimatch 11.0.3 only. **0 copies of 7.0.6 or 14.0.3.**
- glob 7.2.3 appears in root, governance and originate (jest), outside the advisory range.
- Six more Dockerfile-route installs (mcp-server and nft-certificate at both refs, originate and anchoring at head) left each lock unchanged (`cmp` rc 0).

**Q5 Audit legs, reproduced** [R: `_work/legs.sh`; fresh git worktrees of my clone at each ref; root `npm ci --ignore-scripts` and `scripts/audit` `npm ci --ignore-scripts` first]:

| Leg | develop 013afdf5 | head 54e085b1 |
|---|---|---|
| `audit:contract` | rc 0, tests 75, pass 75, fail 0, skipped 0 | rc 0, 75/75 |
| `audit:gate` | **rc 1**: "6 distinct advisories reported, 5 baselined." and "FAIL — 2 NEW advisories not in the baseline:" with ghv9 and qxr8 | **rc 0**: "4 distinct advisories reported, 5 baselined.", "OK — no advisories outside the triaged baseline." |
| `audit:locks` | **rc 1**: "45 standalone lockfiles (47 tracked … = 45 …), 1629 distinct packages pinned — 5 advisories match, 3 already baselined." and FAIL: cross-spawn in 14 locks, glob in 2 | **rc 0**: "… 1629 distinct packages pinned — 3 advisories match, 3 already baselined.", "OK" |
| ghv9 / qxr8 occurrences (gate / locks) | 2/1 and 2/1 | 0/0 and 0/0 |

- Not "0 checked": the head leg 7 checked 45 locks and 1629 packages.
- The CLEANUP line (GHSA-gcqx-w48m-w2h4, KS-1707) prints on both sides with rc unaffected, so it is advisory only.
- **The head's pass depends on no row for these ids.** The baseline names cross-spawn, glob or minimatch 0 times (control: deepmerge 3). The pass rests on the same 4 pre-existing rows develop uses.
- **First-attempt harness fault, declared:** my first run used `git archive` trees, where `audit:locks` rc 3 "corpus could not be established" (it lists locks with git). I re-ran in worktrees. The figures above are from the worktree run only.
- **The hook:** `.githooks/pre-push` calls `scripts/preflight/preflight.sh`, whose legs 5 to 7 (lines 416 to 537) run `audit:contract` against `expected-case-count` 75, `audit-gate.mjs` and `audit-locks.mjs`: the scripts I ran. The seat's `push/real1/push.out` (push.rc 0) holds the same three lines as my head column, and line 4425 reads "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed."

**Q6:** G433-2302-2.

**Q7 Reachability** [R: `_work/walkhook.mjs` + `_work/walk.py`; the synchronous `module.registerHooks` resolve hook, which sees import AND require, plus a CommonJS-cache scan]:
- Dockerfile-route builds (shared built and linked, all rc 0); each entry ran 6 s with NODE_ENV=development and placeholder settings (with production settings each exited at its config check first).

| Load | resolved | CJS cache | cross-spawn | glob | rimraf |
|---|---|---|---|---|---|
| mcp-server `dist/http-server.js` (Dockerfile CMD), head (log "listening on port 7890") | 777 | 716 | **0** | **0** | 0 |
| mcp-server `dist/http-server.js`, develop | 777 | 716 | 0 | 0 | 0 |
| mcp-server `dist/index.js` (stdio), head | 349 | 167 | 0 | 0 | 0 |
| originate `dist/index.js` (CMD), head (ran to its Prisma-client message) | 1276 | 1233 | **0** | 0 | 0 |
| anchoring `dist/index.js` (CMD), head | 1093 | 1070 | 0 | **0** | 0 |
| nft-certificate `dist/server.js` (CMD), head / develop | 1117 / 1117 | 1053 / 1053 | 0 | **0** | 0 |
| [control] SDK `client/stdio.js`, import / require | 116 | 12 / 111 | **12** | 0 | 0 |
| [control] `require('cross-spawn')` in originate | 15 | 12 | **12** | 0 | 0 |
| [control] rimraf, import (anchoring) / require (nft-certificate) | 27 | 0 / 17 | 0 | **1 / 2** | 16 / 32 |

- The body's table (lines 156 to 162) agrees on every 0. Its module counts differ by tens because its instrument differs (runner trees with `--omit=dev`, network blocked).
- **No repo code passes glob `ignore`** (Q6c). **No spawn of a `.bat` or `.cmd`:** 0 spawn/exec/execFile/fork call lines name one (control: 109 files with such calls). The two `.bat`/`.cmd` literals are `packages/shared/scripts/require-vitest.cjs:14` (a test helper choosing `vitest.cmd` on win32, which loads no cross-spawn) and the `api-gateway` proxy extension blocklist.
- **No Windows target:** every Dockerfile `FROM` is node:24-alpine, nginx-alpine, alpine, pgbouncer or k6; `.github` has 0 `windows-` runners (control: 50 `runs-on:`).
- **cross-spawn 7.0.6 to 7.1.2** (`diff -ru lib/`, 266 lines, read whole; `index.js` and `enoent.js` identical): every changed function (`parseNonShell`'s quote strip and batch detection, all of `escape.js`, `resolveCommand`'s PATHEXT, `readShebang`'s close-in-finally) is reached only after `if (!isWin) return parsed`. **On Linux and macOS nothing changes** beyond two regex constants built at load; the new `"prepare": "husky"` does not run for a registry install. Nothing the MCP SDK server or Prisma paths run loads cross-spawn (walk above).

**Q8 Suites** [R: Dockerfile-route isolated copies, Node v26.8.1, `npm test`]:
- nft-certificate: 39/39 files, **248/248** tests, rc 0, at develop AND head.
- mcp-server: 18/18 files, **214/214**, rc 0, at both. `tsc --noEmit` rc 0, 0 lines, at both (no planted control).
- **My harness fault, declared:** the first mcp-server run read 209/214 at both refs because I had not copied `Blockchain/Dev/MCP Deployment/`, which the KS-1410 test reads (ENOENT). With it copied: 214/214. The seat's figures reproduce.
- **The seat's open items** [C, read in its evidence, not re-run]: anchoring 891/892 fails on the same test at both refs (`threadTokenMint.test.ts`, "Could not serialize the data: Error: Unsupported type"; `rootarm_before` and `rootarm_after`, `tools/root_arm_s152.py`). api-gateway, billing and originate are identically red at both refs in standalone copies (`suites_before.out` / `suites_after.out`) and green in the root arm. api-gateway's base root run was red without a locale and 2550/2550 with one, as body line 144 says.
- NOT run by me: the other 11 packages' suites and the root arm (the seat's ratios stand as [C]).

**Q9 Body and ticket** [R: the body via urllib; `_work/gh/pr2302_body_1.md`]:
- Test Evidence present and dated, with the Node line. The PREFLIGHT line is quoted verbatim (body line 187 = push.out line 4425). NOT covered names live clients, image builds, deploy, skipped legs, the mobile lock, package code not read, Windows hosts and Node 24.
- **Self-hold regex: 0** (control 1). Close words 0 (control 1). Checkbox lines 0 (control 1). At-signs 0.
- **DOCS** (line 216) says what the escape clause asks: SKILL.md lines 483 to 484 at base read "If a change genuinely does not affect either doc, **say so explicitly and why**".
- **The minimatch-floor sentence:** lines 26 and 45. **The stale-baseline sentence:** line 104.
- Body numbers = the seat's evidence: the 13-row table = `suites_before.out` / `suites_after.out` line for line; the root-arm table = `rootarm_after.log` and `rootarm_before_apigw.log`; CI 68/75 = the job log; legs = my reproduction.
- **Code sentences:** line 209 says the packages' code was not read except a text search of minimatch and the probe. Every behaviour sentence in the body is backed by the probe, a lock read or a measurement. None describes package code beyond that (see G433-2302-4 for wording).
- **Title:** see G433-2302-3.
- **KS-2395** [C: the seat's `evidence/ticket_KS-2395_readback.json` and `mail/ticket_body.md`; NOT read live (see NOT TESTED)]: In Progress, priority 1, branchName = the PR branch. Its scope ("lock-only bump, cross-spawn to 7.1.x and glob to 14.0.6 or later"; done when legs 5, 6 and 7 pass on the PR head) matches the PR.

**Q10 Merge-tree** [R: `_work/mergetree.sh`, `_work/mt_dependabot.out`; `--write-tree`, in my clone only]:

| Merge | rc | Result |
|---|---|---|
| develop × head, both orders | 0 | tree e1e8a665026e: 17 paths from develop, **0 from head** |
| planted conflict (develop + root cross-spawn `version` set to 7.0.5) × head, both orders | **1** | CONFLICT in the root lock |
| survive (develop + an unrelated root-lock line) × head | 0 | the planted line and the PR's cross-spawn 7.1.2 and glob 14.0.7 all present |
| PR 2099 (8967de8b1755; root and governance locks) × head, both orders | 0 | tree d356545af736: valid JSON, cross-spawn 7.1.2 only, glob 14.0.7 only |

- **Open PRs** [R: GitHub API, 14 open, 0 file-list errors]: 12 touch the root lock (2302, 2099 and Dependabot 575, 635, 639, 649, 945, 946, 947, 948, 949, 1965). No other open PR touches any of the 16 standalone locks except 2099 (governance).
- Dependabot × head, both orders: rc 0 for 635, 639, 945, 946, 947 and 1965. rc 1 for 575, 649, 948 and 949, **each with the same conflict against develop alone** (575 in `kyc/package.json`; 649, 948 and 949 in the root lock). These are pre-existing and not caused by this PR.

**Q11 Beyond the questions:**
- **Advisory feed** [R: `api.github.com/advisories`, 18:11 AEDT]: `affects` gives 0 for cross-spawn 7.1.2, glob 14.0.7, minimatch 11.0.3 and 11.0.10 (controls: 7.0.6 gives ghv9, 14.0.3 gives qxr8). Both ids are unchanged and not withdrawn.
- **Dist-tags** [R]: cross-spawn `7x` = 7.1.2 (`latest` 8.0.0); glob `v14-legacy` = 14.0.7 (`latest` 15.0.0).
- **Ranges** [R: `_work/ranges.cjs`]: every cross-spawn parent range admits 7.1.2 (eslint `^7.0.6`, execa `^7.0.3`, foreground-child `^7.0.6`, the MCP SDK `^7.0.5`). glob 14.x sits under rimraf `^11.0.0` and node-pg-migrate `~11.1.0` only through the existing glob override, as at base (14.0.3). minimatch 11.0.5 needs node `20 || >=22`, irrelevant on node 24 but worth carrying into the override follow-up.

## HOW
- **Clone:** `/private/tmp/g433/clone` (`git clone --no-local --no-checkout` of the Blockchain checkout; not shallow; no promisor; push URL `DISABLED`). Refs fetched into `refs/gate/*` of my clone only. Worktrees `wt-base` and `wt-head` (porcelain 0 at the end). Copies `iso-*`, `bld-*`, `probe-*`, `legs-*`; tarballs and npm cache under `/private/tmp/g433`.
- **GitHub:** GET only, through python urllib and `gh api` with the Blockchain gh config (kksecura). No dispatch or re-run.
- **Leftovers in my clone only:** two unreferenced plant commits (02776f5691a3 conflict, 91c9cab78bd1 survive), never pushed.
- **Writes outside the gate folder** (scratch under /private/tmp excepted):
  1. About 10 npm debug logs in `~/.npm/_logs`, timed 07:05Z, from the suite and `npx tsc` runs where I had not set the cache directory.
  2. The walk ran four service entries for 6 s each without a network block. anchoring held a placeholder Blockfrost id and may have sent requests that the provider rejects; mcp-server bound port 7890 for 6 s. I made no other contact.
  3. Nothing was written under `/Volumes/DevMASTER/!CODING/` (read verbs only: ls-remote, show, cat and grep of the seat's record).

## NOT TESTED
- **KS-2395 live on Linear:** the key is in `Blockchain/4_Credentials/.env`, which this commission bars me from opening. The ticket is read from the seat's own readback [C].
- **The Akto, Playwright and k6 suites' own results:** they failed before testing (G433-2302-1), so CI gives no reading of them for this head. Also not run by me: Node 24, image builds of my own (CI built them), deploy, a live client, hook legs 3, 4 and 8.
- **Suites** other than mcp-server and nft-certificate; the root-installed arm.
- **Merge-tree** against Seat C's local unpushed 9cef0f71853c.
- **The glob `dist/` line diff** (src read; the dist file list matched). The frontend bundles.
- **A merge kit's title rule** (none found).

## RULED BY KAM, NOT YET IN AN ARTEFACT
(none known to this gate)

## PROVENANCE
- COMMISSION.md (whole), COMMISSION.md.pre-fill (diff), DRAFTER-REPORT.md | read 2026-12-01
- gate 350 commission.md and verdict.md (both whole) | read 2026-12-01
- brief `fleet/briefs_staged/2026-12-01_seatS152_cross_spawn_glob_bump.md` (whole) | read 2026-12-01
- Seat S 152nd record: DECLARED, HANDOVER, mail 03 05 06 07 08, both licences, title, ticket texts; evidence suites, rootarm, mk_iso, iso rc files, ticket readback; push.out (grep) | read 2026-12-01
- ls-remote pins 17:52:31, 18:11:34 and 18:17:04 AEDT | read 2026-12-01
- GitHub: pulls/2302 (twice), files, check-runs (three reads), runs, jobs for 46593366859, 46593366677, 46593367157, 46593366741 and develop run 46332210637; job logs 142456394318, 142456393068, 142456393684, 142465606783, 142465606763, 142465606705; open PRs; advisories | read 2026-12-01
- npm registry: `npm view` and `npm pack` for cross-spawn 7.0.6 / 7.1.2, glob 14.0.3 / 14.0.5 / 14.0.6 / 14.0.7, minimatch 11.0.3 / 11.0.5, dist-tags and times | read 2026-12-01
- my measurements: `_work/` lockdiff, census, q4, legs2_*, probe, walk2, suites, mergetree, mt_dependabot, ranges, adv | read 2026-12-01

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-01 18:17 | the pins at all three reads match line 1; G1 (Low) is a stale body section, with every CI failure traced to a logged harness, environment or pin cause and Schemathesis green, so it is consistent with GO WITH NOTES; my 209/214 first run is declared as my own harness fault and only the 214/214 re-run is quoted; KS-2395 is carried [C], not read live, as stated in NOT TESTED.
