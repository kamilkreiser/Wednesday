STARTABLE: YES

# B2420B drafter report: seat X179, OXPd lane OL7 (owed 197, then 206)

Drafter: read-only, in-session (Opus), for Tuesday s358, commission B2420 lane B. Clocks by `date`: first `Wed  2 Dec 2026 06:43:31 AEDT`, kit written after `06:50:22`, sidecar checked `06:55:26`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2420B/`.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2420B_SEAT-X179_oxpd2-callback-comparer-and-schema-texts.md` and its `.measured` (`stamp_check.py` rc 0: 119 claims, 119 measured). Tools `<src>` = `fleet/state/s358/d2420B/seat-tools/` (heavy.py NOT placed: S8 is Tuesday's).

## BLUF
- **Owed 197: OPEN on main `3c9c112f`, kitted.** No cell reads the comparer (the only `FixedTimeOxpd1HashComparer`/`IOxpd1HashComparer` uses in tests are `CountingComparer` and K07); `Callbacks/README.md:30` to `:31` still says a wrong password meets a random value; no line names the unchecked context id. The two files 197 points at last changed in `ccdc9ac7` (PR 107) in other sentences only.
- **Owed 206: PARTLY FIXED on main.** Its own closing option ("one README Limits line naming both looser forms") landed with **PR 113, squash `c1c65984`**: `Accessories/README.md:75` to `:76` at `3c9c112f` reads "The endpoint takes an attribute on any element of an event and checks the timestamp for its length only, so it is / looser than HP's schema in those two forms". **Residue kitted (text only):** README table `:19` and endpoint summary `Oxpd1CheckedAccessoriesEndpoint.cs:83` still say every value is checked against HP's schema; README `:73` and `Oxpd1AccessoriesEvents.cs:71`, `:120` say "checked for its form".
- **ALREADY FIXED (for a records seat):** the 206 Limits line only (above). Nothing else of either item.
- One commit, 5 files (1 test file + 4 text-only), one new cell K13 (static rule as a cell over `Oxpd1CallbackCredentials.cs`), 2 frozen mutants. Predicted `Total: 183`, hosted 3968 both legs.
- **OL2 note:** the commit does NOT change `Oxpd1CallbackCredentials.cs` (`Issue` untouched); K13 PINS its lines 16, 51, 99, so a later rewrite of those lines must change K13 too.
- **ADDENDUM honoured:** `-p:NuGetAudit=false` beside `CI=true`/`--locked-mode` on every restore, build and publish in the HEAVY section, Steps 1, 3a, 5; a restore error other than NU1900 is a STOP.

## Facts re-measured (instrument; control)
- Main `3c9c112f376ed9843845d6f4d4cdd87b326473bb` (PR 120), open PRs 0: `gh api -X GET` 06:43:42. Tree 972 blobs, truncated False. `matching-refs/heads/b2420` 0 (control `b2412` 3).
- BACKLOG items 197 (`BACKLOG.md:1486`) and 206 (`:1554`) both `[ ]`: `grep -n`, read whole.
- File history by `commits?path=`: see kit FACTS 1.
- Hosted numbers of `3c9c112f`: Tuesday's `fleet/state/s357/main_3c9c112f/hosted3.out` (PASS, attempt 1): total 3967, succeeded 3963/3946, skipped 4/21, guards 40/41, rules 972, unit 121 floor 121.
- Census: 8 test files, `[Fact` 25, `[Theory` 27, `[InlineData` 157 (indented; column-1 0 each) -> 182.
- K13's counts simulated in Python over the raw file: BASE `[1,1,1,0]`; `mPlainEquals` `[0,1,1,1]`; `mBypassComparer` `[1,1,0,1]`. Comparer implementers in the Agents src (11 raw .cs): 1.
- Partition program over the tree: overlaps with X178, X180, X176, OL2: 0 (controls fire; `Oxpd1/` never matches `Oxpd1.Agents/`).
- Rig: lane tool dry-run/apply/check/controls; both mutants applied and undone equal True; `words.py` clean over the added lines and message; comment-only check of the `.cs` diffs 0 (control 1).
- Toolchain `<project>/.tools/dotnet/dotnet` 10.0.404. Load at 06:50 `7.56 8.37 12.13`; 743 GiB free.

## D-decisions (defaults in the kit)
D1 a static cell, not an internal seam (catches the review's own mutant; no code line in OL2's file). D2 no behavioural comparer cell (it would redden AccessoriesCallbackTests, a DIFFER). D3 one Limits line for the context id. D4 206 by text only. D5 files frozen whole.

## Q for Tuesday (each with a default)
- Q2 K13's shape: default static cell. Q3 206: default text residue in this commit; alternative drop the three Accessories files and let records close 206 on PR 113 (re-cut MANIFEST to 2 rows). Q5: K13 pins three lines of OL2's read file: default accept and tell OL2's kit. Q1, Q4, Q6 as in the kit.

## Chain inputs (each from an earlier step or at BASE)
Printed in the kit's CHAIN INPUTS table; every Step-1 input is in `<src>` or the origin, `heavy.py` from S8.

## UNMEASURED / NOT RUN
- **Nothing compiled or run** (no lock held; no dotnet build). K13 and both mutant NEW texts are uncompiled: Step 3a compiles them first. Risks named in the kit: nullable warnings as errors; `Span<byte>.SequenceEqual(byte[])` in `mBypassComparer`.
- K13 on the Windows leg (the walk to the slnx is the same form AccessoriesCallbackTests uses there, RELAYED green).
- The prior-work controls with `git grep` over the whole `src` (measured over the Agents folder only).
- `heavy-slots` not read; `hosted3.py`, `clone.py`, `run_step.py`, `mutants_c3.py run` not run.

## Outside-the-fences disclosure
- Created a scratch git repo `fleet/state/s358/d2420B/rig` (under TUESDAY) and set a synthetic identity in ITS local config only (`rig` / `rig@invalid`), to commit the base files once; no project repository was written.
- One recursive grep over `<project>/2_Project_Files/tests` (stale checkout) with the three `--exclude-dir` flags plus bin/obj; it found nothing and was replaced by `gh api search/code` (GET).
- Read `Directory.Build.props`, `ci.yml`, and test files of other projects (Lab, Sessions, UniversalPrint) raw at main by GET for precedent only.
- No Source_Documents, 3_Access_Keys or 4_Credentials (beyond `GH_CONFIG_DIR`) read; no decision card read; no Jira call; no mail.
