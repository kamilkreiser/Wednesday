# DRAFTER REPORT: KS-1148 CI job set-up brief (SEAT-NAME-TBD)

## 1. Contradictions, card versus ticket and files
1. The card says the two workflows that run on each push to develop are "pr" and "PR Security Gates". Not so. The ticket and files name Security Scanning (security-scan.yml, job dependency-audit) and PR Security Gates (KS-168) (pr-security-gates.yml, job code-security-gates). "pr" is pr-platform-suites.yml, not one of the two. Security Scanning runs on pull_request and dispatch only, NOT on push to develop (trigger block read).
2. The card's "five pushes failed" and "tonight's two runs" were not re-counted. In the run list I read, PR Security Gates and pr both failed on every one of the 4 develop pushes listed for 7 Dec (per-workflow list, 8 runs each, read by gh api).
3. The ticket's counts are stale: audit step now prints tests 75, pass 68, fail 7 (ticket: 59); the shell step now has 7 failed suites (ticket: 2, then 6 in Peter's comment). Only ks949 is item b; ks1401 and ks2366 print "tsx not installed ... run: npm ci", the same install class, so a root npm ci may green them too (prediction only).
4. Repo docs and job comments say Actions is retired; runs on 7 Dec show it runs.
5. Ticket comment cites security-scan.yml lines :66 and :79; at develop's tip they are 65 and 78 to 80.
6. The ruleset on develop and main has deletion, non-fast-forward and pull-request rules, and no required-status-check rule in what I read, so the red checks do not block a merge.

## 2. The two jobs
- Job 1: security-scan.yml, job dependency-audit, lines 65 to 189; step "Audit-contract suites" lines 150 to 189, npm run audit:contract at 178; no install. Missing: install of semver (scripts/audit has own package.json and package-lock.json). Failing line, run 47909541726, job 146942952994, step 7: Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'semver' imported from .../scripts/audit/audit-locks.mjs.
- Job 2: pr-security-gates.yml, job code-security-gates, lines 42 to 102; "All shell test suites" lines 99 to 100. Missing: root npm ci and npm run build -w packages/shared. Failing line, run 47909504439, job 146942819254, step 12: "FAIL — packages/shared is not built (...packages/shared/dist/index.js missing)"; verdict "shell suites: 124 passed, 7 failed, 4 skipped (of 135)".
- Runner node printed v26.13.1 (lts/*).

## 3. Could NOT read or do
- Whether the agent token is refused on workflow files: not tested (card of 7 Sep is the coordinator's claim; no push attempted).
- Today's two running runs; any run after the 7 Dec 20:16Z pushes was not looked for.
- Reasons for 4 of the 7 red suites (blockchain_testing_target, ks1231, ks1560, package_format_gate): only names and one log line seen; owners not searched on the board (left to the seat's plan mail).
- The Mac `2_Project_Files` checkout was stale (its develop ref was not 45e0ad4b), so I read GitHub, not it. Nothing fetched.

## 4. Brief facts that are claims, not my read
Card id, option a text, ruling (card file, read). Kam's 7 Sep "token refused" ruling (not in the brief as fact). KS-1154 rollup-binary cause, KS-1138 and the build failure of workspaces on Linux (ticket comments, marked [T]). "A pull_request run uses the PR's own workflow copy" (general GitHub behaviour, marked [T], untested). Grant row text (read, line 11).

## 5. Lanes (decision J)
launchers.conf lists Secuura/Blockchain and its lanes A, B, C, D, E, F, G, J, K, Q, R, S, T, U, V, W, X, Y, Z, AA. Today's briefs_staged show: BUILD = C (64th to 68th) and U (36th); DEPLOY = D (101st, 102nd); MERGE = K (108th to 110th); BOARD = S (167th to 169th). Lanes with no brief today: A, B, E, F, G, J, Q, R, T, V, W, X, Y, Z, AA (idleness not checked). Note the brief's MERGE/BUILD lane choice is yours; the seat name and pane are SEAT-NAME-TBD, and the model line is MODEL-TBD.

## 6. Security surface?
Yes, a build on a security surface. Dependency Audit validates the dependency-audit gate's own validator (blocking, no continue-on-error); Code Security Gates holds the static security lints plus all shell suites. The edit adds only install/build steps and changes no check's command, so what each enforces is unchanged; but it makes red jobs able to go green, and a root npm ci runs in a workflow with security-events and pull-requests write (security-scan.yml lines 52 to 55), so install scripts are a real question: the brief makes the seat state its --ignore-scripts choice in the plan mail. Suggest the same model tier as the C 68th (Opus-class), coordinator's call.

## 7. Size
Brief: 16999 bytes by wc -c (cap 17000). At-sign count 0. Provenance lines 19, all three-cell form. Final SELF-CHECK line NOT written.
