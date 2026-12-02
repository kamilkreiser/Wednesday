STARTABLE: YES (lane B / U2 release core, seat X215: 23 new files in two new folders of existing projects, no modified file, no csproj/slnx/lock line; disjoint from X214, X216, X217, X211, X213 and the landed pull request 149; ONE G1 gate, round 1 of 2; stamp_check 132 of 132 measured, rc 0)

# B2531B drafter report: kit X215, OXPd Universal Print release core (plan lane U2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2531B_SEAT-X215_oxpd2-up-release-core.md` (304 lines, `wc -l`) and its sidecar `.measured` (132 lines). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2531B/`. Drafter clocks: first `date` 10:21:51 AEDT, last 10:33:34 AEDT (both printed by `date`).

## BLUF
1. **Startable now.** The lane only ADDS: 16 product files (15 `.cs` + `README.md`) under `src/Datasec.Suite.UniversalPrint/Release/` and 7 test files under `tests/Datasec.Suite.UniversalPrint.Tests/Release/`. Neither folder exists at BASE (`ls -d`, MEASURED). Both projects are already in the slnx (`Datasec.Suite.slnx:63` for the tests) and neither csproj has a `Compile` item, so **no slnx, csproj or lock line is needed** (DERIVED from the two csproj files, read whole). The commission's first question for a lane that needs an slnx entry does not arise.
2. **The design:** `UserMatch` (whole value, case-insensitive, over {UPN, mail}, each switchable until spike S9), `ReleaseGrants` (one grant per device from one sign-in event; single use; bound to its device; 300 s on the monotonic clock; ended by that sign-in's end or the device's next sign-in; bounded), `ReleasePlan` (made ONLY by a redeemed grant: Pull = the user's held jobs capped at 100; Secure = the user's own picks or nothing), `JobMap` (cloud job to printer job and back, bounded, swept by age), `LinkLedger` (32-hex one-use links, 60 s). A `ReleaseError`/`ReleaseException` pair with fixed messages, the `RegistrationError` form.
3. **71 cases in 31 cells; 17 mutants**, each decided by its own row's clause (the "Decided by" column). UniversalPrint executable `Total: 352` -> `423` PREDICTED; hosted total 4401 -> 4472 and rules 1027 -> 1050 on BASE `7e2c053c` (PREDICTED; S2 re-derives).
4. **Gate: G1** (`model-routing.md:108`, security surfaces): the grant is what stops the device token's any-user reach (design `:681`) from becoming any user's release.
5. **Main moved while drafting:** `7e2c053c` -> `d4b212aa` (pull request 149, the 10 Panel files, push run `46995247352` in progress at 10:33). The kit's BASE rule allows it; S2 re-pins.

