STARTABLE: YES (round 1 of lane L11 only: the per-device profile, the OneDrive switch to the v2 forms, a /panel path guard; the SharePoint, Teams, Mailflow and States routes are NOT startable now, see Q-L1)

# B2494 drafter report: kit X201, OXPd lane L11 (host routes and the per-device profile)

Drafter B2494 (Opus) for Tuesday s365. First `date` 21:17:39 AEDT; last before this report 21:33:47 AEDT (both printed by `date`). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2494/`.

## Files written
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2494_SEAT-X201_oxpd2-l11-host-routes.md` (72556 bytes, `wc -c`; 0 non-ASCII characters; 9 unfilled slots, S1 to S8 and the last line).
- Sidecar: `...SEAT-X201_oxpd2-l11-host-routes.md.measured` (22382 bytes). `stamp_check.py <kit>` exit 0: 167 claims, 167 measured.
- This report.

## BLUF
1. **The ticket holding L11 is OXPD2-92** (Jira GET: Backlog, 0 comments, "Panel host routes for the SharePoint, Teams and Mailflow pages, and the panel profile chosen per device"). No other OXPD2 issue holds it: `summary ~ "route"` returned 1 issue (OXPD2-92), `summary ~ "profile"` returned 3 (OXPD2-92, -68, -66), and the control `summary ~ "zzqxnonexist"` returned 0. Every JQL had the form `project = OXPD2 AND ( ... )`.
2. **What the server serves at main `068c15e8` (it has not moved since; 0 open PRs):** `ServerHost.cs:130` to `:149`. That is health, the two OXPd 2 routes, the OXPd 1.x agent and sign-in, the panel entry, the launcher, OneDrive browse/scan/print, sign-out, the two assets and the scan receiver. The OneDrive routes still render the landed `.v1` forms (`PanelRoutes.cs:218`, `:251`, `:393`) at 25 entries a page (`:196`, `:204`, `:216`). No SharePoint, Teams, Mailflow or States page is served. This confirms the board line at source. PRs 133 to 137 changed no Server path (compare `c1feee82...068c15e8`).
3. **Round 1 is buildable now:**
   - 2 new files and 6 modified files, all under `src/Datasec.Suite.Server` and `tests/Datasec.Suite.Server.Tests`.
   - No csproj, lock file, package or Panel-module file.
   - 51 new cases (R01 to R09), 4 landed cells re-pinned, 15 mutants.
   - One G1 gate. It is a security surface: the path guard and the device table.
4. **SharePoint, Teams and Mailflow cannot be routed in one lane now.** The Server references none of those modules (12 `ProjectReference` lines, 0 naming them). Adding them needs an unlocked-restore kit for the lock files. The sign-in asks only `User.Read` and `Files.ReadWrite` (`LibraryWiring.cs`), so each app also needs new delegated scopes, and that changes tenant consent: a product-owner card. Each app also needs its own handle table, and the scan pages need a destination.
5. **States cannot be routed now.** They are `internal` in the Panel module, and the Server has no `InternalsVisibleTo`. Opening them up means a change to the Panel csproj, which sits inside X200's partition.
6. **M-1 (B2486):** round 1 does not depend on it. It calls no `StateRules`, `StatePage` or `MessageDialog`. The States round will depend on it.

## The exact file set (property: 8 rows, 2 A, 6 M)
| Path | A/M |
|---|---|
| `src/Datasec.Suite.Server/Panel/PanelPathGuard.cs` | A |
| `src/Datasec.Suite.Server/ServerHost.cs` (one inserted line) | M |
| `src/Datasec.Suite.Server/Panel/PanelDevices.cs` | M |
| `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` | M |
| `src/Datasec.Suite.Server/README.md` | M |
| `tests/Datasec.Suite.Server.Tests/PanelRouteCellTests.cs` | A |
| `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs` (P07, P08 line 275, P10) | M |
| `tests/Datasec.Suite.Server.Tests/PanelDeviceCellTests.cs` (line 210, N07 `pdf` row) | M |

**Partition:**
- **X200 (B2493):** owns `src/Datasec.Suite.Panel/**` and the Panel tests. No overlap.
- **X199 (B2492):** its kit file exists unstamped, and I read it with `grep -n`. It owns exactly two paths, both `M`: Lab `PrintTests.cs` and Server `CompositionCellTests.cs`, with no `src/**` path. No overlap, so I did not STOP. It does share behaviour with this lane: X199 turns W11 into a 19-row theory (+18 Server cases). If it lands first, X201's BASE Server Total is 312, not 294. The kit tells the seat to re-derive from its own BASE.

