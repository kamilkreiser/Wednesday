STARTABLE: YES (kit X240, U3 and U4 of OXPD2-81; U2 dropped as blocked by OXPD2-85; stamp_check rc 0, 228 of 228 claims measured)

# Drafter report B2581A (commission B2581, lane A, seat X240, sweep lane OX1) — re-commission, Tuesday s379

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581A_SEAT-X240_oxpd2-up-settings-and-registration-pages.md` (+ `.measured`, 228 lines). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s379/d2581A/`. Drafted 15:56:31 to about 16:20 AEDT Fri 2026-12-04 (`date` at start and before writing; this report's end clock is "at drafting").

## BLUF
- **Built by the kit:** U3 as two pages (the auto release setting, and a confirmation that posts the new value with the form key) and U4 (registration required, two statuses, no form, no button, no registration link). 9 paths: 4 added, 5 modified, all inside `src/Datasec.Suite.Panel/Apps/UniversalPrint/**` and `tests/Datasec.Suite.Panel.UniversalPrint.Tests/**`. 13 new cells (28 cases), 14 mutants, ONE G1 gate. Executable `Total: 37` -> `65`; hosted `4786` -> `4814`; rules `1099` -> `1103` (all PREDICTED).
- **DROPPED from the lane: U2** (preview and options). It is not fixed on main: it is blocked. OXPD2-81 line 12 reads "Waits on: the HP and Microsoft facts ticket of this feedback (preview and override paths)", and OXPD2-85 is Backlog (read by GET at drafting).
- **The one landed-file change that needs your eye (Q-A3, STOP-class):** the landed cells U20 (`Assert.Equal(27, keys.Length);`, `UniversalPrintPageTests.cs:335`) and U21 (the eight exported names, `:371`) pin the folder's whole text and type set. Any new text or public type turns them red. The kit moves exactly those two literals and their summaries (`:330`, `:349`) and nothing else, which makes 4 changed lines.

## The dead drafter's scratch (s378/d2581A): how it was used
It was read as unverified input. I adopted its three-page shape, its 23 texts and 13 of its 14 mutant ideas, and re-measured each at source. **Changed:** its two link paths `auto-release-on` and `auto-release-off` became one link `auto-release` (the confirmation page derives the target from the current value and posts it), plus the POST path `auto-release-save`, so `mChangeTargetSwapped` became `mChangeLinkToSave`. **Not in its scratch:** the U20/U21 conflict, the cell table, the base and hosted numbers at `a1c8eadc`, and the partition. Its base tarball, hosted logs and Jira dump were re-fetched. The OXPD2-81 description is byte-equal to its copy (`cmp` rc 0).

## Facts re-measured (instrument; control)
- `main` = `a1c8eadc0483b162a71b898f8ccd27cb75885bd4` (`gh api -X GET commits/main`, 15:58). Open PRs 0. `matching-refs/heads/b2581` 0 (control `heads/b25` 25).
- Push run 47265771367, attempt 1, all 7 check-runs `success`. Job logs (`--allow-escape-sequences`; the first fetch without that flag returned 0 bytes, so it was refetched): linux/windows `total: 4786` (2 lines each), skipped 4/21, guards 48 (46) / 49 (47), `RULES: clean (1099 files)`, `Ran 149 tests`, floor 149/149. CELL-WATCH 0 (control: `total: 4786` count 2).
- U3/U4 absent at BASE: `auto.?release|registration|settings` count 0 over the folder's `.cs` files (control: `release` 37). `AutoReleaseView`, `RegistrationRequiredPage`, `RegistrationStatus` 0 in `src`+`tests` (control: `ReleaseResultView` 2).
- Test census of the UP project (indented patterns): `[Fact` 15, `[Theory` 8, `[InlineData(` 22, column-1 0, `MemberData` 0, so `Total: 37` (DERIVED).
- `T/PageScan.cs` is byte-equal to the Panel.Tests copy (`cmp` rc 0; sha256 `af120ffc…86ab`). `HandleLimit = 128` (`PanelHtml.cs:16`). InternalsVisibleTo for the UP tests is at `Datasec.Suite.Panel.csproj:10`. slnx `:56`.
- The approved U3/U4 screens were dumped at 800x600, 480x272 and 1280x800. The drawer classes (`ps-drw`) are not in `PanelStyle.cs` (0 hits; control `.card` 3).
- `heavy-slots` = `2\n` (`od -c`). No `wave1-*lock.d*`. dotnet `10.0.404`, gitleaks `8.30.1`. 689 GiB free. Load at 16:00 was 7.03 4.20 3.64. The 5 seat tools hash-equal to kit X235's list, and heavy.py (s372) hashes `df9add82…9c28`.
- Prototype: 48 pages clean. Controls fire: img, zzq, off-panel action, and a planted registration link. The 27 landed texts read from source equal the prototype's list. Every frozen inner in the U24, U25, U27 and U31 rows equals the prototype output (program compare, ALL True). Cell recount by program: 13 cells, 5 Facts, 8 Theories, 23 rows, 28 cases. Mutants: 14, each OLD count 1 on `<d>/draft/`.

## D-decisions (Tuesday's defaults)
- D1 three paths.
- D2 23 texts.
- D3 `AutoReleaseView` and `RegistrationStatus {NotRegistered=1, Pending}`. "Pending" is the landed `PendingPrintRegistration`.
- D4/D5/D6 frozen statements.
- D7 README.
- D8 new test file with copied helpers.
- D9 the two landed literals.

## Q for Tuesday (each with default)
Q-A1 U2 out (default). Q-A2 page plus confirmation, policy binds (default; STOP-class). Q-A3 move U20/U21 literals (default; STOP-class). Q-A4 no entry from U1 (default). Q-A5 Tuesday's texts for undrawn states (default). Q-A6 two statuses (default). Q-A7 G1 (default). Q-A8 the commission's 120-minute window kept as the default. **Risk:** heavy work alone is estimated at about 115 minutes, DERIVED from X235. Alternative: 180. Q-A9 names.

## Chain inputs (every step's inputs from an earlier step or BASE)
Step 0: kit, stamp. Step 1: `<src>`, heavy.py (S8), origin. Step 2: clone, approved pages. Step 3: decisions, reading, landed helpers. Step 4: built BASE, files, empty keep-compile. Step 5: compiled tree, json. Step 6: green tree. Step 7: staged tree, words.py, message. Step 8: commit, hosted3.py, S2. No forward dependency.

## UNMEASURED / NEVER RUN
- No C# compiled.
- The `T` helper's analyzer acceptance under TreatWarningsAsErrors.
- `mStatusUnchecked`'s tuple arm and `mConfirmKeyUnchecked` compile: there is a compile-first step, and an error there is a STOP.
- mutants_c3/hosted3/heavy not run.
- Lane B's own owned-path list (its kit was not written at drafting).
- Fit on device.
- Whether the host can know Pending.

## Records-lane sources
Not applicable: this is a build lane with no Jira write.

## NEEDS KAM
None new. U2 stays behind OXPD2-85, whose HP questions are with the product owner (the ticket's own text).

## Outside the fences (disclosure)
- I read the commissions B2581 and B2561, DRAFTER_RULES, sweep B2580 and kit X235 (B2561B) whole as the form, plus the s378/d2581A scratch.
- I listed `briefs/` names only.
- In the project I read the CLARIFICATIONS lines named, CLAUDE.md `:7` and `:82`, and the Panel_Screens_v2 prototype and document.
- Jira: 2 issue GETs. GitHub: GETs only.
- No card was read.
- No write outside the kit, its sidecar, this report and `fleet/state/s379/d2581A/`.
- No key folder opened. The tarball has 0 key paths.
