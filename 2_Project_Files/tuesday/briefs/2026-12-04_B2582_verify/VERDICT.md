# VERDICT B2582: G2 gate of MPS seat M189 (MPSCALC-121 real unreadable file browser step, kit B2581F), round 1 of 2

Read-only gate on Opus 5.5. Clocks by `date`: first read 16:25:08 AEDT, verdict written 16:27 AEDT 2026-12-04.
Every git read was a read verb against the seat's clone (`git show`, `git diff`, `git log`, `git --no-optional-locks status`) or a
`gh api -X GET` under the project's `GH_CONFIG_DIR` (the dir exists, `ls -d`; its files were not read). No clone of my own, no npm,
no Playwright, no Vitest run: no finding needed a run. Nothing written outside this folder (scratch copies only in the session
scratchpad).

## Main now
`gh api -X GET .../git/ref/heads/main` at 16:25:48: `3a02955851a938df9e68417285012fee51851c00` = the branch's base. **Main has not
moved** since the seat's last look (16:20:40). Branch ref read back `45f6e9830f3ad4455b95d4e9bbd63be5aa10b26d` = READY sha. Open PRs 0.
`compare 3a02955...45f6e98`: ahead 1, behind 0, files `["web/e2e/feedback-unreadable-file.spec.ts"]`. Check-runs on the head 0 (no PR yet,
as FACT 7 says).

## 1. Does T1 meet the open clause?  YES
- The clause (kit FACT 2, RELAYED from comment 41701 / the description): "an e2e step with a folder drop or a mode-000 file"; "or": one
  real step meets it.
- T1 (`web/e2e/feedback-unreadable-file.spec.ts:68-98` at head): writes PNG-signature bytes to `testInfo.outputPath(...)` (`:70-71`),
  `chmodSync(path, 0o000)` (`:72`), attaches by **path string** through the dialog's own `getByLabel('Attach files')` (`:80`, `:84`), expects
  the alert text `SENTENCE` (`:85`), nothing listed (`:86`), Send enabled after a message (`:87-88`); restores `0o644`, re-attaches the same
  path, expects `['no-read-permission.png']` listed and 0 alerts (`:91-94`). THE PROPERTY (a) and (b) both held in source.
- Nothing injected: over the added lines, `addInitScript|prototype.X =|exposeFunction|route(` count 0 (control: `chmodSync` over the same
  lines 4). The only page-side code T1 runs is `synthetic()` (API routing, `:15-23`) and a read-only `page.evaluate` (`:81`). Each test
  gets its own page/context, so the pasted test's override (`:47-53`) cannot reach T1.
- Sentence equality: `SENTENCE` (`spec:12`) == `REFUSED_UNREADABLE` (`web/src/feedback/words.ts:24` at head), by Python string compare:
  True (control: vs `REFUSED_EMPTY` False).
- Native check (`spec:81-82`): tests `Function.prototype.toString.call(File.prototype.arrayBuffer)` ends `{ [native code] }`. The product's
  read is `file.arrayBuffer()` (`attachments.ts:46`, taken whenever it is a function, so the FileReader branch is unreachable in Chrome);
  `File.prototype.arrayBuffer` resolves through `Blob.prototype`, so an override on either prototype is caught. PC2 proved it can fail.
  It does not by itself prove "nothing injected" in every form (Info I-1), but with the source read above plus the restore leg (b), which
  shows the same file and path are listed once the permission alone changes, the clause is met.

## 2. Can T1 fail?  YES
- PC1 (`logs/step3-pc1-no-chmod.log`): T1 failed at the access check, "Received function did not throw", at `:73` of the edited copy
  (one line removed above it, so the head `:74`); base test passed; "1 failed / 1 passed". A real premise control.
- PC2 (`logs/step3-pc2-override.log`): one-line `File.prototype.arrayBuffer` override at `:81`; T1 failed at `:83` "Expected: true
  Received: false"; base passed. A real premise control (it fails BEFORE the attach, at the native check, as designed).
