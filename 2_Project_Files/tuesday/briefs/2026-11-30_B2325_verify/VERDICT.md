GATE B2325: GO WITH FINDINGS @ db6b0b4 on main ad9b924

G1 gate reader (Opus, one reader, round 1 of 2), READ-ONLY. Read 12:38 to about 12:50 AEDT 2026-11-30.
Scratch: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2325/. gh api -X GET only; git read verbs only
in the seat's clone (.tools/b2320/head, read, never written). No test run, no server, no hosted host.
Read whole: the kit (149 lines), its sidecar .measured, the drafter report, the seat's STATUS (89 lines); the evidence
logs named below.

MIN-CHECKS: 23 (distinct check names on PR #338's head 80970380, 23 runs, all success; list in landing.txt step 3)

## Findings by severity

No HIGH. No blocking finding.

MEDIUM-1 (product expectation, not code). The hosted UAT site will still show "Datasec" after this lands and deploys,
  in the SEEDED sample customers: their findings are stamped 0.7.2 / 0.1.4 and the seed is idempotent, so their 13
  finding actions read "(the Datasec baseline)" and their PDF cover title "aligned to the Datasec Policy Composer"
  until a demo reset (no reset is approved; drafter Q-5).
  FOUND: ShowcaseSeeder.cs:91 seeds 0.7.3 only for NEW seeds; HostedDemoStartup.cs:89-90 serves a complete seed in place.
  TESTED: Content073ShowcaseTests proves 0.7.2 still reads the old action (by design, versions are immutable).
  HOW: Tuesday should tell the product owner, with the deploy, that "remove them all" is met for new snapshots and
  the Playbook page, and that the sample customers need his word on a reset.

LOW-1 (test coverage). The package diff path `$.modules#snapshot-assessment.blocks` is a whole-list path (blocks carry
  no id), so the 4-path diff alone does not prove that only block[0].text moved; the tests check block[0].text = C3
  but not that block[0]'s other fields and blocks[1..3] are unchanged.
  TESTED: my own id-keyed diff: block 0 differs only in `text`; blocks[1..3] equal; 4 blocks in both. No defect.
  HOW: none needed for this PR (same shape as PR #323).

LOW-2 (line moved). The pin is now at infra/modules/appservice.bicep:144 (a comment line was added at :143). Any
  deploy kit text that cites ":143" must re-read.

INFO-1. Content072HostedDemoTests flips from "0.7.2 is scored" to "0.7.2 is refused (422 ruleset.not-approved, stays
  in-progress)", and its pin assert from Equal to NotEqual. That is the kit's stated move, not a weakening: the
  scored assertion moved to Content073HostedDemoTests (Equal on the pin, 200, version 0.1.5, status draft).
INFO-2. content-072.test.ts:127 now stamps `findPackage("playbook-placeholder","0.7.2")` instead of `playbookPackage`:
  same exact stamp object asserted for 0.7.2; the playbookPackage stamp (0.7.3) is asserted in content-073.test.ts.
INFO-3. Added comment lines re-cite pre-existing ticket keys (e.g. "0.1.4 (HPSMPOC-488) before"); no new key, no
  B-number, seat, card or person name on any added line (0 of 522 added non-data lines; 0 non-ASCII).
INFO-4. No CI has run on the branch (check-runs on db6b0b44: 0); the PR run is the first hosted run of e2e, SQL Server
  and CodeQL on this change.

## 1. The diff (MEASURED)
FOUND: compare ad9b924e...db6b0b44: ahead 1, behind 0, merge base ad9b924e, 44 files; one commit, parents
  [ad9b924e], tree 49ddb5793a92eeb9bc50ad2f3e1f90009d6d4dd1. 9 added (6 data + 3 new tests), 35 modified
  (10 pointer files P1-P10 + 25 moved tests = the kit's 24 + Content072Tests.cs, the seat's NOT IN THE KIT'S LIST,
  `Assert.Equal(9,...)` -> 10 and its test name nine -> ten, same kind as Content071Tests.cs). 0 deleted.
  Content folders (packages/, rulesets/, SeedContent/, client/): 6 rows, all `added`; 0 modified, 0 deleted.
  Nothing under .github/, Migrations/, root scripts/; infra only P7-P9.
TESTED (contents?ref= raw, shasum -a 256):
  web rulesets v0.1.5 = seed 0.1.5.ruleset = b41d6f15aa2c8cc73c83efccde3bbe37502a5ef739bf0d56da7686e710c0c119 (kit)
  web packages v0.7.3 = seed 0.7.3.content = 158b540511163048c388a21e67f79d57b3385c83623a828fe49963820c2ccf7b (kit)
  web source = API seed byte for byte (cmp, both pairs).
  client v0.7.3 e587d2bd1a317f29...; client v0.1.5 c3d0c983f1e487e1... (= sidecar S12).
  canonical (Python json.dumps sort_keys, (",",":"), ensure_ascii=False; sha256): 0.1.5 sha256:a2b1af0905a2b63a...
  and 0.7.3 sha256:7e9a6f4acc53d584... = the kit's two; control: 0.1.4 -> 774164cc..., 0.7.2 -> 5173dcd4... (pinned).
  0.1.4 (6afb1222...), 0.7.2 (76670e23...), their seeds and client copies: equal at base and head.

## 2. Texts and deep diff (MEASURED, own python port of content-072.test.ts diffPaths)
  control 0.1.3 -> 0.1.4 = 11. 0.1.4 -> 0.1.5 = 15 ($.ruleset.version, $.ruleset.title, 13 x
  $.findingRules#R-0xx.remediation.action for R-001 002 003 005 006 007 008 009 010 011 014 015 016).
  0.7.2 -> 0.7.3 = 4 ($.package.version, $.modules#snapshot-assessment.blocks, $.questionSets#snapshot.description,
  $.questionSets#snapshot.ruleset.version). C1, C2 (13 of 13; the old text on all 13 in 0.1.4; R-004/012/013 unchanged),
  C3, C4 equal the frozen texts byte for byte; snapshot set ruleset {snapshot-policy-aligned, 0.1.5}.
  "datasec" in client copies: 0.1.5 0, 0.7.3 0; controls 0.1.4 14 lines, 0.7.2 2 lines. Client-copy diffs also 15 / 4.

## 3. The start-up lock (DERIVED from code at the head, confirmed by the seat's red run)
- What the seed uses: ShowcaseSeeder.cs:91 SnapshotPackageVersion = "0.7.3"; SnapshotRuleset() (:472-475) returns the
  0.7.3 snapshot set's link = snapshot-policy-aligned@0.1.5 (read in the JSON).
- Every DraftRuleset setter at the head (git grep -i over the whole tree, 0 under appsettings*.json, docker, compose,
  launchSettings, e2e, bicepparam): infra/modules/appservice.bicep:144 '...@0.1.5'; infra/tests/test_security_baseline.py:278
  '...@0.1.5'; HostedDemoTests.cs:31 const '...@0.1.5' (used by HostedDemoTests.cs:53, UatLabelTests.cs:128,
  SeedUnitTests.cs:485/:762, InternalNotesScanTests.cs:40); infra/tests/test_hosted_demo_pin.py cross-checks bicep =
  baseline = const. LEFT AT 0.1.4: none (the 7 remaining "@0.1.4" strings are history comments and version lists:
  Content072ApiTests.cs:12, Content072Tests.cs:9, client-content.test.ts:68, content-072.test.ts:2/:70, registry.ts:74-75).
- Old setting (0.1.4) + new package: Program.cs:95 loads rulesets (0.1.4 still loaded); :96 ValidateLoaded passes
  (0.1.4 loaded and draft); :98 logs WARNING "Hosted demo: submits on the DRAFT ruleset snapshot-policy-aligned@0.1.4
  are SCORED ..."; :101-103 HostedDemoStartup.SeedAsync: SeedScores true (DraftScoring + uat), HostedDemoStartup.cs:83-86 CheckSeedRuleset
  throws BEFORE the in-place seed lookup (:89), so EVERY start fails, even with the seed already in the database:
  "The hosted demo seed would score its samples with snapshot-policy-aligned@0.1.5, which is not HostedDemo:DraftRuleset
  (snapshot-policy-aligned@0.1.4): the samples are on the DRAFT content a new customer gets (C-38 C); nothing was seeded."
  App Service restarts it: a crash loop until the setting moves. Nothing is written.
- New setting (0.1.5) + old package: :96 ValidateLoaded throws "HostedDemo:DraftRuleset 'snapshot-policy-aligned@0.1.5'
  is not a loaded ruleset; refusing to start." (HostedDemo.cs:121 + :176). The seat's red run shows exactly this
  (38 of 57 red API/module tests carry that line; evidence/logs/red-dotnet-test.log).
- So the deploy must put the new package and the setting together (an app-setting write restarts the app; set it in
  the same deploy step, or immediately after the package with the outage accepted). See DEPLOY FACTS.

## 4. Tests (MEASURED from the evidence; DERIVED for the diff reading)
- Red first: web targeted run 127 / 114 passed / 13 failed: content-073 fails at load (ENOENT v0.1.5), every moved
  pin fails on 0.7.2-vs-0.7.3 or 9-vs-10 or 21-vs-23; no new test green. dotnet red: module 10 of 76, API 47 of 158,
  all 8 new tests red; compiled (run red). content-072.test.ts was missing from the targeted red run (the seat says
  so; the whole-suite run caught it). Consistent.
- Every moved test read in the patch: only the version / count / list moved, plus the two intended reshapes in INFO-1/2;
  no skip, no assertion removed (0 `Skip`, 0 `it.skip` on added lines).
- By id (my own parse of vitest-base.json and vitest-head.json): base 4345 passed 0 failed, head 4357 passed 0 failed;
  lost 10 = renamed (draft-density x2, content-050/060/061/070/071/072, deck-v3, SnapshotLauncher.b56); added 22 =
  12 content-073 + the 10 renamed; status changed among shared ids: 0. The seat's control (lost 11) is in byid-control.txt.
- dotnet totals base -> head (logs): Rules 164 -> 164; Assessment 302/9 skip -> 307/9 (+5 Content073Tests);
  Reporting 865; Feedback 478; Api 2348/13 -> 2355/13 (+7). Failed 0 at both. Matches STATUS.
- infra: Ran 332 OK at base and head (python 3.14, unittest). The pin: test_security_baseline.py:278 and
  test_hosted_demo_pin.py (bicep = baseline = HostedDemoFactory const) all name 0.1.5.

## 5. Page walk (opened with Read)
- Head screenshots/page_playbook_snapshot-assessment.png: Module 6 of 11 "Snapshot assessment"; the amber callout
  "Questions for HP to vet" reads "These customer snapshot questions are a DRAFT, aligned to a security policy
  baseline, for HP to vet. The questions, their weights and the results they give are not approved." No Datasec.
- Base screenshots/base_page_playbook_snapshot-assessment.png: the same page; the callout reads "...a DRAFT proposed by
  Datasec and aligned to the Datasec Policy Composer, for HP to vet. ..." Everything else on the page is identical.
- walk-head.json: 14 rows + dialog all 0, offHost 0, all 200. Base control: /playbook/snapshot-assessment visible 2.

## 6. Landing texts (this folder)
- pr-title.txt, squash-body.txt: the seat's, unchanged (ASCII; no name, B-number, seat or card id).
- squash-subject.txt: the seat's plus " (#PRNUM)" (main's convention, e.g. ad9b924e "... (#338)").
- pr-body.md: the seat's plus two Deploy-notes sentences: what each mismatched start logs, that a healthy start shows
  the "Hosted demo seed:" line after the start line, and that nothing in the PR deploys. It states "The setting is
  changed by the deploy, not by this PR."
- landing.txt: re-reads, --min-checks 23, the 258 rule, head-pinned squash, read-back [1, ad9b924e, tree 49ddb579],
  and ci.yml file:line for "a merge deploys nothing" (ci.yml:1-3, :14-18, :20-21, :136-143, :573-574; .github unchanged).

## The SQL Server 'error 258' flake (run 46332963800)
FOUND: main push run on ad9b924e, attempt 1: job 141566776603 "api on SQL Server (api-assessment)" failed 2 of 1491:
  SeedUnitTests.H212_a_partial_match_is_not_known_on_both_paths... and FirstVisitWarmupTests.The_first_visit_reads...,
  both SqlException "Execution Timeout Expired ... Unknown error 258" inside EF Core MigrationCommandExecutor
  (a command timeout while migrating the test database), and the aggregate "api on SQL Server" failed on it. Attempt 2
  was in progress at this gate (every other job green).
Touches this change? Not in logic: neither test file is edited, the failure is in migrations before any content is
  read. But SeedUnitTests seeds through HostedDemoFactory.DraftRuleset (now 0.1.5) and SnapshotPackageVersion (0.7.3),
  so a green SQL Server shard on the PR is this change's only SQL Server proof; a 258 there is re-run once, any other
  red is a STOP (landing.txt step 3). The deploy package is made in job `api` (ci.yml:32, :136-143), not in the SQL
  Server jobs, so the flake does not block the deploy package.

## DEPLOY FACTS (for the CONTENT deploy)
- Package: from the main push run of the squash: deploy-api-<merge sha> and deploy-web-<merge sha>. The API package
  gains exactly 2 SeedContent files, `playbook-placeholder.0.7.3.content.json` (209,434 B, sha256 158b5405...7b) and
  `snapshot-policy-aligned.0.1.5.ruleset.json` (133,192 B, sha256 b41d6f15...19); every other SeedContent byte unchanged
  (0.1.4 6afb1222..., 0.7.2 76670e23... must still be present: stamped assessments re-check them).
- Setting, exact value: HostedDemo__DraftRuleset = snapshot-policy-aligned@0.1.5 (was snapshot-policy-aligned@0.1.4;
  infra/modules/appservice.bicep:144). Change it together with the new API; either half alone crash-loops the API.
- Expected start log, in this order: WARNING "Hosted demo: submits on the DRAFT ruleset snapshot-policy-aligned@0.1.5
  are SCORED and labelled DRAFT (HostedDemo:DraftScoring, Q-2 a)." (Program.cs:98), then INFO "Hosted demo seed: ..."
  (Program.cs:104; a complete seed is served in place, nothing written). The start line alone is NOT success: with the
  old setting it prints naming 0.1.4 and the seed check then stops the host.
- Failure lines to watch: "...would score its samples with snapshot-policy-aligned@0.1.5, which is not
  HostedDemo:DraftRuleset (snapshot-policy-aligned@0.1.4)..." (setting not moved) or "HostedDemo:DraftRuleset
  'snapshot-policy-aligned@0.1.5' is not a loaded ruleset; refusing to start." (old API). Rollback = old package AND
  setting back to @0.1.4, together.
- After the flip: a snapshot in progress on 0.7.2 is refused at submit (422 ruleset.not-approved) and stays in
  progress; new snapshots start on 0.7.3; the Playbook snapshot page shows the new callout; the seeded samples keep
  their 0.7.2 / 0.1.4 wording until a reset (MEDIUM-1; no reset without the product owner's word).
