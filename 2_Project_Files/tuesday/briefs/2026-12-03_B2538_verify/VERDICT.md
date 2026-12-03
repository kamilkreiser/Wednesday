# VERDICT B2538: G1 code-only gate, MPS cross-spawn lockfile change (round 1 of 2)

Reviewer: independent, read-only (Opus). Clock 13:20:09 to 13:21 AEDT 2026-12-03 (date).
Scratch and copies: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s370/d2538/

## Head and base, re-read by GET (project GH_CONFIG_DIR, account matches datasec: 1)
- main = beef60e86bb9d1edee0bc73f9d0c10772d57147e (one parent 7df6352c). Unchanged from the kit's S2.
- refs/heads/b2533/m185-cross-spawn-alert13 = 827ca2ef0e7c068cbeabbccfce174845f8b08df3.
- compare main...827ca2ef: status ahead, ahead 1, behind 0, merge base beef60e8, files 1: web/package-lock.json +3 -3 modified.
- Commit 827ca2ef: one parent beef60e8; author and committer kamil.kreiser@datasec.com.au (the configured repo identity the seat printed); message = msg-A text plus one blank line plus one Co-Authored-By trailer (Claude Sonnet 5.5, the seat's own level per Q-3). No ticket key, B-number, seat id or person's name in the message.
- Open PRs 0. actions/runs?head_sha=827ca2ef total_count 0 (expected: ci triggers on push to main and pull_request only).

## The diff against the kit (THE PROPERTY)
- The patch (compare API) changes exactly three lines inside "node_modules/cross-spawn": version 7.0.6 -> 7.1.2, resolved cross-spawn-7.0.6.tgz -> cross-spawn-7.1.2.tgz, integrity uV2QOWP2... -> 8BPK2r+s... "dev": true, license and the dependencies block are context lines, unchanged.
- Blobs by contents API and git hash-object of the raw bytes: head lock 0bcc262903a4403c3a540b5c81e44321fbc7ed2f (= kit prediction, = seat READY line); base lock 7f1f9996ff73190c628b61bdde024492e6db1434; web/package.json 64952e41729be497fc4bf39eccc9522129de9a32 at both, cmp rc 0. No manifest change.
- Field diff by program on the cross-spawn entry: changed keys ['integrity', 'resolved', 'version'], key-set difference []. Lock root entry equal at both. Only consumer of cross-spawn in the head lock: node_modules/eslint (9.39.5, declares ^7.0.6): 7.1.2 is inside the parent's declared range.
- Installed 7.1.2 in the seat's clone declares path-key ^3.1.0, shebang-command ^2.0.0, which ^2.0.1, engines node >= 8: matches the unchanged lock ranges.
- Integrity: head lock carries sha512-8BPK2r+sKWC8sDinRwLwrFMq2lXTBBwzYYEB9LiCznfMurOi4FOvQflq3XOLGG+HPdMSVpe+k/s96+AtDEOgPg==, equal to the registry value the seat printed by npm view (not re-run by me: npm view was outside my allowed verbs).

## Step 3c re-run (lockcheck_m185.py, sha256 801fbd37... extracted by program from the kit; equals the seat's frozen copy)
Over the GET copies of the base lock, the head lock and alert 13 read by GET now:
```
ALERT 13 open GHSA-ghv9-86vm-4v8m cross-spawn '>= 7.0.0, < 7.1.0' | matcher controls PASS
ENTRIES 298 -> 298 | added 0 | removed 0 | changed 1
  CHANGED node_modules/cross-spawn 7.0.6 -> 7.1.2
COPIES head 1 ['7.1.2'] | in range 0
COPIES base 1 ['7.0.6'] | in range 1
RESOLVED head 297 | off-registry 0
NONASCII head lock lines 0 | control planted 1
controls: self FAIL | planted FAIL
LOCKCHECK PASS
```
rc 0. Control (base against itself): LOCKCHECK FAIL, rc 1. Identical to the seat's 11:25 and 13:17 prints and the kit's TRIAL.
- The seat's out/committed-lock-2.json (13:17) and clone/web/package-lock.json are each cmp-equal (rc 0) to the head lock read by GET.

## Alert 13 by kind and number (GET dependabot/alerts/13, 13:20)
open, GHSA-ghv9-86vm-4v8m, critical, npm cross-spawn, web/package-lock.json, development, transitive, vulnerable '>= 7.0.0, < 7.1.0', first patched 7.1.0. Open list [13]; state=fixed 10 rows (control). 7.1.2 is outside the range (lockcheck matcher controls PASS). The alert reads open until landing; that is expected and is the post-landing check in the seat's landing.txt.

## Audits and trees (drive-local Node v24.22.2, npm 11.19.1, HOME and cache in scratch, on GET copies of the two files)
Disclosure: npm audit POSTs the lock's package names and versions to registry.npmjs.org.
- npm audit --package-lock-only --json: base rc 1, {critical 1, total 1}, ONE name cross-spawn via https://github.com/advisories/GHSA-ghv9-86vm-4v8m; head rc 0, {total 0}, no names. No new advisory at either side.
- npm audit --package-lock-only --omit=dev --audit-level=high: rc 0 "found 0 vulnerabilities" at both.
- npm ls --package-lock-only cross-spawn --all: base eslint@9.39.5 -> cross-spawn@7.0.6; head eslint@9.39.5 -> cross-spawn@7.1.2.
- npm ls --package-lock-only --omit=dev --all: rc 0 at both, 11 lines, cross-spawn 0 (control react 5); diff after the first line rc 0. Production tree unchanged.

## Step 5 re-judged from the seat's evidence (vcompare_m185.py, sha256 d4a87088...)
Copies of the seat's out/base-vitest.json (sha256 1fe6abbc...) and out/head-vitest.json (sha256 df448c92...), roots the seat's base/web and clone/web:
```
base files 150 tests 1755 passed 1755 failed 0 pending 0 todo 0 success True outside 0
head files 150 tests 1755 passed 1755 failed 0 pending 0 todo 0 success True outside 0
lost/changed/added (0, 0, 0)
controls: flip (0, 1, 0) | drop (1, 0, 0) | add (0, 0, 1)
COMPARE PASS
```
rc 0. Control (head report against the base tree root): COMPARE FAIL, rc 1. Report startTime: base 11:17:01 AEDT, head 11:30:13 AEDT; 492 of 492 suites passed in each. Whole-suite before and after equal by name.

## Steps inside the security-service stall (11:28:23 to about 12:43), judged
- Before the stall (not affected): head npm ci 11:28:03-05, npm ls, env-info and its diff, both exercises, production audit 11:28:08, lint 11:28:12.
- Inside the stall: head vitest 11:30:12-24; head build and bundle check 11:32:24-29, prodtree and dist diff; commit 11:32:59; Step 7(a) to (h) about 11:33; the first pre-push GET (stopped before any lock or push; push.txt "gh: Not Found (HTTP 404)").
- Re-runs: Step 7(a) to (h), the account, main, matching-refs, open PRs and alert reads were all re-run at 13:17:33 (preconditions fail=0) before the one push at 13:17:49; the read-back at 13:18:01 and my GETs at 13:20 agree. Step 3c re-run by me (above): PASS. Step 5: the head vitest JSON re-judged by me (above): complete, success, names equal; the stall's measured symptom was new processes hanging in _dyld_start and keychain reads blocking, which makes a step hang, not return rc 0 with wrong content.
- NOT re-run by anyone after the stall: the head entra build, check-bundle and the dist byte-equality (11:32). Judged on their recorded rc 0 and printed line, which equal base and the kit TRIAL. See F-1.

## Findings
- Blocker: none.
- Major: none.
- F-1 Minor (evidence, not the change): the head build/bundle check and dist diff ran inside the stall window and were not re-run; accepted on recorded output because the lock change cannot reach the production tree (production tree unchanged, measured above) and the hosted web job re-runs the build at the PR.
- F-2 Note: the seat's evidence squash-body.txt keeps the Co-Authored-By trailer (Claude Sonnet 5.5) and pr-body.txt ends with an ASCII attribution line; the seat disclosed both. Lander's choice.
- F-3 Note: the push came at 13:17:55, after the stamp's push-by and hard stop, under ANSWER-1's new push time (by 16:00); disclosed by the seat.
- F-4 Note (outside the frame, as the stamp names): a cross-spawn bundled inside another package's files, a global npm, and Windows behaviour are not measured.

## NOT addressed by the change
Any alert other than Dependabot alert 13. No override, no audit exception, no manifest change. Nothing deployed; no PR opened, commented or merged by this gate.

GATE B2538: GO WITH FINDINGS @ 827ca2e
