GATE B2357: GO WITH FINDINGS @ 0354bc3 on main ee89ecf

# Gate B2357 (G2, Opus, read-only): PR 96 at 0354bc31 (X147's boot fix + X148's chmod fix), landing texts for ONE squash

Commissioned by Tuesday s351. Reads 20:26:38 to 20:31:54 AEDT 2026-11-30 (`date`). gh under the OXPd GH_CONFIG_DIR,
GET only (refs, pull 96 and its files and commits, compare, commits, trees, tarballs of ee89ecfd, daca6266 and
0354bc31, check runs, run attempts and jobs, 9 job logs, code-scanning analyses and alerts, branch rules). No PR edit,
comment, merge or re-run; no az, Jira, mail or board. No clone of the origin: the three tarballs instead. The seat's
clone was read only (`config --local --get user.email`, compared in process and never printed; `rev-parse`;
`status`). Scratch `fleet/state/s351/d2357/` (tarballs `tar/`, own copies `green/` `red/`, planted controls `plant/`,
tools `tools/`, logs `hosted/`, prints `ev/`).

## Inputs, as read

The commission (11 lines); kit B2347 whole (135 lines, with its stamp); X148's STATUS (109 lines); gate B2346's
VERDICT, landing.txt, pr-body.md, squash-subject/body, FOR-RECORDS; Tuesday's `pr96_checks2.out`. Origin at 20:27:00
(`ev/origin_reads.txt`): main `ee89ecfd`; `b2344` refs 1 (`0354bc31`); PR 96 open, head 0354bc31, base ee89ecfd,
mergeable true, `clean`; open PRs 1; private true.

## THE G2 BRIEF, items (1) to (7), at 0354bc31

1. **daca6266..0354bc31:** compare ahead 1, behind 0, 1 commit; ONE parent daca6266 (git/commits). Files 1 row, `M
   build/tests/test_boot_azbridge.py` +1 -1; the patch's only change `-            os.chmod(path, 0o755)` / `+
   os.chmod(path, 0o700)` (hunk header `@@ -183,7 +183,7 @@`, the 3-line-context form of `@@ -186 +186 @@`). Tarball
   `diff -r -q` daca6266 vs head: 1 entry (the test); `diff` of it `186c186` only; `cmp -l` 2 bytes; 10861 bytes both.
   sha256 at head `4943213e...` (= X148's AFTER pin, `cmp` to the frozen file rc 0); blob `29683a01...` (`git
   hash-object`, = GitHub's). Author and committer email == the seat clone's configured user.email: True / True
   (control False). Stored message 380 bytes, 6 lines, `diff` to the kit's `commit-message.txt` rc 0.
2. **ee89ecfd..0354bc31:** compare ahead 2, behind 0, merge base ee89ecfd; 4 files: M ci.yml +1 -1, A test +256, M
   README +4 -1, M boot.sh +4 -1. Tarball `diff -r -q` base vs head: exactly these 4 entries. sha256 ci.yml
   `b48d4557`, README `01d25dae`, boot.sh `dcaece3c` = X147's AFTER pins (and = the daca6266 tarball's); blobs 2696e27b,
   c8747756, 8a61b47b = B2346's. src/ and deploy/ trees: `diff -r -q` rc 0 each. Head tree 5bf9b6e2, 904 blobs.
3. **modecheck2347.py** (sha256 03bfadae, = the kit pin) on the head's file: `MODE 186 os.chmod 0o700 ok`, `CLEAN (1
   calls)` rc 0. Controls: daca6266's file `FLAGGED 1 of 1` rc 1; a planted `0o750` copy `FLAGGED 1 of 1` rc 1.
4. **Own copies (Python 3.14.10):** head tarball: `Ran 121 tests`, `OK`, rc 0, FAIL 0, ERROR 0, ok 121; the 4
   azbridge cells ok. ee89ecfd tarball + head's test + head's ci.yml (`diff -r -q` to head: only README and boot.sh
   differ): `Ran 121 tests`, `FAILED (failures=2)`, rc 1, FAIL 2, ERROR 0, ok 119; the FAILs exactly
   `test_a_later_boot_...` and `test_first_boot_...`; the 404 and cannot-start cells ok.
5. **Code scanning** (20:29:19): analyses on refs/pull/96/head for 0354bc31: csharp 0, python 0, actions 0
   (daca6266's: python 1). Open on the PR ref 0; the PR ref's only alert `6 fixed py/overly-permissive-file high
   build/tests/test_boot_azbridge.py 186` (fixed_at 09:09:46Z); repository-wide open 0 (all alerts: #4, #5 dismissed,
   SignInRoutes.cs:75/:82). `CodeQL` 141742857826 and `Analyze (python)` 141742537927 success.
6. **Jobs and attempts** (`ev/checks_reads.txt`, `ev/attempts.txt`): 12 check runs, 8 names, all `completed success`.
   Push run 46387830355 attempt 1: linux 141742522510, windows, secret-scan, rules success. Pull_request run
   46387840235: **attempt 1** linux 141742555981 **failure** (others success); **attempt 2** (started 09:21:26Z =
   20:21:26 AEDT, Tuesday's re-run) linux 141748908042 success, ran 09:21:30Z to 09:25:27Z; its windows, secret-scan,
   rules carry attempt 1's clocks (not re-executed). Both attempts checked out merge 2cc63ecd (tree 5bf9b6e2 = head
   tree). So the linux results are: push attempt 1 green, PR attempt 1 red, PR attempt 2 green. Logs: linux push and
   PR attempt 2 each `total: 3530` x2, `succeeded: 3526`, `skipped: 4`, `failed: 0`, `GUARD: clean (32 files)`,
   TEST-STEP rc 0 30/30, 0 long-running; proof2324.py PASS on both (control, attempt 1: FAIL 4). windows both runs
   3530/3509/21/0, `GUARD: clean (33 files)`. rules both runs `Ran 121 tests`, `UNIT-TEST FLOOR: ran 121, floor 121`,
   `RULES: clean (904 files)`, 4 azbridge cells ok. secret-scan both `PLANTED-CONTROL` lines, `no leaks found`.
   `failed Datasec.`/`NU1004` 0 in all 9 logs. **The gate's own linuxred2347.py on attempt 1's log:** `COUNTS
   test-step-124 1 still 1 still-S22 0 failed/NU1004 0 error-lines 1`, `OTHER rule 2` rc 1 (control: the same log
   with the S12 name replaced by S22, 6 replacements: `ALLOWED-S22` rc 0). By eye: the one STILL line is S12 shape
   "two", elapsed 00:05:18, the only `##[error]` is `Process completed with exit code 1.`. Recorded as FINDING F1,
   not a block: PR 96's file list holds 0 C# files of 4 (control: the 4 match .sh/.md/.py/.yml).
