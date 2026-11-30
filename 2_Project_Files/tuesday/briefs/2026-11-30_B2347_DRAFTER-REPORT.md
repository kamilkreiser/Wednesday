STARTABLE: YES

# B2347 DRAFTER REPORT (read-only drafter, Opus, for Tuesday s350): kit SEAT-X148, OXPd PR 96 chmod fix

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2347_SEAT-X148_oxpd2-pr96-chmod-fix.md` (134 lines, 9 Stamp slots + last line unfilled) and its `.measured` sidecar (107 claims, `stamp_check.py <kit>` rc 0 at 20:03:57). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2347/` (`ev/` holds every print; `seat-tools/` is the kit's `<src>`). Drafter clock: first `date` 19:55:05, last 20:03:57 AEDT 2026-11-30.

## BLUF
- The alert has ONE cause: `build/tests/test_boot_azbridge.py:186` `os.chmod(path, 0o755)` (the file's only chmod; 0 `os.open`). The fix is `0o700` (the fakes are executables run by their owner; `0o600` would break them). One commit on `b2344/x147-azbridge-restart-after-config` on top of `daca6266`, 2 bytes of one file.
- CodeQL's query (`WeakFilePermissions.ql` at github/codeql main `fc85c87d`, lines 17-35) flags a literal mode when the world digit is non-zero, or the world digit is 0 and the group digit is non-zero: not flagged exactly when `mode & 0o077 == 0`. `0o700` passes that test.
- Prototype (ee89ecfd tarball + daca6266's four files, `diff -r -q` against the daca6266 tarball rc 0) + `apply2347.py`: green `Ran 121 tests` `OK`; BASE + fixed test: `FAILED (failures=2)`, exactly the first-boot and later-boot cells; `RULES: clean (904 files)`; fixed blob `29683a01...`.
- Offline proof `modecheck2347.py`: head `FLAGGED 1 of 1`, fixed `CLEAN (1 calls)`; planted 0o755/0o750/0o701/0o710 fire, 0o600/0o500 do not, a variable mode UNRESOLVED, `os.open` 0o644 FLAGGED.
- `linuxred2347.py` checks whether a red linux log is only the S22 hang: Tuesday's PR 96 log reads `ALLOWED-S22`; four controls print `OTHER` with rc 1.

## Facts re-measured (instrument, clock)
- gh GET 19:55:32 (`ev/origin_reads.txt`): main `ee89ecfd`; b2344 refs 1 = `daca6266`; PR 96 open, head daca6266, base ee89ecfd, mergeable_state `blocked`; open PRs: 96 only; PR-ref open alerts: #6 `py/overly-permissive-file` high, test file, line 186; repo-wide open 0; PR-ref analyses on daca6266: csharp 0, python 1, actions 0; private true.
- Raw GET of the test at daca6266 = X147's AFTER pin `e7210ec1...` (shasum).
- Panes 19:58:12: 3, only `%0 tuesday` matches oxpd|tuesday. `.tools` x148|b2347: 0 (control 2).
- pr_checks_wait.sh: 71 lines, GET-only gh calls, sha256 `7fd2a52d...`.

## STOP-severity checks run on prototype output
Apply refuse-on-second-run (rc 2, fired); modecheck control (fired); red-on-BASE (2 named cells); linuxred OTHER controls (4 of 4 fired); name/card scan of commit message and file (0/0; controls 3/2, `Kamera` 0). NOT run by the drafter (seat-only): clone.py, the commit, the push, the hosted runs, the re-analysis.

## D-decisions (in the kit)
D1 0o700 literal; D2 same branch, PR head moves, B2346 landing pins superseded; D3 the linux-red rule via `linuxred2347.py`; D4 no dotnet.

## Q for Tuesday (defaults assumed in the kit)
- Q1 mode: default 0o700 literal (alt: stat.S_IRWXU = new kit).
- Q2 same branch: default yes (the commission's).
- Q3 allowed linux red: default the S22 method in any `shape:`, printed verbatim (alt b: only `upnlow`, as "that exact cell" may intend; one word changes the kit).
- Q4 names/window: X148, `.tools/b2347-x148`, READY at Step 0 + 75 min.
- (For Tuesday, not the seat) Gate B2346's `landing.txt`/`pr-body.md` pin daca6266 and tree 10e0b250: they need new values after the G2 gate.

## UNMEASURED
That GitHub's re-analysis clears alert 6 (and whether it shows as `fixed` or drops off the PR ref); the push output; whether S22 hangs again; `clone.py` on this run (RELAYED from X147's run). DRAFTER_RULES' NexusAI line ("PR-ref alert read cannot fail") does not hold here: on OXPd that read DID fail (#6 open, python 1), so it is a valid predicate, and the main ruleset's code_scanning rule (RELAYED, B2346) blocks the merge.

## Outside-the-fences disclosure
None crossed. Read-only reads of X147's STATUS and X147's lane log `logs/hosted/job-linux.plain.log` (used as a negative control input; nothing written there). `git init` + `git add` ran ONLY in my scratch copy `d2347/rules` (repo_rules needs an index). The first try was refused by a hook because of an unexpanded `$D`; I re-ran it with the literal scratch path. GETs went to public github/codeql. No az, no push, no PR action, no cd, no delete, no 3_Access_Keys/4_Credentials read (gh used `GH_CONFIG_DIR` only).