- MU1 (`logs/MU1-browser.log`): "2 failed"; T1 at `:85` received "Only PNG, JPEG or PDF files can be attached."; base test at `:59` same.
  `logs/MU1-vitest.log`: "1 failed | 2 passed", the failing row "is refused with the approved sentence ..." (`:69`). Matches the table.
- MU2 (`logs/MU2-browser.log`): "2 failed", alert not found at `:85` and `:59`; Vite logged Chrome's own "NotReadableError: ... typically
  due to permission problems ..." for T1 (the real read failure reached the product). `logs/MU2-vitest.log`: "1 failed | 2 passed". Matches.
- The kit PREDICTED Vitest `:76` red under MU1; measured green; the seat recorded it (row `:76` asserts the form is not wedged). Correct.
- Undone: the gate's own `cmp` now: committed spec == `scratch/spec-head.ts` (rc 0); `attachments.ts` at head == `scratch/attachments-before.ts`
  (rc 0); the clone's working-tree `attachments.ts` and spec == those copies (rc 0 each); `git --no-optional-locks status --porcelain`
  empty; clone HEAD = 45f6e98. After-mutant runs: `logs/step3-after-mutants.log` "2 passed", `logs/step3-vitest-after.log` "3 passed".
  The seat's own `cmp` lines are not in its logs (Info I-4); the gate's cmp stands in for them.

## 3. Hosted runner premise  (answer: NOT root; T1's premise is expected to hold; NOT a Major)
- `.github/workflows/ci.yml` at head: the `web` job `runs-on: ubuntu-latest` (`:47`); no `container:` and no `user`/`options` key anywhere
  (`grep -n -i -E 'container|user|sudo|runs-on'` printed only the four `runs-on` lines and the two `sudo` lines; control: `runs-on` hits 4).
  Steps therefore run directly on the hosted VM as its `runner` account, not in a container (where root would be the default).
- The workflow itself relies on non-root: `sudo apt-get update` / `install` (`ci.yml:81-82`).
- The last main web job (run 47269680626, job 144828938618, head 3a029558, success; log by `gh api -X GET .../jobs/<id>/logs`): image
  ubuntu-26.04 (20261129.15.1), "Working directory is '/home/runner/work/MPS-Commercial-Calculator/...'"; `/home/runner` 23 hits,
  `/root/` 0 (control: `npx playwright test` 4 hits). The same log shows Vitest 150/1756 passed and 17 skipped in Playwright.
- What the PR run will do: the stub e2e step (`ci.yml:71-77`) runs T1 as user `runner` (non-root, passwordless sudo, not used by
  Playwright); `accessSync(R_OK)` on a mode-000 file throws, Chrome's read fails, T1 is expected green: 263 passed / 17 skipped / 0 failed
  in that step (DERIVED). The effective uid is never printed in the log, and Linux Chrome's behaviour on a mode-000 file is not measured
  anywhere: both stay UNMEASURED until the PR's run (Info I-2). If either is wrong, T1 fails loudly at a premise or at `:85`, never skips
  (Q-4), so the gate before landing catches it.

## 4. No leak, no flake  (holds)
- File made under `testInfo.outputPath('no-read-permission.png')` (`spec:70`): per-test directory under `web/test-results/` (gitignored,
  kit FACT 8); no fixed path. `finally` restores `0o644` (`:95-97`); `writeFileSync`/`chmodSync` sit before `try`, so a failure there
  leaves no mode-000 file behind. Config `workers: 1`, no retries (`web/playwright.config.ts:30`).
- No shared state with the base test: separate page/context per test; T1 uses only the module's pure helpers and constants.
- Name diff base vs head (`diff out/pw-base-names.txt out/pw-head-names.txt`): exactly the base test moved `:41` -> `:44` and one new row
  `:68`; 279 -> 280 rows. Vitest names: the seat's program compare lost 0 / changed 0 (not re-run by the gate; T1 touches no Vitest file).

