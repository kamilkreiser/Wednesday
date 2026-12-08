STARTABLE: YES, once Tuesday stamps it. Main is still 082de15a by GET (20:43:41). The re-base is predicted clean: PR 243's 2 files share 0 paths with X358's 6. The new branch name is free (matching-refs b2827 = 0). The lane folder is absent. No live seat shares a path.

# B2827 drafter report (Tuesday s486, Tue 2026-12-08; drafter clocks by `date`: 20:43:28 first, 20:48:02 last)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2827A_SEAT-X365_oxpd2-qr-timeout-fix-round.md`
  - 9879 bytes (inside the 6-10 KB band), sha256 2169d88a...638f.
  - Sidecar `.measured`: 20 claims, 20 measured; `stamp_check.py` rc 0.
- **Read list: 93344 bytes by program** (`wc -c` on each file or named range at 5d68856f, plus about 10.5 KB for the kit). That is under the 250 KB ceiling, with ranges named.
- **Form:** the X358 kit, keeping its steps, cells, mutant suite and hosted proof. Only the four rulings change it, and they are written as TUESDAY'S ruling:
  - ruling 1 (`PollMargin` = 15 s, `MaxPolls = ceil((WaitLife + PollMargin) / PollInterval)` = 105, T01 and mCapLiteral re-pinned to the relation);
  - ruling 2 (the cap loads the start page; new cell T04 and new mutant mCapStays);
  - ruling 3 (the `:189` space, and the README lines at Hub :30, Server :297 and :305);
  - ruling 4 (STATUS appends a `WORKING:` line per step, checked by the count being at least 10).
- **Gate tier: G1, code only, round 2.** No route, parameter or token path is added. The script only gains one same-origin GET load of a constant path.
- **Model:** claude-opus-5-5, row C2 (`fleet/specs/model-routing.md:92`).

## Owned paths by GET (MEASURED)
- `gh api -X GET compare/main...b2820/x358-qr-page-timeout` returned: diverged, ahead 1, behind 1, merge base f0daf636. The 6 files, each `modified`:
  - `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`
  - `src/Datasec.Suite.Panel/Hub/README.md`
  - `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`
  - `src/Datasec.Suite.Server/README.md`
  - `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`
  - `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`
- These are written to `fleet/state/s486/d2827/kit-tools/owned_x365.txt`.

## Re-base plan and conflict prediction
- **Instrument:** GitHub compare by GET, `f0daf636...main` (= 082de15a). It shows 2 added files, `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs` and `tests/Datasec.Suite.Server.Tests/PhoneLinkCellTests.cs`, and they intersect the 6 owned files in 0 paths.
- Each of the 6 files has the same blob at 09642cbb, f0daf636 and 082de15a (`git rev-parse <ref>:<path>` in the draft clone).
- **Prediction: the re-base applies clean**, and `git diff X358H HEAD -- <6>` comes out empty. This is PREDICTED; the rebase was not run.
- **Plan:**
  - The seat switches to `b2827/x365-qr-timeout-fix` at 5d68856f and rebases onto S2's main.
  - It adds ONE fix commit on top, so the branch carries 2 commits and Tuesday squashes them.
  - X358's branch is never pushed.
- **Hosted numbers at main 082de15a** (`hosted3.py` GET on push run 48027876365):
  - `PASS` with `--total 5851 --rules 1169`, guards 48 and 49, skipped 4 and 21, unit 162.
  - The first try with 5823/1167 printed FAIL 5, which shows the reader fails on wrong numbers (a control).
  - **PREDICTED for X365:** total 5851 + 7 = **5858** (X358's +6 and T04), rules 1169. Local Hub total 75 → 76. The local Server total of 1152 is DERIVED: 1124 at X358 + 28 from PR 243, all in Server.Tests, the only test file 243 touches.
- **PR 242 merge order:** this lands first, and 242 re-bases after it (seat X362, whose kit names `PhoneSignInPage` 5 times).
  - Restoring `:189` makes that line equal main again, so the `-166` hunk shrinks to an insertion. 242 inserts after base :167. DERIVED: this means less conflict surface, not more.
  - The new edits (the constants block at :63-69 and the script at :79-101) stay away from 242's hunks, which insert after base :53, :128, :135 and :167 (242's `git diff -U0` from merge base 09642cbb). This is by line reading, not by the partition program.