## Facts re-measured (instrument; control)
- main `7e2c053c87471b9c8101e32e0d009231b1ac1b3d` at 10:2x, then `d4b212aa78225eded6ff12fcd648bd47ba214a58` at 10:33 (`gh api -X GET git/ref/heads/main`); `compare` ahead 1 behind 0, one commit (#149), 10 files all `src/Datasec.Suite.Panel/**` or `tests/Datasec.Suite.Panel.OneDrive.Tests/**`.
- Pull request 149's files at 10:2x: 10, none under UniversalPrint (`pulls/149/files`).
- `matching-refs/heads/b2531` 0 rows (control `heads/b25` 9 rows).
- `<project>/.tools/` names matching `x215|b2531`: 0 (control `x21`: 3) (`ls | grep -i -c`).
- `heavy-slots`: `2\n` (`od -c`).
- Tarball of `7e2c053c`: 1027 files, 0 archive paths matching `certificates|/keys/|.key$|.pem$` (`tar -tzf | grep -c -i -E`), and the extraction also excluded them.
- Main's push run `46987777940`: 7 check runs `completed success`; linux `total: 4401` x2, `skipped: 4`, `failed: 0`, guards 40 / 38; windows `total: 4401` x2, `skipped: 21`, guards 41 / 39; rules `Ran 146 tests`, floor 146, `RULES: clean (1027 files)` (job logs with `--allow-escape-sequences`, 78429 / 73494 / 43133 bytes; `grep -o -i -E | sort | uniq -c`). UniversalPrint test dll `passed (12s 683ms)` on linux.
- UniversalPrint test census (indented patterns; column-1 `^\[Fact` 0 and `^\[Theory` 0): `[Fact` 158, `[Theory` 40, `[InlineData(` 174, `[MemberData` 4 over a 5-name catalogue: 352 cases (DERIVED). Labels in use C 21, K 8, L 8, R 5, T 17, X 2; the kit's two-letter labels UM/RG/RP/JM/OL/RS are unused.
- `SurfaceTests.cs:234` bans `System.Net` (and identity/logging) for the WHOLE library; L02/L04 judge only the `Registration` namespace (`:14`, `:205`, `:258`).
- **The Server publish carries this library** (`Server.csproj:9` -> Jobs, `Jobs.csproj:6` -> UniversalPrint): release guard G4 on the oxpd1 edition refuses a file holding `/oxpd2` (`release_guard.py:47`), so the kit's Step 7 (3) counts `oxpd2` in added lines (must be 0). I first wrote the opposite in FACT 12 and corrected it before finishing.
- Tools: six copied with `cp -n` from `fleet/state/s367/d2523A/seat-tools/`; `heavy.py` sha256 `df9add82...9c28` equals the commission's; the other five equal kit X211's list.

## D-decisions (all Tuesday's defaults; FROZEN names in the kit)
D1 error/exception; D2 `CloudFlavour`; D3 `SignInEvent`, `HeldJob` (fixed-mask `ToString`, the `SessionKey` 1-to-128 printable-ASCII rule); D4 `UserMatch`; D5 `ReleaseGrantId`/`ReleaseGrantOptions`/`ReleaseGrants` (Issue, Redeem with a fixed order of checks, EndSignIn, Count); D6 `ReleasePlan` (no public constructor or static: only Redeem makes one); D7 `JobMap`; D8 `LinkLedger`; D9 the folder README. Private field names the mutants need are frozen in the kit.

## Q-questions for Tuesday (each with its default)
- Q-B1 grant life: 300 s (design `:679`'s platform maximum idle); alt. F59's 10-30 s.
- Q-B2 match form: whole value, case aside, no `mailto:` removal; alt. accept a `mailto:` prefix.
- Q-B3 single use: yes (PLAN.md `:72`); alt. until sign-out. With the default, U6 issues a fresh grant from the live session for a second release.
- Q-B4 Pull over the cap: take the first 100, the rest stay held; alt. refuse.
- Q-B5 link ledger now: yes (plan lists it; 2 files, 4 cells); alt. wait for X213.
- Q-B6 WrongDevice keeps the grant: yes; alt. remove.
- Q5 Opus, ONE G1 gate, round 1 of 2. Q6 names `X215`, `b2531b-x215`, branch `b2531b/x215-up-release-core`, READY Step 0 + 240, push by + 210.
- **For Tuesday, not a kit question:** lane A (X214) shares the test project and the product assembly. A type it might add named exactly `Release` in `Datasec.Suite.UniversalPrint` or `Datasec.Suite.UniversalPrint.Tests` would collide with this lane's namespace. Check lane A's kit before stamping both.

## Partition check (commission line 11)
- Owned: `src/Datasec.Suite.UniversalPrint/Release/**`, `tests/Datasec.Suite.UniversalPrint.Tests/Release/**` (PLAN.md `:72`, verbatim).
- Lane A (U0): `src/.../Ipp/**` and the ROOT-LEVEL files of the test project. They are disjoint from this lane by path, but A and B share the test project and its heavy lock queue, and they share no file.
- Lane C: Panel paths. The Panel project does not reference the library: its csproj names UniversalPrint only in an `InternalsVisibleTo` (MEASURED). Lane D: Identity.Entra paths. X211: Server paths. X213: no code. PR 149: Panel paths, now landed.
- **No overlap; no shared csproj, lock, slnx or props line.**

## Chain inputs (each produced by an earlier step or present at BASE)
Printed in the kit's CHAIN INPUTS table: Step 1 needs the tools (present in `<d>/seat-tools/`) and S2. Step 2 needs the clone (Step 1). Step 3 needs THE DECISIONS and the reading (Step 2). Step 4 needs the built BASE and the 23 files (Steps 1, 3). Step 5 needs the json (Step 3) and the compile pass (Step 4). Steps 6-8 follow in order. No step needs a file that a later step makes.

## UNMEASURED
- No C# of this lane compiled. Every cell, mutant and total is PREDICTED. Step 4 compiles each mutant before the green run.
- The UniversalPrint `Total: 352` is a census, not a run: the per-project total is not printed in the hosted logs.
- Which value Universal Print puts in `job-originating-user-uri` (spike S9). Whether Entra UPN/mail compares case-insensitively is GENERAL KNOWLEDGE.
- That `TestClock`'s monotonic clock drives `TimeProvider.GetElapsedTime` as the kit uses it is DERIVED from its source (`TimestampFrequency` = ticks per second). It was not run.
- The 120-minute heavy estimate is DERIVED.
- `d4b212aa`'s push-run numbers: the run was in progress at 10:33.

## Outside the fences (disclosure)
- I wrote only the kit, its `.measured` sidecar, this report, and scratch files under `fleet/state/s368/d2531B/` (tarball, extraction, hosted logs, seat-tools, `scratch/measure.py`, `scratch/override.py`, `scratch/measured*.txt`, `scratch/sc.out`).
- I moved one file into scratch: the first sidecar went to `scratch/measured.prev` before I regenerated it after a kit edit. Nothing was deleted.
- Read-only reads outside Tuesday's tree:
  - The OXPd design record `02_architecture.md` (grep and line reads).
  - `<project>/CLAUDE.md` lines 1-20 and line 82.
  - The `.tools/` listing.
  - `heavy-slots`.
  - Kit X209's saved lane logs `.tools/b2509b-x209/logs/s5-mutants.out` and `s5-server.log`, for the tool-line FORM only. This is the same read kit X211's drafter made.
- GitHub: `-X GET` only, under OXPd's own `GH_CONFIG_DIR`.
- None of the following: git write, clone, build, test, Jira, browser, device, tenant, Azure, or message to anyone.
- A hook refused one Bash call because it held a `cd`. I re-issued it without the `cd`.