## Route table (in the kit, THE ROUTE TABLE)
- **R1 (this round):**
  - **OneDrive browse/scan/print:** switch to the v2 forms at the device's profile, paged by `BrowsePage.PageSize`.
  - **Launcher, sign-out and error pages:** stay landed and are pinned. No v2 renderer of them exists at main.
  - **Unknown `/panel/` paths:** stay the framework's bare 404, pinned.
  - **The guard:** a new 404 + `no-store` for `/panel` raw targets with a dot segment, `%2e`/`%2f`/`%5c`, `\`, `//`, or a non-origin form.
- **R2 to R5:** SharePoint, Teams, Mailflow and States. Each row names what it needs, with sources.

## How the profile is chosen (sourced)
- **The design** (`02_architecture.md:604`) says: "Which profile an eligible model falls in is read from the device (OXPD2-74), never presumed."
- **No OXPd 1.x interface for it is known.** Outside the OXPd 2 adapter's generated schema, 0 matches. The OXPd 2 `displayResolutionX/Y` fields are out of the 20 December release.
- **The kit's default (Q-L2):** an optional `Suite:Devices:<i>:PanelProfile` in the host's device table. It must be exactly `Compact`, `Standard` or `Large`; absent or empty means Standard; anything else refuses by its key.
- **A session whose device has no record** is drawn at Standard (Q-L3).

## Census of landed cells pinning OLD answers (grep -rn -F over every test project at BASE)
Outside `tests/Datasec.Suite.Panel*`, only Server.Tests holds hits: 91 lines over 6 files. The literals this round changes hit exactly:
- P07: `PanelCellTests.cs:244`, `:245`, plus `:247`'s handle count. The count was DERIVED as 7.
- P08: `:275`, the landed Up link.
- P10: `:329`, `ScanPage.Render` 3-argument form.
- N07 `pdf` row: `PanelDeviceCellTests.cs:210`, `PrintPage.Render` 3-argument form.

`BrowsePage.Render(` and `PanelProfile` have 0 hits. `LauncherPage.Render(` has 1 hit (P06, unchanged). `Suite:Devices` has 36 hits, all N04 rows, unchanged because the new key is read last. Control: `zzqxnonexist` 0. The landed browse-page readers (`HandleIn`, `FileHandleIn`, `Handles`) are not edited: the v2 page keeps the "link text is the name" shape.

## D-decisions (Tuesday's defaults, in the kit)
- **D1:** `PanelDevice.Profile` as an init property, so neither landed constructor call changes. The key is read after `AdminPasswordSecret` with ordinal exact names. `Enum.Parse` is never used.
- **D2:** `ProfileOf(context, session)`. Browse pages by `PageSize(profile)`; scan and print use the profile overloads. Nothing else in `PanelRoutes.cs` changes.
- **D3:** `PanelPathGuard.Refuses(raw, path)` plus `InvokeAsync`, with one `app.Use(...)` line before `ServerHost.cs:130`.
- **D4:** the Server README.
- **D5:** the four census edits. P07 and P10 are renamed and keep their labels.

## Q-slots for Tuesday (each with its default)
- **Q-L1 scope:** round 1 = profile + OneDrive switch + guard. SharePoint, Teams and Mailflow each wait for a product-owner card on the new delegated scopes plus an unlocked-restore kit. States waits for X200 (M-1) and an `InternalsVisibleTo` or public types.
- **Q-L2 profile source:** the device table key, absent = Standard. The alternatives are refusing when absent, or reading from the device, which no OXPd 1.x interface supports.
- **Q-L3 device without a record:** Standard. The alternative is 503 on every page.
- **Q-L4 value form:** exact names, case-sensitive. The alternative is to ignore case.
- **Q-L5 guard:** yes; panel-scoped, raw path only, 404 + `no-store`, no body. The alternative is no guard, pinning the framework's answers.
- **Q-L6:** launcher, sign-out and error pages stay `.v1`.
- **Q-L7:** rename P07 and P10 and keep their labels; P08 and N07 keep their names.
- **Q-L8:** X201 runs beside X199 unless X199's stamped kit names `ServerHost.cs`, `S/Panel/**` or this kit's test paths. The unstamped kit names none of them.
- **Q5:** Opus, ONE G1 gate on Opus 5.5, round 1 of 2.
- **Q6:** X201, `b2494-x201`, branch `b2494/x201-panel-host-routes`, pane `Datasec/OXPd2-X201`, READY at Step 0 + 300, push by Step 0 + 270.

