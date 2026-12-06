PR 2304: GO WITH NOTES (at head 1443f70e7166e4d468b10be16ad56eca73b0c0ed; tier 1)

Gate 434 (tier 1, Opus 5.5), 2026-12-06 15:44 to 16:00 AEDT. Findings only: nothing was fixed, pushed, posted, commented, mailed, merged, or written to Linear or GitHub. The head did not move: it is the pinned 1443f70e7166e4d468b10be16ad56eca73b0c0ed at both reads.

**Pins** [R: `git ls-remote origin` through `Blockchain/2_Project_Files`, read-only]:
- 15:45:06 AEDT (before the first measurement) and 15:58:14 AEDT (before this verdict): develop = 1d4c4cfe78f30fcca7f1da65f9a20cd3368deebd; refs/pull/2304/head = 1443f70e7166e4d468b10be16ad56eca73b0c0ed; refs/pull/2099/head = 8967de8b17558890dc4ace2732cb8350768df601. Nothing moved. **develop has not moved since the seats' cut**, so there is no moved range.
- PR body read at 15:46:26 and 15:58:24 AEDT: byte-identical (`cmp` rc 0), 12958 characters, 193 lines, `updated_at` 04:39:07Z, state open, not merged.

**BLUF.**
- The 17 locks move only the licensed entries, and every new entry equals the registry and its tarball. All 17 install clean and stay byte-identical. The three manifests do not drift under `npm install --package-lock-only`.
- Legs 6 and 7 fail on develop (14 distinct / 10 new; 13 match / 10 new) and pass at the head (4/5 OK; 3/3 OK), reproduced in my own worktrees. No baseline row covers any of the ten.
- **Census: none of the ten advisories remains in any of the 46 non-mobile locks.** The untouched mobile lock still holds four of the ids (G434-2304-8).
- **THE KNOWN BREAK (test-exclude under glob 14.0.7) is ACCEPTABLE** (G434-2304-2). No configured test, build, coverage or CI path loads it. Its only use, jest's babel coverage provider, is **already broken at develop** (it crashes there too, with a different error and the same failure counts). Kam's card named exactly this risk.
- **I found two more glob-7-API consumers** that break under glob 14 (`jest/reporters` threshold globs, and jest-runtime's not-found hint). Each is unreached or was already broken at develop (G434-2304-1, Note).
- **CI: the image build FAILED on this head**, on an Alpine package that no longer exists (`postgresql16-client`). That is environment, not this PR, but it will hit every PR that builds originate or migrations (G434-2304-3).
- No Major or Medium. Two Lows (a stale body CI section; the KS-1894 follow-up line not yet in the artefact trail) and six Notes.

## FOUND

**G434-2304-1 (Note; two more glob-7-API consumers break under glob 14.0.7, each unreached or already broken at base).** Where: root, governance and originate head locks: `node_modules/jest/reporters` 29.7.0 and `node_modules/jest-runtime` 29.7.0 (both declare glob `^7.1.3`).
- **The call shape** [R: `_work` probe `q6/shapes.cjs` on my head installs, controls at develop]. Under glob 14.0.7, `require('glob')` is an object with `__esModule: true` and **no `default`**. So `_interopRequireDefault(require('glob')).default.sync(...)` throws "Cannot read properties of undefined (reading 'sync')".
  - `jest/reporters/build/CoverageReporter.js:374` makes this call for `coverageThreshold` groups.
  - `jest-runtime/build/helpers.js:109` makes it for the "However, Jest was able to find" hint.
- **Reach.**
  - **reporters:** no `coverageThreshold` anywhere in the tracked tree [R: `git grep -i coverageThreshold`, 0 hits; control `coverageProvider` 3 hits]. Unreached.
  - **jest-runtime:** reached by tests. In originate's v8 coverage run the instrumented `require('glob')` recorded `glob.default (read: undefined)` 2 times. The call sits inside `try {} catch {}` (`helpers.js:130`), so the hint comes back empty and no test changes (3898/3898).
- **At develop both paths were already broken:** glob 7.2.3 on the overridden minimatch 11 throws `charAt` on every `glob.sync` (KS-1894). My spy recorded `glob.sync` called 2 times in the same originate coverage run, swallowed the same way.
- **Net effect:** no consumer that worked at base breaks. `jest-config`'s `glob.sync` (projects globs) goes from throwing to working.
- `rimraf` 2.7.1 (governance top level, root under ts-node-dev) calls `glob(p, opts, cb)` only when `glob.hasMagic(p)` is true (`rimraf.js:70` to `77`). At head that call throws "glob is not a function". ts-node-dev passes its own cache directory, which has no magic. `rimraf.sync` (`:288`) uses `glob.sync`, which works.
- **Smallest change:** none for this PR. Name `jest/reporters` and jest-runtime beside test-exclude in the KS-1894 follow-up. The body names only test-exclude.

**G434-2304-2 (Note; THE KNOWN BREAK, test-exclude 6.0.0 under glob 14.0.7: ACCEPTABLE).**
- **(a) Reproduced** [R: `q6/shapes.cjs`, three head installs]: `require('test-exclude')` throws `ERR_INVALID_ARG_TYPE` "The "original" argument must be of type function. Received an instance of Object" at `test-exclude/index.js:5:14`. The line is `const glob = promisify(require('glob'));`, so the drafter's inference [Q] is established.
  - Control at develop (root install): it loads.
  - test-exclude 6.0.0 declares glob `^7.1.4` and minimatch `^3.0.4` [R: lock].
- **(c) No configured path reaches it** [R: `_work/q6c.out`]:
  - There are **three** jest configs: governance `jest.config.js`, originate `jest.config.js` and originate `jest.integration.config.js`. All three set `coverageProvider: 'v8'`.
  - No `babel.config*`/`.babelrc` outside the mobile app.
  - 0 `babel-jest`, `babel-plugin-istanbul`, `nyc`, `c8` or `istanbul` uses in tracked non-lock files.
  - Every `--coverage` script is `vitest run --coverage` (15 packages), and no jest invocation in a script, workflow, Dockerfile, `.githooks` or preflight passes `--coverage` or `--coverageProvider`.
- **(d) The babel probe** [R: `_work/rootarm_{head,base}`, root arm, `--coverage --coverageProvider=babel`]:
  - **Head:** "Test suite failed to run … TypeError: The "original" argument must be of type function". Governance 16 failed / 4 passed (20 of 21 suites failed); originate 87 failed / 77 passed (240 of 253 suites failed).
  - **Develop:** "TypeError: …/src/types/governance.types.ts: minimatch is not a function", with the **same counts** (16/4, 87/77) and coverage 0%.
- **(e) Judgement: ACCEPTABLE.** No configured path loads it, and nothing that worked at base breaks (G434-2304-1). Kam's card text: "Likely to break the jest coverage path (test-exclude uses the old export); pushes stay frozen until every suite passes". It named this risk.
  - That condition holds for what I ran (root-arm governance and originate at both refs, with coverage) and for the hook's legs. The rest is the seats' [C].
  - The body's "at the base it is already silently wrong" holds at module level: test-exclude loads and its `globSync`/`glob()` find **0 of 3** `.ts` files where `readdir` sees 3 [R: `q6/te_base.cjs`]. A real babel-provider jest run at base does not fail silently: it fails loudly (see G434-2304-5).

**G434-2304-3 (Low; the body's GitHub Actions section is stale; no failure is the PR's; the image build now fails on an environment cause).** Where: PR body lines 168 to 170 ("still running, so their results are not recorded").
- **Final conclusions** [R: check-runs and runs for the head sha, read 15:54:58 AEDT; job logs]:
  - **`build / Build + push platform images (fresh)` FAILED.** Log: `apk add --no-cache postgresql16-client` gives "ERROR: unable to select packages: postgresql16-client (no such package)" in the `originate` and `migrations` targets, and every other stage was CANCELED.
    - The PR changes no Dockerfile (Q1). The 37 Dockerfiles build `FROM node:24-alpine`, whose Alpine release no longer carries that package.
    - Gate 433 saw this job succeed on 2026-12-01, so this is base-image drift. It will fail on any PR, and **there is no CI image evidence for this head.**
  - **`Dependency Audit` FAILED:** "ℹ fail 7", `ERR_MODULE_NOT_FOUND` for `semver` from `scripts/audit/audit-locks.mjs`. This is the same harness cause as G433-2302-1.
  - **`Code Security Gates` FAILED:** "tsx not installed … run: npm ci" and "packages/shared is not built". Same as G433.
  - The four platform suites (Akto, Playwright, Schemathesis, k6) were **skipped**: the image build had failed.
  - **Success:** `Standalone locks pass clean-room npm ci`, `Migration behaviour (KS-667)`, `Secret Detection`, `Infrastructure Security Scan`, `Security Summary`, both `Linear ticket present`, all four `Pre-merge acknowledged`.
  - The three failed logs name minimatch 0 times, test-exclude 0, dompurify 0, hpm 0 and terser 0. `glob` appears 7 and 14 times, in the build's apk/config lines and the security log's file-glob test names, not as a package error.
- **Smallest change:** one body PATCH quoting these conclusions and causes. Separately for Wednesday, not this PR: the `postgresql16-client` pin in the originate and migrations Dockerfiles breaks every image build.

**G434-2304-4 (Low; the KS-1894 follow-up line is not in the artefact trail).** The body (lines 57, 178) and S 155th HANDOVER step 8 say the follow-up (option b) goes "on KS-1894" by a later seat.
- S 156th posted ONE comment, on KS-2399 (`mail/linear_comment.md`, which mentions KS-1894 only in a Refs line).
- Its HANDOVER line 11 and `wrap.txt` line 22 say only that the follow-up is "named in the PR".
- KS-1894 NOT READ LIVE. **Smallest change:** the next seat adds the line on KS-1894, naming test-exclude, `jest/reporters` and jest-runtime (G434-2304-1).

**G434-2304-5 (Note; body wordings, true but incomplete or not verbatim).**
- (a) Line 57: "Both jest configs in the repo (governance, originate)". There are three; the third (originate integration) also sets v8. No conclusion changes.
- (b) Line 57/178: "at the base it is already silently wrong". That is true of `require('test-exclude')`. The configured-path consequence at base is a loud crash (G434-2304-2(d)).
- (c) Lines 147 to 166 say "Lines quoted from its output", but the block adds `leg 5:`/`leg 6:`/`leg 7:` prefixes, elides the leg 7 header line to "...", and moves the three SKIP lines below the PREFLIGHT line. The substance equals `push/push.out` lines 63 to 85 and 4425 to 4428 [R]; it is not verbatim.
- (d) Line 3, "Wednesday told Kam on the panel … with an offer to revert": NOT ESTABLISHED. No panel or decision artefact was found (the card shows only the 2026-10-31 ruling b).

**G434-2304-6 (Note; minimatch 11.0.10 narrows engines while `engine-strict=true` and five manifests declare `>=18`).**
- `Blockchain/Dev/.npmrc:11` `engine-strict=true` (unchanged by the PR, sha256 equal).
- `engines.node` `>=18.0.0` in root, mcp-server, tenant-provisioning, tokenisation and connectors/whatsapp-bot. minimatch 11.0.10 needs `20 || >=22` (11.0.3: `18 || 20 || >=22`), so an install on Node 18, 19 or 21 now refuses.
- **No image or CI uses them** [R]:
  - Dockerfiles: `node:24-alpine` ×75 plus nginx/alpine/pgbouncer/k6.
  - `.github` `node-version`: 24, `lts/*`, `current`.
  - 0 `.nvmrc` or `.node-version` files; 50/50 `runs-on: ubuntu-latest`.
- My 17 `npm ci` runs on v26.8.1 printed 0 engine lines. **Smallest change:** a later PR raises those `engines` to `>=20` (not this PR).

**G434-2304-7 (Note; the stale root selector `^14.0.2` and the override reach).** Root `package.json` overrides at head:
- `"glob <sel> >=7.0.0 <8.0.0": "^14.0.6"` (new), `"minimatch": "^11.0.1"`, `"glob <sel> >=9.0.0 <=14.0.1": "^14.0.2"` (unchanged; it admits 14.0.2 to 14.0.5, inside GHSA-qxr8 and GHSA-c6wh).
- The lock pins 14.0.7. `npm install --package-lock-only` leaves all three locks byte-identical [R], so nothing re-resolves while the lock holds. Body line 179 states it.
- **After install, glob 7.2.3 survives nowhere** in the three trees. The root's two nested 14.0.7 copies (`rimraf/node_modules/glob`, `node-pg-migrate/node_modules/glob`) merged into the one top-level 14.0.7.
- Out-of-range parents (pre-existing, via the overrides): eslint/config-array/typescript-estree/readdir-glob at minimatch `^10.2.x`, test-exclude at `^3.0.4`, rimraf 6 (`^11`) and node-pg-migrate (`~11.1.0`) on glob 14. `npm ls` reports none as invalid (rc 0 in 17/17).

**G434-2304-8 (Note; the mobile lock).** `Blockchain/Dev/mobile/secuura-app/package-lock.json` is unchanged (sha256 96939e69…). At head it still holds:
- GHSA-c859: minimatch 9.0.5 and 10.1.1.
- GHSA-37g9: ws 6.2.3, 7.5.10 ×4 and 8.19.0.
- GHSA-6jpm: terser 5.44.1.
- GHSA-c6wh: glob 7.2.3 ×4, 10.5.0 and 13.0.0, including `test-exclude/node_modules/glob`.

All are prod-flagged; leg 7 excludes the lock by name (KS-1981, expires 2027-01-01) [R: push.out line 80]. Body line 181 states it. This is not a union lock.

**G434-2304-9 (Note; drafter facts corrected, for Wednesday).**
- The commission's ws 7.5.14 integrity tail "IqUg==" is a transcription slip: registry, lock and tarball all end `…HIIqug==`.
- "high on six": the body tags **four** ids high (cf2h, hrxw, 37g9, hvp5), which equals the feed.

No finding against: the diff shape, the lock entries, markers, removed and added keys, integrity and source, the 17 installs, lock drift, the census, the audit legs, the hook's legs 5 to 7, the tree equality, merge-tree, reachability as far as read, the self-hold rule, the Refs-only rule, the title, or the not-covered list.

## TESTED

**Q1 Subject and diff shape** [R: own full clone, `_work/q1.out`, `q1b.out`, `q1ctl.out`]:
- **One commit**, parent 1d4c4cfe78f3 (= develop = merge-base), tree **9022c7fdc2282f246b5507b19f9389e7974854f4**. Author and committer kksecura, 2026-12-06T15:19:20+11:00. Subject "Refs KS-2399: bump five packages in 17 locks, glob 7.2.3 to 14 by override".
- **Tree equality re-established:** S 155th's scratch commit 9fdc89b4f80f (`git cat-file -p` in its worktree, read verb) has tree 9022c7fd. So the seats' AFTER figures were measured on exactly the pushed tree. S 156th's `build.log` reads "equal: YES".
- **Diff shape:**
  - `diff --name-only develop...head`: exactly the 20 paths. Numstat equals fact 1 row for row (sum +267 −345).
  - Control: a planted lock edit moves 8 8 to 9 9.
  - The three `package.json` diffs are one added line each, `"glob <sel> >=7.0.0 <8.0.0": "^14.0.6",` (root line 106, governance 36, originate 62), nothing else.
  - 0 paths under `.githooks`, `.github`, `systemTest`, `scripts`.
- **Unchanged files:** sha256 equal at both refs for `audit-baseline.json` d6e7f1ed…, `.githooks/pre-push`, `preflight.sh`, the test-discipline SKILL.md, the mobile lock and `.npmrc`.

**Q2 Each lock touches only the target entries** [R: `_work/lockdiff.py` / `.out`, against `npm view` packuments]:
- **TOTAL PROBLEMS 0** over 17 locks. 9 planted controls are each caught: another entry's version, an `os` marker, a wrong integrity, an added key in a non-override lock, a removed non-glob key, a dev flag, reverted engines, a reverted helper range, and a mirror `resolved`.
- **14 non-glob locks:** 0 keys added or removed.
- **Changed entries:** minimatch (engines `18 || 20 || >=22` to `20 || >=22`, helper range `^1.0.3` to `^1.1.0`, both = packument), the helper, and terser (admin, issuer, verifier, root). Also dompurify, ws (issuer, root) and hpm (api-gateway, root).
- **Removed and added keys, each traced to its dependents at base:**
  - governance and originate: removed `fs.realpath`, `inflight`, `once`, `path-is-absolute`, `wrappy` (all dev; their only base dependents were glob 7.2.3, inflight and once). Added `minipass` 7.1.3, `path-scurry` 3.0.3 and `path-scurry/node_modules/lru-cache` 11.5.4 (dev; dependents glob 14 and path-scurry).
  - root: removed `fs.realpath`, `inflight`, `path-is-absolute` (dev; sole dependent glob 7) and the nested `rimraf/node_modules/glob` and `node-pg-migrate/node_modules/glob` (14.0.7, merged into top level; both parents resolve `node_modules/glob` at head); 0 added. `once`/`wrappy` stay (other dependents).
  - **Every removal is in the glob-7 subtree.**
- **Markers and glob-entry fields:** dev/peer/optional/devOptional/os/cpu/libc/bin/hasInstallScript/license/deprecated equal the packument on every touched entry. The glob entry's license ISC to BlueOak-1.0.0 and engines `*` to `18 || 20 || >=22` both equal the packument.
- **The root `node_modules/glob` dev flag drops** because prod `rimraf` 6.0.1 now resolves it. The production closure is unchanged: `npm ls glob --omit=dev` shows glob 14.0.7 alone at develop AND head.
- **Census** [R: `_work/census.py` / `.out`, ranges read from the feed, all 47 tracked locks parsed at each ref]. 7 planted control rows are caught at their range edges, and look-alike names are ignored.

  | Ref | cf2h | c859 | hqmv | hrxw | qm7q | 37g9 | hvp5 | vp89 | 6jpm | c6wh |
  |---|---|---|---|---|---|---|---|---|---|---|
  | develop rows (locks) | 17 (17) | 19 (18) | 17 (17) | 2 (2) | 2 (2) | 9 (3) | 2 (2) | 2 (2) | 5 (5) | 9 (4) |
  | head rows | 0 | 2 (mobile) | 0 | 0 | 0 | 7 (mobile) | 0 | 0 | 1 (mobile) | 6 (mobile) |

  - All ten are present at develop: the control.
  - glob 7.2.3 at develop sat in root, governance and originate (dev) plus mobile. At head it is in mobile only.
  - 0 rows in the 29 non-union, non-mobile locks at either ref. qxr8: 0 at both.

**Q3 Integrity and source** [R: `_work/q3.py` / `.out`; `npm view` 15:47 AEDT; `npm pack` tarballs; sha512 by python]:
- 53 changed-or-added entries form **10 distinct (name, version, integrity) tuples**: minimatch 11.0.10, helper 1.1.0, dompurify 3.5.1, ws 7.5.14, hpm 2.0.12, terser 5.51.4, glob 14.0.7, minipass 7.1.3, path-scurry 3.0.3 and lru-cache 11.5.4.
- Each `integrity` = `dist.integrity` = the tarball's own sha512, and each `resolved` = `dist.tarball`. A planted wrong integrity gives 11 tuples and 2 problems.
- 0 changed entries lack `resolved` or `integrity`. Three root entries that had no `resolved` at base (glob, terser, ws) now carry both. The root still has 1536 resolved-less non-link entries (base 1542).

**Q4 Install from every lock** [R: `_work/q4.py`, `q4_head.out`; Node v26.8.1, npm 11.19.0, own cache]:
- **17 of 17:** `npm ci --ignore-scripts` rc 0 and the lock byte-identical afterwards. The 16 members were installed from isolated `package.json` plus lock (governance and originate with their override line); the root from a `git archive` copy of `Blockchain/Dev`.
- `npm ls minimatch glob dompurify ws terser http-proxy-middleware --all`: rc 0 in 17/17, 0 invalid, missing or extraneous.
- **On disk, one copy of each, at the target:** glob **14.0.7 only** in root, governance and originate (no 7.2.3, no nested 10 or 13), test-exclude 6.0.0 in those three. Workspace member `node_modules` included in the root search.
- **`npm install --package-lock-only --ignore-scripts`** in fresh copies of root, governance and originate: rc 0, and `cmp` rc 0 on all three. **No drift.**

**Q5 Audit legs, reproduced** [R: `_work/legs.sh`; `git worktree` of my clone at each ref; root and `scripts/audit` `npm ci --ignore-scripts` first; porcelain 0 after]:

| Leg | develop 1d4c4cfe | head 1443f70e |
|---|---|---|
| `audit:contract` | rc 0, tests 75, pass 75, fail 0 | rc 0, 75/75 |
| `audit:gate` | **rc 1**, "14 distinct advisories reported, 5 baselined.", "FAIL — 10 NEW advisories not in the baseline:" | **rc 0**, "4 distinct advisories reported, 5 baselined.", "OK — no advisories outside the triaged baseline." |
| `audit:locks` | **rc 1**, "45 standalone lockfiles (…), 1629 distinct packages pinned — 13 advisories match, 3 already baselined.", "FAIL — 10 advisories …" | **rc 0**, "… 1626 distinct packages pinned — 3 advisories match, 3 already baselined.", "OK" |
| each of the ten ids (gate / locks occurrences) | 2 / 1 | 0 / 0 |

- **Body's "14 distinct, 10 NEW"** reproduces: 14 − 4 = 10. Not "0 checked": 45 locks and 1626 packages were checked.
- **CLEANUP** (GHSA-gcqx, deepmerge, KS-1707; the feed shows it **withdrawn** 2026-11-16) prints on both sides with rc unaffected, so it is advisory only.
- **The baseline names none of the ten ids** or the six package names: 0 each (control: deepmerge 3). The head's pass rests on no new row.
- **Hook:** `.githooks/pre-push` and `preflight.sh` are byte-identical to develop. `push/push.out` legs 5 to 7 hold the same lines as my head column: "4 distinct … 5 baselined", "… 3 advisories match, 3 already baselined", "PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed.". `push.rc` is 0.

**Q6:** G434-2304-1 and G434-2304-2. On (b), the full enumeration of glob consumers in the three head locks:

| Consumer | Declares glob | Head shape | Result |
|---|---|---|---|
| `jest/reporters` 29.7.0 | `^7.1.3` | `interop().default.sync` | breaks; no config reaches it |
| `jest-config` 29.7.0 | `^7.1.3` | `require('glob').sync` | **works** (throws at base) |
| `jest-runtime` 29.7.0 | `^7.1.3` | `interop().default.sync` | breaks, swallowed; also broken at base |
| `test-exclude` 6.0.0 | `^7.1.4` | `promisify(require('glob'))` | **throws on load** |
| `rimraf` 2.7.1 | `^7.1.3` | `hasMagic`, then `glob()` callback; `sync` | callback form throws; `sync` works |
| `rimraf` 6.0.1, `node-pg-migrate` 8.0.4 | `^11.0.0`, `~11.1.0` | glob 14 API | already on 14.0.7 at base |

- No jest or ts-node-dev module is in any service's Docker runtime closure (all dev). None is loaded by a shipped entry: gate 433's walk saw glob loaded by no shipped entry, and S 155th's walk agrees [C]. I ran no walk of my own (NOT TESTED).
- **(d)** Instrument: `q6/globspy.cjs`, a `NODE_OPTIONS=--require` wrapper of `Module._load` logging glob calls from `jest` scope, `jest-*`, test-exclude and rimraf. Control: a direct jest-runtime hint call logs 1. It was active in jest workers (7 processes logged in the babel probe).
- In plain and v8 runs of governance, and the plain run of originate, jest's glob code made **0** calls (lazy requires). Originate v8: jest-runtime 2 calls (head `default` undefined, base `sync` throwing). `--listTests` gives 25 and 257 lines at both refs.
- My standalone governance copies also logged 3 processes each, with 1 to 2 jest-runtime calls apiece.

**Q7:** G434-2304-6.
- minimatch 11.0.3 to 11.0.10 [R: `diff -rq` of unpacked tarballs; `index.js` diff 743 lines, read by key terms only]: changes `index.*`, `escape.*` and `unescape.*`. It adds `DEFAULT_BRACE_EXPAND_MAX = 100_000`, `DEFAULT_GLOB_STAR_RECURSION_MAX = 200`, and a weight-bounded pattern cache. These are the cf2h, hqmv and c859 fixes.
- **The helper 1.1.0:** no dependencies, no `bin`, no install, preinstall or postinstall (`prepare` does not run on a registry install).
- **Gate 433's probe re-run** on glob 14.0.7 + minimatch 11.0.10 from the head anchoring and governance locks: no ignore [a,b,c]; `ignore '{a,b,c}'` []; with braceExpandMax 1 [b,c]; controls [a] and []. **It still holds.**

**Q8 Reachability (read, not walked)** [R: `git grep` over the head tree; `_work/q8.out`]:
- **(i) hpm:**
  - One production call site, `services/api-gateway/src/routes/proxy.ts:416`, `createProxyMiddleware(createServiceProxy(...))`.
  - Options (lines 187 to 257): `target` from the service table (`http://<key>:4000` or `service.url`, not request-controlled), `changeOrigin`, `agent`, `pathRewrite`, timeouts, `onError`, `onProxyRes`, `onProxyReq`.
  - **No `ws: true`** (0 hits, so hvp5's condition is not met) and **no `fixRequestBody`** (0 hits outside comments, so vp89's condition is not met). Test files use hpm with a `target` only.
- **(ii) minimatch in mcp-server:** `src/package-generator.ts:1` imports `ZipArchive` from archiver; readdir-glob (minimatch `^10.2.2`, via the override) sits beneath it. 0 direct `minimatch` or `readdir-glob` imports in mcp-server `src`. I did not trace the call chain to a route.
- **(iii) dompurify:** `frontend/issuer/src/utils/sanitize.ts:71/80/99`, configs with `RETURN_DOM: false` and `RETURN_DOM_FRAGMENT: false`. **0 `SAFE_FOR_TEMPLATES`** (control: `sanitize(` 3 hits), so the condition of both advisories is not met. The bundle was not read.
- **(iv) ws:** 0 direct imports or `WebSocketServer` in tracked code. Parents are `cardano-ogmios/client` (`^7.5.10`) and `isomorphic-ws` (`*`) in issuer and root.
- **(v) terser:** build only, `minify: 'terser'` in the admin, issuer and verifier `vite.config.ts`; parents are vite and the frontends' own devDependencies.

**Q9 Suites** [R: `_work/rootarm.sh`, root arm in my worktrees, shared built, prisma generated, Node v26.8.1]:

| Package (root arm) | develop | head |
|---|---|---|
| governance `npm test` | 371/371 | 371/371 |
| governance `--coverage` (v8) | 371/371, All files 92.88 | 371/371, 92.88 |
| originate `npm test` | 3898/3898, 253 suites | 3898/3898 |
| originate `--coverage` (v8) | 3898/3898, 88.85 | 3898/3898, 88.85 |

- **My harness fault, declared:** my standalone governance copies (`_work/sa.sh`, service directory only) read 7 failed / 4 passed of 11 at BOTH refs, on TS2307 "Cannot find module 'secuura/shared'". I had not linked shared as the seats' Dockerfile layout does. Only the root-arm figures above are quoted. The seats' standalone governance 371 stands as [C].
- Not run by me: mcp-server, nft-certificate, anchoring, api-gateway, billing, analytics, referral, shared, staking, vc-issuer and fe-issuer (seats' [C]; see NOT TESTED).

**Q10 Body and ticket** [R: body via urllib, read twice, cmp 0]:
- **Rules:**
  - Title starts `Refs KS-2399`. Line 1 is Refs-only, with "This PR closes nothing".
  - Close-word + KS regex: 0 (control 1). Checkboxes: 0 (control 1). At-signs: 0. Self-hold regex: 0 (control 1).
  - "Before this deploys: nothing deploys from this PR; deploy is Kam's tap" (line 191). Test Evidence is dated, with the Node line (no LTS).
- **Figures:**
  - The numstat block equals `pulls/2304/files` and git.
  - "Whose figures these are" (line 63) is honest and complete, given the tree equality I re-established (Q1).
  - Severity words: high ×4 = the feed (cf2h, hrxw, 37g9, hvp5 high; c859, hqmv, qm7q, vp89, 6jpm, c6wh medium).
- **Not covered** carries test-exclude, the `^14.0.2` selector, the GHSA-gcqx row, the mobile lock/KS-1981, Node v26 only, image builds and legs 3, 4, 8, and it says the packages' code was not read.
- **Docs line 189** is the escape-clause form. The SKILL.md bytes equal develop; G433 quoted its lines 483 to 484, "say so explicitly and why".
- **The READY mail vs the body:** the same claims. The READY adds the F-02 preflight line, the 401 project-env token deviation and the KS-2399 comment id, none of which the body needs.
- **KS-2399** [C: `ticket_KS-2399_readback.json`, In Progress; NOT READ LIVE].

**Q11 Merge-tree** [R: `_work/mergetree.out`, `mergetree_ctl.out`, `mt_dep.out`, `mt_dep2.out`; in my clone only]:
- develop × head, both orders: rc 0, tree = 9022c7fd.
- Planted conflict (develop + the shared lock's minimatch `version` set to 11.0.4) × head: rc 1 both orders, CONFLICT in that lock.
- Survive (develop + an unrelated root-lock key) × head: rc 0. The key, glob 14.0.7, minimatch 11.0.10 and ws 7.5.14 are all present.
- **PR 2099 × head, both orders: rc 0**, tree f2c1536c44c8 (= S 155th's tree). Its governance overrides hold both sides' lines, and root and governance locks carry glob 14.0.7 and minimatch 11.0.10.
- S 155th's **attempt 1 was VOID** for a stated reason: `commit-tree` died on "Author identity unknown", so the scratch sha was empty and merge-tree ran on an empty argument (rc 1 meaningless). Attempt 2 set the identity and reads rc 0 with a working control.
- **Open PRs** [R: API, 14 open]: 12 touch the 20 files (2304, 2099, Dependabot 575, 635, 639, 649, 945 to 949, 1965).
  - 635, 639, 945, 946, 947, 1965: rc 0 against both develop and head.
  - 575, 649, 948, 949: rc 1 with the **identical conflict set** against develop alone and against the head. They are pre-existing.

**Q12:** G434-2304-3.

**Q13 Beyond the questions** [R: feed `affects` 15:56 AEDT; `npm view` dist-tags]:
- **(a) Feed:** 0 advisories on every landed version (minimatch 11.0.10, helper 1.1.0, dompurify 3.5.1, ws 7.5.14, hpm 2.0.12, terser 5.51.4, glob 14.0.7, minipass, path-scurry, lru-cache). The old versions give exactly the ten ids, as the control.
- **Landed against first patched:** minimatch 11.0.10 is `latest` (patched from 11.0.7/11.0.8); dompurify 3.5.1 is `latest` (3.5.0/3.4.18); ws 7.5.14 is the lowest patched 7.x (`latest` 8.23.1); hpm 2.0.12 is `v2-latest` and first patched; terser 5.51.4 is `latest` (5.51.3); glob 14.0.7 is `v14-legacy` (14.0.6).
- **(b)** Every parent range admits its landed copy except the pre-existing override floors (G434-2304-7).
- **(g)** bin and hasInstallScript are unchanged and equal the packument (Q2).
- **(h)** `.npmrc` is unchanged and has no `legacy-peer-deps` (control: `engine-strict` 1).

## HOW
- **Clone:** `/private/tmp/g434/clone`, `git clone --no-local --no-checkout` of `Blockchain/2_Project_Files`. Not shallow, no promisor, push URL `DISABLED`. Refs fetched into `refs/gate/*`.
- **The fetch** used the checkout's own `core.sshCommand` (its deploy key, read by ssh; I opened no key file).
- **Trees:** worktrees `wt-base` and `wt-head`; copies `iso-head`, `plo-*`, `sa-*`; npm cache `/private/tmp/g434/npmcache`.
- **Leftovers in my clone only:** plant commits a0e8787a38aa and bccc8310debe (never pushed). `wt-base` is back at develop, porcelain 0.
- **Form:** scoped package names are written without their scope sign and an override selector as `glob <sel> <range>` (no at-sign rule).
- **GitHub:** GET only, urllib and `gh api` under kksecura. Nothing was dispatched or re-run.
- **Writes outside the gate folder** (scratch under /private/tmp excepted): none. npm's cache and logs went to the /private/tmp cache. Nothing was written under `/Volumes/DevMASTER/!CODING/` (read verbs only: ls-remote, show, cat-file, cat, grep, ls).
- **First-attempt harness faults, declared:**
  1. The hook refused three commands (fetch, merge-tree, a plant commit) whose clone path sat in a shell variable. Nothing ran; each was re-run with literal paths or as a script.
  2. An unquoted `--include=*.js` failed under zsh globbing.
  3. `gh api …/logs` refused terminal escapes until `--allow-escape-sequences` was passed.
  4. My first lockdiff flagged dompurify, because npm's packument lists optional deps under `dependencies` too. Fixed in the instrument; the controls were re-run.
  5. My first FROM grep used `\s` (0 lines); it was re-run with a POSIX class.
  6. My spy control's first call hit a package `exports` refusal; it was re-run by absolute path.
  7. Standalone governance without shared (Q9).

## NOT TESTED
- KS-2399 and KS-1894 live on Linear (key is in a credentials file this commission bars).
- An import walk of my own (registerHooks plus a CJS-cache scan of each Dockerfile CMD). Reachability is by source read only (Q8); the seats' walk stands as [C].
- The readdir-glob call chain to an mcp-server route; the issuer bundle contents.
- Suites other than root-arm governance and originate (Q9 list), including mcp-server and nft-certificate, which the commission named. The anchoring 891/892 base-equals-head figure is [C] (seat `rootarm_after_summary.txt`, not re-read by me).
- The `--watchAll=false --ci` form was run with `--coverage` only. `--findRelatedTests` was not run.
- Image builds (CI's build failed on environment), Node 20/22/24 installs, hook legs 3, 4 and 8, deploy, live clients.
- `npm ls` under a no-lock resolution of the root `^14.0.2` selector.
- The minimatch `index.js` diff read whole.

## RULED BY KAM, NOT YET IN AN ARTEFACT
(none known to this gate. Kam's card secuura-glob-minimatch-advisory-freeze-1031 = b is an artefact. Whether Kam answered the offer to revert: NOT ESTABLISHED.)

## PROVENANCE
- COMMISSION.md and DRAFTER-REPORT.md (gate 434); gate 433 COMMISSION.md and verdict.md (all whole) | read 2026-12-06
- Kam's card via `decision_queue.sh show` | read 2026-12-06
- S 155th: HANDOVER.md (whole), `wrap_1.licence`, `context_after_build_1.licence`, `scratch_commit.txt`, `pr2099_leg2.out`, `pr2099_leg2_attempt1_VOID.out`, `audit_base155/{gate,locks,contract}`, ticket readback | read 2026-12-06
- S 156th: `ready_for_qa.txt`, `build.log` (tail), `push.out` (legs and tail), `push.rc`, `preflight_verbatim.txt`, HANDOVER/linear_comment/wrap grep | read 2026-12-06
- ls-remote pins 15:45:06 and 15:58:14 AEDT; GitHub pulls/2304 (×2), open PRs and files, check-runs and runs, job logs 145954803549, 145954803601, 145954803096, advisories (12 ids, affects queries) | read 2026-12-06
- npm registry: `npm view`/`npm pack` for 22 package versions, dist-tags | read 2026-12-06
- my measurements: `_work/` q1, lockdiff, census, q3, q4, legs, globparents, q6c, rootarm, sa, mergetree, ranges, feed, q7, q8, batch | read 2026-12-06

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-06 16:01 | Line 1 matches the pinned head, which did not move at either read. The two Lows (stale CI section, KS-1894 line) are body or follow-up hygiene, consistent with GO WITH NOTES. The two extra glob-7 breaks are Notes because each is unreached or equally broken at develop (measured both sides). The image-build failure is traced to an Alpine package, not the PR. My standalone-governance runs are declared a harness fault and are not quoted.