7. **Names / card ids:** scan.py over the commit message: name 0, card 0 (email 1 = the Co-Authored-By noreply;
   controls name 1, card 2). words.py: every class 0.

## Ask 2: the squash of 0354bc31 onto ee89ecfd

Exactly X147's four files; three at X147's gated content (sha256 and blob equal), the test equal to daca6266's but
for line 186 (`186c186`, 2 bytes). PR 96's merge commit 2cc63ecd: parents ee89ecfd,0354bc31, tree 5bf9b6e2 = head
tree, so the squash's tree is expected 5bf9b6e2 (DERIVED: behind 0).

## Findings

No blocker, no major.

- **F1 (hosted, not this change):** pull_request run 46387840235 attempt 1, linux job 141742555981 stopped at the
  480 s bound with `SignInCellTests.S12_a_1x_call_without_the_one_issued_credential_is_401_with_the_challenge_and_nothing_read(shape: "two")`
  still running (5 long-running reports, Finished 29 of 30). The SignInCellTests hosted hang family: S22 on
  daca6266's PR run (RELAYED, kit B2347 D3), S12 now; it passed on re-run. Fix kit B2355 is being drafted (RELAYED,
  the commission). Never a reason to block a change with 0 C# files.
- **F2 (process):** the green `linux` of the pull_request run is a re-run (attempt 2); attempt 2's three other jobs are
  attempt 1's results carried over. The check-runs list shows only attempt 2's ids, so a reader of the check list
  alone does not see the attempt-1 failure. The lander should read the attempt (landing step 2 names it).
- **F3 (kit tool scope):** linuxred2347.py allows only S22 by name; it correctly read the S12 hang OTHER, and X148
  stopped as its kit said. A family-wide rule is B2355's to define.
- **Carried from B2346, unchanged by 0354bc31:** m1 (enable and restart share one failure text), m2 (README states
  the conffile question as fact), n1 (403/404 leaves azbridge as the package left it).
- **n1 (info):** modecheck counts 1 call; the three `os.makedirs` (lines 154 to 156) take no mode and are not counted;
  CodeQL's python 0 agrees (X148's L5).

## Ask 3: the landing texts (this folder)

`landing.txt` (re-read main first; step 1 merge-tree check; `pr_checks_wait.sh` with `--min-checks 8`; ci.yml at the
head with line numbers, 0 deploy lines; code scanning, any open alert a STOP; `gh pr merge 96 --squash
--match-head-commit 0354bc312f004ac39809e02581300d25058f7207` with the subject and body files; then main's push run).
`pr-body.md`: a REPLACEMENT for the live body (the live body = B2346's pr-body.md plus one trailing newline; it says
"one commit" and names no chmod: `grep -c -i -E 'chmod|0o700'` 0); it now names the second commit, the PR run's
linux re-run and CodeQL's 0; its workflow and deploy sentences checked at the head (ci.yml 252 lines; triggers 3 to
9; contents read 11 to 12; jobs 24, 85, 114, 231; FLOOR line 245; main.bicep :427 and :539). The PR title is
unchanged (live title = B2346's pr-title.txt). `squash-subject.txt` (132 bytes, `(#96)`), `squash-body.txt` (1713
bytes, 30 lines, max 69 columns; says the fix reaches the VM only through a later deploy or reimage). `FOR-RECORDS.md`.
Scans: `build/squash_scan.py` from the head tree: `SQUASH-SCAN: clean` rc 0 (control rc 1, found 2). words.py over
subject, body, pr-body: every class 0; 4 non-ASCII bytes in pr-body.md = the attribution emoji (control 13 of 13).
scan.py: name 0, card 0 in all three (body email 1 = the noreply).