## The start-page target and its source line (MEASURED)
- `HubPaths.Prompt` = `/panel/hub/sign-in`, at `src/Datasec.Suite.Panel/Hub/HubPaths.cs:12` (awk NR==12 at 5d68856f; the blob equals main's).
- It is the same target as `ReturnLine` at `PhoneSignInPage.cs:113`.
- It is served as a GET at `src/Datasec.Suite.Server/ServerHost.cs:209`, `app.MapGet(HubPaths.Prompt, PanelRoutes.EntryPageAsync);`.
- Today the script holds that path 0 times. Its only `window.location.href` is the probe's onload to `HubPaths.Phone` (:93).

## Kit tools (`fleet/state/s486/d2827/kit-tools`, sha256 in `tools_sha256_x365.txt`; for S6)
- These five are `cp -n` copies of s484's tools, equal by `cmp`:
  - clone.py 6dc83945...
  - heavy.py df9add82...
  - hosted3.py 969fe376...
  - mutants_c3.py 08e43be7...
  - words.py 1863886b...
- These two are new:
  - owned_x365.txt 7d37524a095427209c171e32f19d7aa71f3423a37e3e3f1bd586f92403290691
  - commit-message-x365.txt 9184ea2e15875700df5eacc9edbce1b93cdfa2f0e276e336b9dd43a966b18793. `words.py` reads it clean (non-ASCII 0), and its control printed `CONTROL FIRED: 13 of 13`.

## D-decisions
- **D1. The margin is a named constant, `PollMargin`, and the cap is `Math.Ceiling`.** The relation then holds with the smallest count, and T01 pins both bounds. The ruling's "+15 s" therefore lives in one name rather than a literal.
- **D2. The re-pinned mCapLiteral is X358's own shape, `(int)(WaitLife / PollInterval)`.** The old value of 400 would pass a `>=` relation, so it could no longer kill anything.
- **D3. T04 sits after T03, not at the class end,** because 242 appends at the class end.

## Questions with defaults (in the kit)
- Q1: the margin is named `PollMargin`. Default (a) yes.
- Q2: 2 commits on the branch. Default (a) yes.
- Q3: no inactivity reset on the cap's start load. Default (a) yes.
- Q4 (Tuesday, report only): a page re-drawn by Continue now goes to the start page 315 s after its own load even if the host's wait is still live. The host's end bounds every case anyway. Default (a) accept, as inside ruling 2.

## Partition
- X364 and X363: their kits name none of the 6 paths (grep -c 0 each). X360 and X361 also read 0.
- X362 names `PhoneSignInPage` 5 times. It is ordered after this kit, as the merge order says.

## What was never run
- No build, compile, test, mutant or rebase. The T01, T04 and P02 texts and the 10 mutant predictions were never run on a real output.
- The predicted totals (Hub 76, Server 1152, hosted 5858) are DERIVED or PREDICTED.
- No partition program was run for 242. The overlap reading above is by line, not by program.
- UNMEASURED on the device: whether the M577 follows a script `location.href` to `/panel/hub/sign-in`; the latency per poll.

## Outside the fences
- **Written:** the kit, its `.measured`, this report, and scratch under `fleet/state/s486/d2827/` (draft clone with `invalid://no-push`, kit-tools, hosted logs, a first `--init` sidecar moved there).
- **Not opened:** no credential or key file. `GH_CONFIG_DIR` was used as a variable for GETs only.
- **Not touched:** no card was read; no HTTP to any hosted host.
- **Refused by hooks:** one `rm -f` (nothing deleted) and one `====` echo.
- **One slip:** one subshell `(cd /dev/null)` ran inside a command. It changed nothing.

READY B2827: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2827A_SEAT-X365_oxpd2-qr-timeout-fix-round.md
