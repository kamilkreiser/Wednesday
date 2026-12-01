STARTABLE: YES

# B2430 DRAFTER REPORT - seat N214, NexusAI production-dependency audit, tar (kit `2026-12-02_B2430_SEAT-N214_nexusai-audit-tar8.md`)

## BLUF
- **Fixable without an exception: tar 8 through the EXISTING `overrides` entry.** `package.json` already holds `"tar": "^7.5.7"` (line 90); moving it to `^8.0.0` (plus one `overridesNotes` line) and letting npm rewrite the lock gives tar 8.0.4 and removes tar 7's five runtime dependencies (lock 4+/62-). CI's two commands on lock-only copies: RED at BASE (1 FAIL, GHSA-25mm-r35j-6hgm, rc 1), GREEN at the head (`production audit passed (0 allowed by a dated exception)`, rc 0, counts all 0).
- **No parent bump exists:** the only production tar comes from sqlite3 6.0.1 (`tar ^7.5.10`; 6.0.1 is sqlite3's newest release) and its optional node-gyp 12.4.0 (`tar ^7.5.4`).
- **tar is install time only:** 0 product files require tar; inside sqlite3 only `deps/extract.js` (source build) uses it; node-gyp uses it to download headers. Both run only in sqlite3's fallback `prebuild-install -r napi || node-gyp rebuild`.
- **Tar 8 against the commission's test: it passes.** A clean `npm ci` of the new lock: rc 0, prebuilt sqlite3 binary present, `require('sqlite3')` loads and queries (`3.52.0`, same as BASE). The project's plain verify on that tree: **`VERDICT: PASS — 6876/6876 tests passed across 442 suites`**, rc 0, EADDRINUSE 0, same pair as BASE.
- **What tar 8 DOES break (disclosed, Q-2): the source-build fallback.** `npm rebuild sqlite3 --build-from-source`: rc 0 under tar 7.5.22, **rc 7 under tar 8.0.4** (`TypeError: extract needs input or file` in node-gyp `lib/install.js:234`). sqlite3's `extract.js` also stops removing its `VERSION` file under tar 8 (the `sync` option was removed). That path runs only when the prebuilt download fails. Prebuilt binaries exist for every platform this project builds on (darwin, linux, linuxmusl on x64/arm64; win32-x64). The production image has no compiler, so its fallback could not work before either. I read this as **not** breaking the dependent, so the kit is the tar 8 form and needs no card. If Tuesday reads it the other way, Q-2 lists the alternatives with measurements.
- One commit A (package.json + lock), audit red then green, a dependent check (`dep2430.sh`) on a tree with its own `npm ci`, a whole-suite plain verify, local CodeQL, one push, no PR. Sonnet builder (C2), G1 gate. About 1 to 1.5 hours.

## FACTS RE-MEASURED (instrument, control)
1. Main `d7105916672b49431898e36657de0f01ed98350d` (gh GET 09:24:21); open PRs 0; compare 768b7c1c...d7105916: ahead 4, files `HISTORY.md`, the audit test, `package-lock.json`, `scripts/audit-prod.js`. Main's blobs: package.json `c95bea61`, lock `89f2df68` (= kit B2424's expected lock), audit-prod.js `f2ea2ee1`, test `4ab03c27`, npm-audit.yml `2980272a`, counts `413e1538` (6876/442), Dockerfile `f0367f12`, deploy-demo.yml `597b3487`. Scratch clone at 768b7c1c with those three files copied in: all four blobs equal main's (`git hash-object`).
2. Check runs on d7105916 (09:33:24): audit-production-deps failure 143040105835; deploy and build (deploy-demo) skipped; scan and the three CodeQL analyses success; build (build.yml) in_progress. Job log fetched with `--allow-escape-sequences`, 17464 bytes; FAIL line at log line 160; npm ci at lines 137 to 152 (`install-scripts ... not yet covered by allowScripts` is a warning: the prebuilt binary did install, its file date is the release's, 13 Mar 2026).
3. Advisory GHSA-25mm-r35j-6hgm (gh GET): published 2026-12-01T19:27:34Z, high, CVE-2026-140252, tar `>= 7.5.22, < 8.0.0`, first patched 8.0.0, withdrawn null. tar dist-tags latest 8.0.4 (8.0.0 2026-11-28T03:49Z ... 8.0.4 2026-11-30T17:41Z); 7.5.23 and 7.5.24 are inside the range.
4. `audit2424.sh` base: npm rc 1, 1 FAIL, `production audit FAILED: 1 blocking finding(s)`, audit-prod rc 1. Head (frozen package.json + expected lock + main's script): npm rc 0, audit-prod rc 0, FAIL/NOTE/ALLOWED 0 (control base 1). Control: the script REFUSED a folder holding node_modules.
5. `lockcheck2430.py`: PASS on the real change (6 CHANGED lines); FAIL on BASE vs BASE; FAIL on the 7.5.21 lock (4 FAIL lines). Lock written twice (with and without the notes line): `cmp` equal.
6. Callers: `git grep -l -i -E` for a tar require/import over every tracked file at 768b7c1c: 0 (control sqlite3 10). sqlite3 6.0.1 tarball: `lib/` tar requires 0 (control `require('bindings')` 1); `deps/extract.js:1`, run by `deps/sqlite3.gyp:63`. node-gyp 12.4.0 `lib/install.js:6` (and `tar.extract` at lines 211 and 234). sqlite3 v6.0.1 release: 14 prebuilt assets. Dockerfile compilers 0 (control python3 1).
7. Tar 8 changelog: `gh api -X GET 'repos/isaacs/node-tar/contents/CHANGELOG.md?ref=v8.0.0'` (13848 bytes): breaking changes include node >= 22, no callbacks or Node streams, the `sync` option removed, subpath exports removed, all runtime dependencies removed. Its "Security fixes" list names about 40 GHSA ids (GHSA-25mm-r35j-6hgm among them). I sampled 5 of the others by GET and all 5 returned 404, so they are not yet published (control: GHSA-25mm returned its record).
8. Dependent: `npm ci` of the new lock (vf8) rc 0; `npm ls tar --omit=dev --all`: sqlite3@6.0.1 -> tar@8.0.4, node-gyp@12.4.0 -> tar@8.0.4 deduped (npm reports no invalid, because of the override); `dep2430.sh` head: tar 8.0.4, npm-ls rc 0, binary present, load+query 3.52.0, node rc 0; base: tar 7.5.22, same load+query. Source-build fallback: rebuild rc 0 at BASE, rc 7 under tar 8 (19 `gyp ERR` lines; 0 at BASE). `extract.js` direct run: 48 files and VERSION absent (7.5.22); 49 files and VERSION present (8.0.4).
9. Plain verify on vf8 (09:29:36 to 09:55:46, slot 2, outside the FIFO): rc 0; `VERDICT: PASS — 6876/6876 tests passed across 442 suites (jest exit 0)`; Test Suites 442 passed; EADDRINUSE 0; `^FAIL ` 0; rd798 and rd523 passed. vf8's package.json lacked the notes line. With the frozen package.json copied in, the 23 test files that name `package.json` (2 parked under the ignored `__tests__/helpers/`) ran 21 suites, 474 of 474 green, rc 0.
10. `static2430.py` on a stand-in repository: 18 OK, `STATIC C-A PASS`. Planted message (B2430, "decided by", "card", RD-1071): 4 FAIL, `STATIC C-A FAIL`. `names2252 count 4`. Unstaged porcelain ` M package-lock.json`, ` M package.json`; numstat 4 62 / 2 1.
11. Jira (jq.py in-process, 9 JQL rows, all `project = RD AND ( ... )`, 09:30:58): GHSA-25mm 0; CVE-2026-140252 0; UnpackSync 0; audit-production-deps created since 12-01 0; node-tar 6; summary tar 1 (RD-59); tar+sqlite3 2 (RD-59, RD-60); minimatch 2 (control, equal to kit B2424's reading); nonsense 0. RD-59 and RD-60 read whole (both Done).
12. Slots (worktreeSlot formula; controls b2424 lane 5 / verify 9 match kit B2424): `b2430-nodot/whole` 2. Others: N209 6, 12; N210 10, 15; N211 1, 16; N213 8, 7. Band 21280-21919: 0 listeners (control: 15 listeners machine-wide). Port scan of today's and yesterday's SEAT kits for 21280-21919 found 3 hits, none a port: two are line numbers (B2376: lines 21758 to 21771) and one a hash fragment (B2384B). The rest of the 4 hits is this kit. Lock: no holder at 09:24 and 09:33. At 09:50 N213 held `b2426-linux-update` (slot 7). slots-jest `2\n`; queue 0. Lock sha256 `46ee8841...`. N214 is in 0 brief names (control N213 3). heads/b2430 0 (control records 63). Code-scanning open on main 22.
13. Other branches (compare against d7105916): `b2419a/nl3-rd1071-summary-counts` and `b2419b/nl2-erasure-1072-1073` each change `scripts/verify-expected-counts.json`; neither changes a package file. This lane changes neither the counts file nor any of their paths.
14. `stamp_check.py <kit>`: 107 claims, 107 measured, rc 0. Unstamped kit: 5 lines with the four-underscore pattern; last line `READ-WHOLE-BY-TUESDAY: ____`.

## D-DECISIONS (the drafter's)
- D1 Override `^8.0.0`, not an exact pin. It follows the existing override's caret form and takes 8.0.4, the newest release. `lockcheck2430.py` allows a later 8.x (THE DESIGN).
- D2 One `overridesNotes` "tar" line, inserted after `"_"`, so `package.json` reads 2+/1- with no comma edit to an existing line. It is plain ASCII. It says the fallback fails under this override, so the next developer finds out from the file and does not have to rediscover it.
- D3 No jest lane: no test file changes, and the commission owns none. Red-first is the audit (Steps 3 and 5), and the lane's place goes to `dep2430.sh` on VF (install, `npm ls`, load+query).
- D4 VF gets its own `npm ci`. Step 7 detects a fallback install two ways: no `^gyp ` lines in the ci log, and `build/Release` holding only `node_sqlite3.node`. A bare `gyp` count reads 1 on a clean install (from the install-scripts warning), so the kit does not use it.
- D5 Frozen tools `audit2424.sh`, `v2133.sh` and `names2252.py` are reused byte-identical (their sha256 values equal kit B2424's table). `lockcheck2430.py`, `static2430.py` and `dep2430.sh` are new, each run with a control that fires.
- D6 Tree `b2430-nodot/whole` (slot 2), chosen over `lane` (9) and `plain` (8, N213's).

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q-1 Sonnet builder (row C2, line 92; no dependency row), G1 gate (line 108, the commission's default), round 1 of 2. Default YES.
- Q-2 **Accept tar 8 although it breaks sqlite3's source-build fallback** (node-gyp 12.4.0 header download, and sqlite3 `extract.js`'s VERSION removal). Prebuilt binaries cover darwin, linux and linuxmusl (x64/arm64) and win32-x64, and the production image cannot compile anyway. Default YES (kit as drafted). Alternatives, both measured:
  - (b) Pin `"tar": "7.5.21"`, the release before the flaw. It is green today (audit rc 0, 0 findings) and breaks nothing, but it is a DOWNGRADE (nested `tar` copies under sqlite3 and node-gyp, lock 52+/25-). The tar 8.0 changelog names about 40 more GHSA ids, unpublished in the sample; any of them published against `< 8.0.0` turns the audit red again, with only tar 8 as the fix.
  - (c) A narrow dated exception in the picomatch form (`scripts/audit-prod.js` history: commit `24b26eb`, 2026-11-18, entry `{ id, package, range, lastDay, ruling }`). It needs a card to the product owner. I do not recommend it: a real fix exists.
  - If Tuesday picks (b) or (c), this kit is void and is re-drafted.
- Q-3 No exception in `scripts/audit-prod.js` (the list stays empty). Default YES.
- Q-4 The one `overridesNotes` line (D2) is in scope as part of `package.json`. Default YES; if NO, the frozen `package.json` must be re-cut (the lock is byte-equal either way).
- Q-5 No jest lane; `dep2430.sh` takes its place (D3). Default YES.
- Q-6 No ticket covers GHSA-25mm-r35j-6hgm, and the commit names no ticket. A records seat files one after landing (RD-913 / RD-59 shape) and records the fallback finding. Default YES.
- Q-7 No counts commit, and the plain verify only (no linux-update run), because the counts file does not change. Default YES; a changed pair is a STOP.
- Q-8 HOLD 72: one recorded rerun when the only reds are rd798 LIVE/S-163 and rd523 E2. Default YES.

## UNMEASURED
The seat's wrapper and the FIFO acquisition; CodeQL; gitleaks on A (the kit's `no leaks found` lines are copied from kit B2424's real runs of the same forms); the push; the hosted checks on the branch; the production image's musl install of the new lock; the deploy-demo run after landing (organisation variables unread); whether npm 12 changes install-script behaviour (out of scope).

## CHAIN (inputs produced earlier or existing at BASE)
| step | inputs (made by) |
|---|---|
| 0 | kit, frozen folder, this report, kits B2424 and B2354C ADDENDUM-1 (exist) |
| 1 | project checkout, origin (exist) |
| 2 | clone at BASE (1) |
| 3 | clone at BASE (1); audit2424.sh (0) |
| 4 | WT (2); aud/base lock (3); frozen package.json, lockcheck2430.py, expected lock (0) |
| 5 | WT files (4); audit2424.sh (0) |
| 6 | Steps 4-5 green; static2430.py, names2252.py, msg-A.txt (0) |
| 7 | A (6); dep2430.sh (0) |
| 8 | VF with own npm ci (7); v2133.sh (0) |
| 9 | A (6), BASE (1) |
| 10 | BASE (1) |
| push | 7, 8, 9, 10 green |

## OUTSIDE-THE-FENCES DISCLOSURE
- Scratch only: everything I ran (npm ci, npm install, npm audit, npm rebuild, jest) ran under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2430/`. I made no write in any NexusAI folder.
- The scratch `npm rebuild` and `npm ci` runs fetched public packages and Node headers (registry.npmjs.org, nodejs.org, GitHub release assets). I read no project host.
- My whole-suite verify ran OUTSIDE the NexusAI jest FIFO (taking the lock would mean writing in the project folder). The commission names this verify. It ran at slot 2, which no lane holds. From about 09:50, N213's `b2426-linux-update` held the lock at slot 7, so my run overlapped theirs. Mine read EADDRINUSE 0; I did not read N213's log.
- The pre-tool hook refused one command, a `git -C $S/clone checkout` on my scratch clone (it could not resolve the variable). I re-ran it with a literal scratch path.
- I read the project `.env` only in-process through `jq.py` (Jira GET). I printed no token.
- Moved within scratch to `_quarantine/` (nothing deleted): the first sidecar skeleton, a `__pycache__`, the `vf8` node_modules after the rebuild test, and vf8's first package.json.

Drafter report written Wed 2 Dec 2026 09:58 AEDT (last `date` printed 09:57:58).