## 5. The commit and texts  (holds)
- One commit: parent `3a02955...` (`git log --format='%H %P'`); `compare` ahead 1, the one path only.
- Identity: author and committer `Kam Kreiser <kamil.kreiser@datasec.com.au>` = `git -C '<P>/2_Project_Files' config --local --get
  user.name` / `user.email` (and the clone's local config).
- Subject 92 chars ASCII, ends `(MPSCALC-121)`. Non-ASCII bytes 0 in the commit message, the commit's diff, and all six evidence files
  (control: an em dash counts 3 bytes). Seat/brief/person/card/ruling scan (`B25nn|M18n|seat|Tuesday|Kam|card|ruling|brief|C-20n|product
  owner`): 0 in the message, pr-title, pr-body, squash-subject, squash-body; in `git show` only the author header (`Kam Kreiser`,
  `kamil.`). `landing.txt` and `records-note.txt` name the branch `b2581f/m189-...` (Info I-5).
- No secret: added lines matching `AKIA|secret|password|token|PRIVATE KEY|api key` 0 (control `chmodSync` 4); the seat's gitleaks with a
  planted-canary control (STATUS Step 5) is RELAYED, not re-run.

## Findings
Blocker: 0. Major: 0. Minor: 0. Info: 5.

- **I-1 Info** `web/e2e/feedback-unreadable-file.spec.ts:81` - the native check is one member by a `toString` regex: a bound function
  prints `[native code]` too, and an instance-level or `HTMLInputElement.files` override would not be seen. Sufficient here (the product
  reads exactly that member, `attachments.ts:46`; T1 injects nothing in source; leg (b) discriminates), but the commit body's "no File, Blob
  or FileReader member is overridden" is proved by the source, not by this check alone.
- **I-2 Info** `.github/workflows/ci.yml:47`, `:81-82` - non-root on the hosted runner is DERIVED (runner account, `/home/runner`, sudo
  used, no container), the uid is not printed; Linux Chrome's mode-000 read is unmeasured. The repo itself notes mode-based faults as
  "fragile on CI and when run as root" (`tests/MpsCalc.Api.Tests/ProposalSaveFailureTests.cs:14`), which is why the PR's run must be read
  before landing; T1 fails loudly if wrong.
- **I-3 Info** `web/e2e/feedback-unreadable-file.spec.ts:96` - the comment "so Playwright can clear its output folder" overstates: unlinking
  a mode-000 file needs only the directory's write permission. Restoring is still good hygiene; no change needed.
- **I-4 Info** `.tools/b2581f-m189/logs/` - no `cmp` transcript for the PC/MU undo is kept (grep for `cmp` over logs: 0 files; control
  `passed`: 12 files). The gate's cmp (item 2) confirms the undo.
- **I-5 Info** `1_Project_Definition/Briefs/2026-12-04_B2581F_evidence/landing.txt:2`, `records-note.txt` - name the branch, which carries
  the brief and seat numbers (the kit's prescribed branch name); they are not PR or commit texts, and the squash uses `--subject` /
  `--body-file`, so no number reaches main.

## FOUND / TESTED / HOW
- FOUND: T1 meets the clause with a real mode-000 file through the dialog's input, no in-page injection, sentence byte-equal to
  `REFUSED_UNREADABLE`; PC1/PC2 and MU1/MU2 are real and their red sets match the tables; undo confirmed by the gate's cmp; one commit, one
  path, configured identity, ASCII, no numbers or names in commit/PR texts; hosted runner not root by workflow and log (DERIVED).
- TESTED: source of the diff, spec, `words.ts`, `attachments.ts`, `ci.yml`, `playwright.config.ts` at head; the seat's PC/MU/whole-run
  logs and name lists; GitHub refs, compare, PRs, check-runs; the last main web-job log; evidence texts scanned.
- NOT TESTED: no run by the gate (no clone made: no finding needed one); Vitest name compare and gitleaks RELAYED from STATUS; the hosted
  run of T1 (no PR yet).
- HOW: `git -C '<clone>' show/diff/log`, `cmp`, `diff`, `python3 -I` string compare, `/usr/bin/grep -c -i` each with a positive control,
  `gh api -X GET` under the project `GH_CONFIG_DIR`.

GATE B2582-M189: GO