## Facts re-measured (instrument; control)
- **origin main:** `068c15e8` (`git ls-remote`). The local `<repo>` HEAD `6e2629bc` lacks it (`cat-file` fatal). The tree has 1015 blobs (`.truncated` false), and the tarball extracted to 1015 files.
- **BASE push run 46858559016 (all four jobs success; logs via `gh api -X GET --allow-escape-sequences`):**
  - total 4182 on both legs; skipped 4 and 21; failed 0.
  - GUARD 40, 38, 41 and 39 files; RULES 1015 files; UNIT-TEST FLOOR ran 133, floor 133.
- **Server.Tests census:** `[Fact` 82, `[Theory` 49, `[InlineData(` 212, `[MemberData` 0, column-1 counts 0, so 294 cases (DERIVED). Label `R` is unused, with every other label in use counted.
- **Toolchain:** dotnet `10.0.404` by path.
- **Slots and refs:** `heavy-slots` reads `2\n`. `matching-refs/heads/b2494` has 0 entries; the control `b2481` has 5.
- **Load at drafting:** 1.94 / 2.60 / 3.05.
- **Repo flags:** `.private` true, `.permissions.push` true.
- **Seat tools:** five copied with `cp -n` from `s364/d2481d/seat-tools/`; their sha256 equal kit X198's list. `heavy.py` is left for Tuesday (S8).

## Chain inputs (each produced by an earlier step or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` and `heavy.py`; origin; S2's numbers | drafter scratch; S8; GitHub; stamp |
| 2 | files at BASE | Step 1 clone |
| 3 | restored, built BASE; THE DECISIONS; empty `keep-compile` | Step 1; kit |
| 4 | compiled tree; `mutants_x201.json`; empty `keep` (made in Step 4) | Step 3 |
| 5 | green tree | Step 4 |
| 6 | staged tree; `words.py`; message file | Steps 5, 1; a file written before 6 |
| 7 | commit; `origin/main`; `hosted3.py`; S2's numbers | Steps 6, 1; stamp |

## UNMEASURED / NEVER RUN (could not source)
- **Kestrel's handling of each R08 raw target without the guard** (dot-segment removal, `%2e` decoding, `//`). This is general knowledge, not run. The guard refuses by the raw target either way, and its `Cache-Control: no-store` line tells its 404 from the framework's. Any surprise is a `STOPPED: NEEDS TUESDAY` per the kit.
- **The `app.Use(Func<HttpContext, RequestDelegate, Task>)` overload compiling as written.** Not compiled; the kit's Compile FIRST step covers it.
- **Every test number and mutant line.** All PREDICTED; nothing was built or run.
- **The real profile of the M577 or any device** (OXPD2-74). Whether an HP browser ever sends such raw targets.
- **The exact Graph scopes each later round needs.** These are taken from the modules' READMEs and `CLARIFICATIONS.md:1024`. What the test tenant's registration has consented to is unmeasured.

## Outside-the-fences disclosure
- **Jira:** I read the OXPd `.env` in-process for 6 Jira issue GETs and 4 searches. The helpers were `jira_issue.py`, copied with `cp -n` from s364/d2481d (not the project's own helper, the one the prior drafter used), and `jira_search.py`, written by me in my scratch. No token was printed.
- **GitHub:** all reads were `gh api -X GET` under OXPd's `GH_CONFIG_DIR`. This included one tarball GET of `068c15e8`, extracted into scratch. Its tree holds no key, `certificates` or `Source_Documents` folder; I checked the tree by `grep` before downloading, and the 11 hits were WSDL/C# names only.
- **Files read outside the OXPd repo:**
  - the OXPd design file `02_architecture.md` (lines 145 to 152 and 590 to 606);
  - `CLARIFICATIONS.md`, by grep;
  - the X176, X198 and X199 kits;
  - commissions B2492 and B2493.
- **No writes or other access:** no write outside the kit, sidecar, report and my scratch. No git write verb, no fetch, no build, no lock, no device, Azure, Chrome or human message.
