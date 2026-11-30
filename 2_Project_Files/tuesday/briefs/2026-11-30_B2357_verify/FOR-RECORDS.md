# FOR RECORDS: gate B2357 (G2), PR 96 at 0354bc31, the OXPd boot azbridge restart fix and its CodeQL chmod fix

For the next OXPd records pass. Covers ONE landing (one squash of PR 96, head-pinned to 0354bc31) of two commits:
X147's boot fix (kit B2344 lane B, gate B2346) and X148's one-line test fix (kit B2347, this gate). Every number here
was measured by gate B2357 (Opus, read-only, scratch `fleet/state/s351/d2357/`, prints under `ev/`) unless marked
RELAYED. Verdict: the first line of `VERDICT.md`. Gate B2346's own record (`2026-11-30_B2346_verify/FOR-RECORDS.md`)
stays the record of the boot fix itself; its pins (head daca6266, tree 10e0b250) are superseded for the landing.

## The chain (facts)

- **X147 (kit B2344 lane B):** branch `b2344/x147-azbridge-restart-after-config`, commit
  `daca6266f2e7b9ce5c0a22c15e64ef7d76574bbf` (parent main `ee89ecfd`): boot.sh restarts azbridge after writing its
  config; README step 5; new test `build/tests/test_boot_azbridge.py` (4 cells); ci.yml FLOOR 117 -> 121.
- **Gate B2346 (G1), RELAYED (its first line):** `GATE B2346: GO WITH FINDINGS @ daca626 on main ee89ecf` (findings
  m1, m2, n1, n2, n3; no blocker, no major).
- **Tuesday opened PR 96** on that branch. CodeQL's python analysis of daca6266 read 1 result: alert 6,
  `py/overly-permissive-file`, severity high, `build/tests/test_boot_azbridge.py:186`, `os.chmod(path, 0o755)`. The
  main ruleset's code_scanning rule (CodeQL security high_or_higher) blocks a landing over a high alert.
- **X148 (kit B2347):** ONE commit `0354bc312f004ac39809e02581300d25058f7207` (ONE parent daca6266) on the same
  branch, pushed once (fast-forward): line 186 `0o755` -> `0o700`, no other byte. Subject `Boot azbridge test: its
  fakes are written owner-only (0o700), not world-readable (0o755)`. X148 ended `STOPPED: NEEDS TUESDAY` on the
  pull_request run's linux job (below), with code scanning clean (RELAYED, its STATUS last line).
- **The hosted S12 hang (a fact, not this change's):** pull_request run 46387840235 attempt 1, linux job
  141742555981: `TEST-STEP: dotnet test rc 124, bound 480 s; diagnostic files 30, with a Finished line 29;
  long-running reports 5`; ONE STILL line, `Datasec.Suite.Server.Tests.SignInCellTests.S12_a_1x_call_without_the_one_issued_credential_is_401_with_the_challenge_and_nothing_read(shape: "two")`
  elapsed 00:05:18; failed 0, NU1004 0. The same hosted hang family as the S22 cell on daca6266's PR run (job 141726604073, RELAYED from kit B2347 D3). The
  head's push run linux job 141742522510 was green. PR 96 changes 0 C# files.
- **The re-run (a measurement):** Tuesday re-ran that one job; attempt 2 started 09:21:26Z (20:21:26 AEDT); linux job
  141748908042 success (09:21:30Z to 09:25:27Z), `TEST-STEP: dotnet test rc 0, bound 480 s; diagnostic files 30, with
  a Finished line 30; long-running reports 0`, `total: 3530`, `failed: 0`. Attempt 2's windows, secret-scan and rules
  are carried from attempt 1. Tuesday's waiter: `ALL GREEN: #96 0354bc31... (8 checks, at least 8 expected)` rc 0
  (RELAYED).
- **Gate B2357 (G2, this):** the first line of VERDICT.md.

## What lands (one squash, head-pinned to 0354bc31)

- One commit on main `ee89ecfd` (behind 0); expected tree `5bf9b6e2fb6c64fcfde3649e8f554bca73d6d4cf` (904 files; PR
  96's merge commit 2cc63ecd has this tree). 4 files, as gate B2346 described, with the test's line 186 now
  `os.chmod(path, 0o700)`. sha256: ci.yml b48d4557, test 4943213e, README 01d25dae, boot.sh dcaece3c.
- Code scanning at 0354bc31: csharp 0, python 0, actions 0; alert 6 `fixed`; open on the PR ref 0; repository-wide
  open 0.

## FOR RECORDS (RELAYED from kit B2347 and kit B2344, their words, filled)

- CodeQL flagged the new boot test's chmod of its fake programs (`0o755`, world readable) as a high-severity alert on
  the pull request; the test now sets them `0o700` (owner only), with no other change, and the pull request's
  re-analysis reads 0 open. Branch `b2344/x147-azbridge-restart-after-config`, head
  `0354bc312f004ac39809e02581300d25058f7207`; not yet landed (the squash sha goes here after landing).
- After an agent's read-only diagnosis found the server's azbridge running on the configuration as it stood before the
  boot wrote it, the boot script was changed to restart azbridge after writing its configuration, on every boot; a new
  test runs the boot against fakes of the package manager and the service manager on a first and a later boot, red
  before the change and green after.

## NOT DEPLOYED

The merge changes the repository only. boot.sh reaches the VM only in its custom data (`deploy/azure/main.bicep:427`
into cloud-init, `:539` customData), so the fix reaches the VM only through a later deploy or reimage. Until then the
VM runs the old boot script; the next VM boot under it brings the stale azbridge process back.

## Open after the landing

- The hosted SignInCellTests hang family (S22, now S12 shape "two"): its own fix lane (kit B2355 being drafted,
  RELAYED from the commission).
- Gate B2346's m1 (one failure text for enable and restart) and m2 (README states the conffile question as fact):
  follow-ups, unchanged by 0354bc31.
