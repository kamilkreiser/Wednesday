# B2466 G1 review of OXPd seat X183 (OXPd 1.x edition release check), round 1 of 2

Reviewer: Opus (claude-opus-5-5), read-only. Started `Wed  2 Dec 2026 15:16:54 AEDT`; last `date` before writing `15:24:52 AEDT`.
Writes: only under this folder (`clone/` = my own clone of the seat's clone at the head, `scratch/` = my programs, saved hosted logs and outputs).
Not done: no build, no publish, no dotnet run of any kind (no heavy slot taken); no write in the project folder, GitHub or Jira; no `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` read (only `GH_CONFIG_DIR` used by `gh`); no device, no Azure.

## The head, re-read
- `gh api -X GET git/ref/heads/main` = `bdd6983984ba7f8fc9a8e3820f5e69e3202f1d00`; branch `b2432a/x183-oxpd1-edition-release-check` = `b0ba163fdaa07d032d8c8fd514104939d5bbb325`; `compare/main...b0ba163f`: ahead 1, behind 0, 9 files (2 added, 7 modified), exactly the kit's nine paths. `HEAD^` = `bdd69839` in my clone.
- Commit identity: author and committer `kamil.kreiser@datasec.com.au`, equal to `user.email` of the shared checkout and the seat's clone. Subject 1 line, body the one Co-Authored-By line. My copy of `words.py`'s patterns over the message: 0 hits.
- Open pull requests: 0. No pull request for this branch yet, so the pull request's CodeQL has NOT run (the branch push run has 4 check runs, no Analyze). Main `bdd69839` check runs: 7 of 7 success (Analyze actions, csharp, python; linux, windows, rules, secret-scan). Open code-scanning alerts on main: 0.

## THE G1 BRIEF, item by item (kit line 180)
1. **Can the edition's publish hold the adapter, a file naming it or an `/oxpd2/` route while the guard reads clean?**
   - Code read (`build/release_guard.py` head `:227` to `:233`): G4 runs on every file and ZIP member, before the ZIP walk. Name test on `base_name()` (already lower-cased, splits `/`, `\`, `!`). Content tests on `data.lower()` for the ASCII and UTF-16LE forms of `datasec.suite.adapters.oxpd2` and `/oxpd2/`, any file, binary or not.
   - My probes (`scratch/g4_probe.py`, the head guard, `--edition oxpd1`): a renamed `Foo.dll` holding the assembly name: G4. `/OxPd2/` in UTF-16LE: G4. The name in UTF-16LE at an odd offset: G4. A ZIP in a ZIP with an upper-case adapter member: G4 on all three levels. A backslash ZIP member: G4. A UTF-8 BOM JSON with `/oxpd2/`: G4. A gzip holding `/oxpd2/`: G3 (refused anyway). Negative control (`Oxpd1` name and `/oxpd1/`): clean.
   - **Holes found:** `/oxpd2` without the trailing slash, and `/oxp` + `d2/devices` in two pieces, both read clean (finding F1).
   - Real artefacts (the seat's local publishes at the rebased head, read only): the head guard prints `GUARD: clean (38 files; edition oxpd1)` and `(39 files; edition oxpd1)`. On the default `out/windows` with `--edition oxpd1` it prints rc 1 and five G4 lines (positive control). On the route mutant's publish it prints `GUARD: G4 Datasec.Suite.Server.dll`.
   - My wider scan (`scratch/wide_scan.py`: any `oxpd2`, ASCII or UTF-16LE, any case) of both edition folders finds exactly 1 file: `Datasec.Suite.Sessions.dll`, the enum member `SessionPlatform.Oxpd2` (`src/Datasec.Suite.Sessions/SessionPlatform.cs:9`). The default folder shows 6 files (positive control). See F3.
2. **Is the default build and default guard exactly BASE's?**
   - Guard: without `--edition`, `self.edition` is None, so G4 is skipped and the clean line is BASE's format. Proven by E05 and by `mEditionAlways` (I re-ran it: red E05 only).
   - Build: with `SuiteEdition` empty the reference is in, there is no new constant and `#if !SUITE_EDITION_OXPD1` is true. The only unconditional additions are the `Content Remove="packages.*.lock.json"` group and the `SuiteEditionCheck` target, whose error condition is false when the property is empty.
   - The file lists of the seat's default publishes at the head equal BASE's quarantined publishes: `diff` rc 0 on linux and on windows (my run). Each edition folder equals its default folder less `Datasec.Suite.Adapters.Oxpd2.dll` and `.pdb`.
   - Hosted at the head: `GUARD: clean (40 files)` / `(41 files)`, and totals 4027/4027 equal main's.
3. **Can the edition's lock file drift from its graph without a red hosted job?**
   - No, as far as source shows. `Directory.Build.props:10` sets `RestoreLockedMode` when `CI` is `true`, and GitHub-hosted runners set `CI=true` (UNMEASURED here; it is the documented runner default). The edition publish restores the Server again (hosted log, linux `:577` and windows `:510`, `Restored .../Datasec.Suite.Server.csproj`), so a lock that does not match the edition graph fails that publish.
   - `diff` of the two lock files at the head: only lines 31 to 33 (the adapter's `Project` entry).
   - NOT TESTED: a planted drift (it needs a dotnet restore; I ran no heavy job).
4. **Does the workflow change only the four steps and FLOOR, and is `REVIEWED_WORKFLOW` the staged file's value?**
   - Yes. `diff` at the head: 8 added step lines at `:84` to `:87` and `:117` to `:120`, plus `FLOOR=121` changed to `FLOOR=133`.
   - Added lines holding `--release`, `secrets` or `${{`: 0. `--release` in `ci.yml` at the head: `git grep -c` rc 1. Positive control: `build/release_guard.py` 5.
   - My own sha256 (`FLOOR=<n>` read as `FLOOR=N`) of `ci.yml` at the head is `0cb0af4f58bc1f85b57879bd961c77eb2af556268e4db422cc3cc4b8b26ed612`, equal to `test_pipeline_controls.py:29` at the head. Positive control: at `bdd69839` my value `471607d4...4590` equals BASE's constant.
   - `REVIEWED_SCAN_JOB` and `REVIEWED_RULES_JOB` are unchanged.
5. **Does the escaped-tab join open a false G2 or a slow path?**
   - The regex: `(?:[ \t]|\\t)*` on each side of a line end. A backslash is not a base64 character, so a `\t` escape can only be taken by the join: no ambiguity and no backtracking blow-up. `JOINER` strips `\\t` only inside a matched run.
   - Timed on the head and BASE guards with a listed fingerprint (`scratch/redos.py`): 200 000 `A` followed by 200 000 `\t`; 20 000 lines joined by `\t\t\n\t`; 2.4 MB of runs separated by escaped tabs with no line end; 1.4 MB of runs separated by real tabs. All clean, in 0.02 s to 0.08 s on the head (0.01 s to 0.04 s on BASE).
   - No false G2 on 1.4 MB of escaped-tab base64 that is no listed certificate.
   - Positive controls: the test certificate joined by `\t\n\t`, and by `\t\t\r\n`, is G2 on the head and clean on BASE (owed 129's shape).
6. **Does any line write `--release` or touch the deny-list?**
   - No. `diff --stat bdd69839 HEAD -- build/denylist packaging deploy tests contracts Directory.Build.props Directory.Packages.props global.json`: empty. `--release` in `ci.yml`: 0 (see 4).
7. **Are the mutants real?**
   - Yes. `mutants_x183.json` (sha256 `9c4f01c6...991b`, as STATUS says): each row is one real edit of the behaviour its name states.
   - I re-ran all eight rows in my own clone (`scratch/mutants_rerun.py`, output `scratch/mutants_rerun.out`): each red set equals its expected set, and each file was undone equal. `mRouteLeak`'s `PUBLISH.G4` half is proven by my guard run on the seat's `out/mutant-linux-oxpd1`.
   - Five extra mutants of my own, each caught: the linux edition guard removed (E09 and the whole-workflow case); the edition switch dropped from the linux publish (E09 and the whole-workflow case); the reference made unconditional (E08); `Compile Remove` removed (E08); the `using ...Server.Oxpd2` taken out of its `#if` (E08).
8. **The hosted run (both edition guard lines):**
   - Push run 46807709775, attempt 1, 4 of 4 jobs success. My saved logs (`scratch/job-*.log`, ANSI stripped): `GUARD: clean (38 files; edition oxpd1)` linux 1 and windows 0; `(39 files; edition oxpd1)` windows 1 and linux 0; `GUARD: G4` 0 on both legs. Positive controls: `GUARD: clean (40 files)` linux 1 and `(41 files)` windows 1.
   - linux: `total: 4027`, `failed: 0`, `skipped: 4`. windows: `total: 4027`, `failed: 0`, `skipped: 21`. `0 Warning(s)` once per leg.
   - rules: `Ran 133 tests`, `UNIT-TEST FLOOR: ran 133, floor 133`, `RULES: clean (982 files)`. CELL-WATCH: 0 on each leg.
   - **The pull request's CodeQL: NOT RUN** (no pull request yet). This is a landing condition.
9. **My local run:** `python3 -I -B -m unittest discover -s clone/build/tests` at the head: `Ran 133 tests`, `OK`.

## ANSWER-1 judged by name (`<Content Remove="packages.*.lock.json" />`, unconditional)
- **Sound.** The glob is relative to the Server's folder and not recursive. At the head it matches only `packages.oxpd1.lock.json` (tracked lock files under `SV/`: `packages.lock.json`, which the SDK already excludes, and `packages.oxpd1.lock.json`). `packages.lock.json` does not match `packages.*.lock.json`, because the `*` needs a `.` before `lock.json`.
- It removes nothing the default publish needs: the default file lists equal BASE's (`diff` rc 0, both legs, my run).
- The counts hold. Local: 40/41 and editions 38/39 (my guard runs). Hosted: 40/41 and 38/39. No lock file is in any of the four head-era folders (my `find`: the only one is in `out/mutant-linux-oxpd1`, published before ANSWER-1).
- CHECKS (6) widened to allow that block once: as recorded.

## ANSWER-2 judged (Lab R07 red accepted as outside the lane)
- **Sound.** At the head, `tests/Datasec.Suite.Lab.Tests/Datasec.Suite.Lab.Tests.csproj:10` references only `src/Datasec.Suite.Lab`. `src/Datasec.Suite.Lab/Datasec.Suite.Lab.csproj:8` to `:14` names seven projects, and the Server is not one of them. The only csproj that references the Server is `tests/Datasec.Suite.Server.Tests/...csproj`. `SuiteEdition` in the Lab folders: 0.
- R07 (`PrintTests.cs:128`, `Assert.Single(stub.Seen)` after a 2 s time-out) is a load-sensitive cell, and it is green in both hosted legs at this head (failed 0).
- R07 is now seen red twice locally, under load, across two lanes. It belongs in a records item, as the answer says.

## Kit items named for the gate
- `words.py` hits, each checked by name with a copy of its patterns over all 525 added lines (`scratch/words_lines.py`):
  - `ci.yml:85` and `:118` match `x64` (`-r <rid>-x64`, the runtime identifier, matched by the seat-id pattern `X[1-9][0-9]?`).
  - `test_pipeline_controls.py:29` matches `REVIEW` (the constant `REVIEWED_WORKFLOW`, which already exists at BASE).
  - `packages.oxpd1.lock.json:110` and `:117` match `x64` (`net10.0/<rid>-x64`, tool-written).
  - All 5 are false positives, and each has the same form at BASE (`ci.yml:79` and `:110` carry `-r linux-x64` and `-r win-x64`). Other hits: 0. Non-ASCII characters added: 0. Underscore-aware controls fired: `x_by_Kreiser_y` 1, `SEAT-X12` 1, `_B2432_` 1.
- No person's name, no decider sentence, no B-number or seat id in the added lines or the message.
- README: the owed-224 sentence ("closed as won't fix") is true. `gh api -X GET code-scanning/alerts?state=dismissed` lists alerts 4 and 5, `cs/user-controlled-bypass` in `Oxpd1/SignInRoutes.cs:75` and `:82`, both `dismissed`, reason `won't fix`.
- ServerHost.cs diff: 10 added lines, all `#if !SUITE_EDITION_OXPD1` or `#endif`, and 0 removed (diff read whole).

## FINDINGS
**F1 (Minor): G4 sees a route only as the seven characters `/oxpd2/`.**
- FOUND: `release_guard.py` (head) `ADAPTER_ROUTE = b"/oxpd2/"`. A route mapped as `/oxpd2` exactly, through `MapGroup("/oxpd2")`, or put together from parts, reads clean with `--edition oxpd1`. `E08`'s source check reads `ServerHost.cs` only, not the Server's other files (`Panel/`, `Composition/`, `Oxpd1/`, `Program.cs`).
- TESTED: the guard on synthetic files (`route_without_trailing_slash` and `route_split_constants`, both rc 0 clean). NOT TESTED: a real build carrying such a route.
- HOW: `python3 -I -B scratch/g4_probe.py <verify>`. Positive control: `/OxPd2/x` in UTF-16LE gives G4. Negative control: `/oxpd1/` reads clean.
- Why only Minor: the edition leaves the code out at compile time (the adapter reference and `Oxpd2/**` are gone, so any use fails the edition's CI publish). My wider scan finds no `oxpd2` text in the edition's Server files at all. The kit's own Done-when wording is met as written.
- Suggest a follow-up: G4 also fires on `/oxpd2` followed by `/`, `"`, a NUL or the end of the string, and E08 scans every `.cs` file under `SV/` outside `Oxpd2/`.

**F2 (Minor): the upload case (E10, D7) does not yet carry OXPD2-24's "on the same folder".**
- FOUND: `uploads_without_release_guard` (`test_oxpd1_edition.py:109` to `:116`) is satisfied by any `--release` guard at an earlier step of the job, whatever folder it judges. It treats upload and push as the trigger, not packaging (the `docker build` step at `ci.yml:83` packages `out/linux` after a guard without `--release`, as at BASE).
- TESTED: source read. E10 is green at the head with its two plants.
- HOW: read `:99` to `:116`. Negative control: E10's own `docker push` plant is reported.
- Records must say "narrows owed 14" (STATUS does), never "OXPD2-24 met". The release lane should bind the folder.

**F3 (Info): the edition still holds the enum member `SessionPlatform.Oxpd2`.**
- FOUND: `Datasec.Suite.Sessions.dll` in both edition folders holds `Oxpd2` (`src/Datasec.Suite.Sessions/SessionPlatform.cs:9`, used at `SessionRules.cs:37`). It is not the adapter and not a route, so G4 rightly stays silent.
- TESTED: `scratch/wide_scan.py` over both edition folders: 1 hit each. Positive control: the default folder, 6 files.
- HOW: as named.
- Matters only if someone states "no OXPd 2 text at all" for the 20 December artefact.

**F4 (Info): the edition was never started.**
- FOUND: as kit OUTSIDE THE FRAME (vi). The DI registrations removed by `#if` are compile-proven (the edition builds with `TreatWarningsAsErrors`). A lookup of an OXPd 2 service by run-time name is not proven absent.
- TESTED: NOT TESTED (no host start).
- HOW: n/a. Name it for the release-mode lane.

**F5 (Info): the two editions share `obj/project.assets.json`.**
- FOUND: as the seat's DEVIATIONS 4. A local `--no-restore` build of one edition after a restore of the other fails loudly (no silent mix). In CI each publish restores again, so the hosted order (default first, edition last) is safe.
- TESTED: source read and the hosted log's edition `Restored` line.
- HOW: as named.

No Blocker, no Major.

## Landing
`landing.txt` beside this file has the title, base, head and body (CI sentences from `ci.yml` lines read at the head, numbers from the saved job logs of run 46807709775) and the command.
- `words.py` over the body and title: every class 0. The 4 bytes it counts are the one robot emoji of the attribution line, the form of pull request 126.
- Conditions:
  - Tuesday opens the pull request at head `b0ba163f`.
  - Its checks, CodeQL Analyze (actions, csharp, python) among them, all read success.
  - Squash, pinned to `b0ba163fdaa07d032d8c8fd514104939d5bbb325` (the squash rule: `<project>/CLAUDE.md:82`).
  - One OXPd landing at a time: no other OXPd pull request is open now (0 open).
  - Main's hosted verdict on the squash commit is read before the next landing, and sweep lane OL3 starts only after.

GATE B2466: GO WITH FINDINGS @ b0ba163
