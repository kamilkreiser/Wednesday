# VERDICT B2541: G1 code-only gate, Security Composer cross-spawn lockfile change (Part B of kit B2529B)

Reviewer: independent, read-only (Opus). Clock 13:31:43 to 13:34 AEDT 2026-12-03 (date).
Scratch and copies: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s370/d2541/
Form, fences and checks: commission B2538 (read whole), with B2541's differences. Part R is not judged here.

## Head and base, re-read by GET (project GH_CONFIG_DIR, gh auth status: kamilDatasec, keyring)
- main = 4f1c302d53391819637ce0c623586610cfa7cc6b (one parent 58ccf134). Equal to S2; not moved.
- refs/heads/b2529b/composer-cross-spawn-alert-30 = adc0fd883bd0a2b95f998528dcd34a9b5dcbc729; matching-refs heads/b2529: that one row only.
- compare main...adc0fd88: status ahead, ahead 1, behind 0, merge base 4f1c302d, files 1: package-lock.json +3 -3 modified.
- Commit adc0fd88: one parent 4f1c302d; author and committer kamilDatasec / 88359143+kamilDatasec@users.noreply.github.com (= slot S9, = main's author); message = the kit's Step B6 subject and 12-line body exactly, one blank line, one Co-Authored-By trailer (Claude Opus 5.5, the seat's level per Q-4). No ticket key, B-number, seat id, card id or person's name in the message.
- Open PRs 0. actions/runs?head_sha=adc0fd88 total_count 0 (expected: CodeQL default setup runs once a PR exists).

## The diff against the kit (THE PROPERTY)
- The patch (compare API) changes exactly three lines inside "node_modules/cross-spawn": version 7.0.6 -> 7.1.2, resolved cross-spawn-7.0.6.tgz -> cross-spawn-7.1.2.tgz, integrity uV2QOWP2... -> sha512-8BPK2r+s...DEOgPg== (equal to the kit's FACT 4 registry value and the seat's B1 re-read). "dev": true, license and the dependencies block are context lines.
- Blobs by contents API and git hash-object of the raw GET bytes: head lock 3f8abfa2c74d074a3a0b9804af3c421c721f60af (= kit prediction, = seat READY line); base lock d1b88edf6de573150aba844dc5d26647e67fd411; package.json 7e6304c142dd19b84c3e6e044d7f9a2c17ad0872 at both. All 12 package.json paths by recursive tree GET: same path list and same blob at base and head (diff rc 0). No manifest change.
- Field diff by program on the entry: changed keys ['integrity', 'resolved', 'version'], key-set difference empty, dev True, dependencies path-key ^3.1.0, shebang-command ^2.0.0, which ^2.0.1 (unchanged).
- The seat's out/committed-lock.json, clone/package-lock.json and out/regen/upd/package-lock.json are each cmp-equal (rc 0) to the head lock read by GET; out/regen/ctl/package-lock.json cmp-equal to the base lock. Clone log: adc0fd88 on 4f1c302d, porcelain 0.

## Step 3c re-run (checks_c118.py extracted by program from the kit, sha256 a6f64bae..., equal to the READ LIST and the seat's copy)
Over the GET copies of the base lock, the head lock and alert 30 read by GET now (13:32:19):
```
ENTRIES 349 -> 349 | added 0 | removed 0 | changed 1
  CHANGED node_modules/cross-spawn 7.0.6 -> 7.1.2 dev | other fields changed: []
ROOT entry equal True
ALERT 30 open GHSA-ghv9-86vm-4v8m cross-spawn '>= 7.0.0, < 7.1.0' | matcher controls PASS
MATCH base | copies 1 ['7.0.6'] | in range 1 VULN ['node_modules/cross-spawn']
MATCH head | copies 1 ['7.1.2'] | in range 0 clear []
CONSUMER head node_modules/eslint declares ^7.0.6 -> node_modules/cross-spawn 7.1.2
CONSUMERS base 1 / head 1
RESOLVED head 326 | off-registry 0 | control planted 1 | workspace links 11
NONASCII head lock lines 0 | control planted 1
```
= the kit's FACT 5(d) exactly. Control (base lock twice): changed 0, MATCH head in range 1 VULN.

## Alert 30 by kind and number (GET dependabot/alerts/30, 13:31)
Number 30, open, GHSA-ghv9-86vm-4v8m, critical, npm cross-spawn, manifest package-lock.json, development, transitive, vulnerable '>= 7.0.0, < 7.1.0', first patched 7.1.0. Open list [30]; state=fixed 29 rows (control). 7.1.2 is outside the range (matcher controls PASS). It reads open until landing; that is the post-landing check in landing.txt.

## Audits and trees (drive-local Node v24.22.2, npm 11.19.1, HOME and cache in scratch, on GET copies of the lock and the 12 manifests)
Disclosure: npm audit POSTs the lock's package names and versions to registry.npmjs.org.
- npm audit --package-lock-only --json: base rc 1, {critical 1, total 1}, ONE name cross-spawn via GHSA-ghv9-86vm-4v8m; head rc 0, {total 0}, no names. No new advisory.
- npm audit --package-lock-only --omit=dev --audit-level=high: rc 0 "found 0 vulnerabilities" at both.
- npm ls --package-lock-only cross-spawn --all: base eslint@10.16.0 -> cross-spawn@7.0.6; head eslint@10.16.0 -> cross-spawn@7.1.2.
- npm ls --package-lock-only --omit=dev --all: rc 0 at both, 163 lines each, cross-spawn 0 and eslint@ 0 (control: '@' 162; the full tree without --omit=dev names cross-spawn 1); diff after the first line rc 0. Production tree unchanged.

## Step B5 re-judged from the seat's evidence (vcompare_c117.py, sha256 f3817c06..., = the READ LIST)
Copies of runs/base_whole.json (sha256 b6dfc6ad..., vitest startTime 13:20:37) and runs/head_whole.json (sha256 cd311234..., startTime 13:23:53), roots /repo:
```
base files 326 tests 3345 passed 3342 failed 2 pending 1 todo 0
head files 326 tests 3345 passed 3342 failed 2 pending 1 todo 0
lost/changed/added (0, 0, 0)
RED base = RED head = the two packages/content/src/citations.test.ts rows (SOW text withheld)
controls: flip (0, 1, 0) | drop (1, 0, 0) | add (0, 0, 1)
```
rc 0. Control (head against a wrong root): lost/changed/added (3345, 0, 3345). Whole set equal by name; the red set is the kit's predicted pair at both.
- runs/base.log and runs/head.log: every === RC line equal (versions, lint, format_check, typecheck, build 0; vitest_whole 1; content_check, demo_check, hash_values, ls_cross_spawn, exercise 0); image v22.23.2 / 10.9.8 at both; content lines "release-draft is current (5679855b...f104)" and "release-demo is current (5db37614...2c1d)" and the two hash values identical at both; exercise "FROM eslint -> node_modules/cross-spawn 7.0.6|7.1.2 sync status 0 out true", "async code 0 out true".
- Database suites (logs/b2-base-2.log and logs/b4-head.log, test-db.sh rc 0 each): Test Files 39 passed (39) / Tests 674 passed (674) and Test Files 83 passed (83) / Tests 1563 passed (1563) at base and at head: equal.
- docker build --target ci rc 0 at head (the image's npm 10.9.8 ran npm ci over the new lock) and --target web rc 0 (logs/b4-head.log 13:23:27, 13:27:21).

## CONTENT_HASH (Kam's deploy refusal for a changed content release)
contents API blobs: content/release-demo/CONTENT_HASH 23cd95f58dd0ceabecac0c3f5796aeba9b0edd62 and content/release-draft/CONTENT_HASH 09d597c64f07d19c98aeb0859086499ea74300b7 at BOTH 4f1c302d and adc0fd88. Unchanged. No content/ path in the compare. No Blocker here.

## Nothing deploys
contents .github at head HTTP 404; actions/workflows total 2: Dependabot Updates and CodeQL (both dynamic). The seat opened no PR and ran no az. A merge to main starts only CodeQL.

## Steps inside the security-service stall (11:28:23 to about 12:43) or the Docker gap (about 13:17 to 13:18), judged
- In the stall: B0 (clone, one fetch, branch at S2) and the first B1 reads (gh 404s). Re-run: B1 whole at 13:01 and 13:16:30 after the gh token returned; the clone's base is proven by the GET-read parent of adc0fd88 = S2 and the clone log above.
- In the Docker gap: the first B2 attempt (13:17:26 to 13:17:35) failed to reach the daemon (nothing built, its base.log quarantined). Re-run: B2a/b/c at 13:20:08 to 13:22:56, all rc 0; every Part B artefact I rely on (base and head JSONs, logs, commit 13:27:49, push 13:28:29) is from after 13:19. B3 regeneration (host npm, no docker) is re-proven by my own GET-copy checks above.
- Nothing judged on stall-window output alone.

## Findings
- Blocker: none.
- Major: none.
- F-1 Minor (evidence, not the change): the seat's STATUS keeps a stale BLUF ("Step 0 in progress", line 8) and the superseded BLOCKER, NOT RUN and STATE AT THIS STOP sections above the resumed ones (appended per ANSWER-1, but never marked superseded); the READY line and the later sections are correct. A reader of the top of the file is misled.
- F-2 Note: deviations the seat disclosed, none with an effect on the change: two docker verbs outside heavy.sh at 13:18 (daemon down); the first B2 chain ran B2b and B2c after B2a failed; B3 regeneration ran out of the kit's order.
- F-3 Note: squash-body.txt keeps the Co-Authored-By trailer (Claude Opus 5.5) and pr-body.txt carries no attribution line. Lander's choice.
- F-4 Note: the lock's integrity equals the kit's FACT 4 registry value and the seat's B1 npm view; I did not re-run npm view (outside the allowed verbs).
- F-5 Note (outside the frame): the demo VM's running images carry cross-spawn 7.0.6 until a later deploy (kit FACT 9); Windows behaviour, the npm CLI's bundled modules and hosted CodeQL on the PR are not measured. pr-body.txt does not mention the demo images or Windows.

## NOT addressed by the change
Any alert other than Dependabot alert 30. No override, no audit exception, no manifest change. Nothing deployed; no PR opened, commented or merged by this gate.

GATE B2541: GO WITH FINDINGS @ adc0fd8
