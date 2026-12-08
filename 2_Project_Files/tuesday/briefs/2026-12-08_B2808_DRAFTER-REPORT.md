STARTABLE: YES (seat X350, lane UPSD-B, owed item 392; whole lane in one kit, no split needed)

# B2808 drafter report (Tuesday s482, Tue 2026-12-08; drafter's clocks by `date`: 14:04:34 first, 14:13:51 last measured)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2808_SEAT-X350_oxpd2-up-auto-release-store.md`, 10238 bytes (`wc -c`). Sidecar `.measured` beside it: `stamp_check.py` printed "9 claims, 9 measured, 0 not measured", exit 0.
- Kit tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2808/kit-tools/` (9 files). Frozen AFTER: `.../d2808/after/` (4 files). The sha256 of all 13 is in `.../d2808/tools_sha256.txt`, for S6.
- The lane is the whole of UPSD-B: a new adapter `SecretStoreAutoRelease`, the host wiring (`ServerHost.cs:146` becomes two lines), summary text in two files, README, and +32 cells. It closes 392 together with PR 237's link (the records pass ticks it, not the seat).
- G1 gate, Opus (row C2, `model-routing.md:92`; OXPd `CLAUDE.md:7`), one heavy slot.

## Owned paths (7, by `owned_x350.txt`; `git ls-tree` frame = tree of a6245b77 by GET, 1165 blobs, not truncated)
A `src/Datasec.Suite.Server/Panel/SecretStoreAutoRelease.cs`; M `src/Datasec.Suite.Server/Panel/PanelAutoRelease.cs`; M `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs`; M `src/Datasec.Suite.Server/ServerHost.cs`; M `src/Datasec.Suite.Server/README.md`; M `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs`; A `tests/Datasec.Suite.Server.Tests/AutoReleaseStoreCellTests.cs`.
`disjoint2808.py` printed: present at BASE 5, new 2; open PR files 0, shared 0; the control FIRED (1).
- **Change from the design note:** the design (§3) listed the same files. Its `ISessionSubjects` registration lives in `ServerHost.cs`, as the note said.
- UPSD-A (PR 230) and UPSD-C (PR 237) have landed: GET shows `merged true`. So have the sweep's two overlaps, X339 = PR 233 (`5b4da814`) and P3 = PR 234 (`5b775470`).

## Security answer (rule 15)
New inputs: none from the request. The routes already took the cookie, plus `key` and `auto` on the save. The record name is the SHA-256 of `<tenant>/<subject>`. The subject comes from `ISessionSubjects.TryGetSubject(session.Handle, session.Device)`. The broker's read requires both values to match one live session (`TokenBroker.cs:192-212` at BASE, read). The routes pass only `session` (`UniversalPrintRoutes.cs:457` read, `:420` write; grep -n at BASE).

Can one user reach another's value? Only with that user's live panel cookie. Two users on one device get two records, pinned by cells AS03 and UP42 and by the mutant mDeviceKey. Nothing is logged. Every failure is one exception with no inner exception.

## Facts re-measured (instrument, control)
- Main `a6245b77...` by GET at 14:04 matches the commission. 0 open PRs (`pulls?state=open` length 0).
- Push run of a6245b77: check runs 7 of 7 success. Job logs were read by GET with `--allow-escape-sequences` (79139, 74894 and 46515 bytes). They show `total: 5781` (x4), `succeeded: 5777` / `skipped: 4` on Linux, `succeeded: 5760` / `skipped: 21` on Windows, `GUARD: clean (48 files)` and `(49 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, and `RULES: clean (1165 files)`.
  - The rules count equals the tree's blob count (1165 = 1165). That is the basis for the PREDICTED 1167 with two new files. The kit binds `--rules` to the seat's own Step 5 count.
- `ServerHost.cs:146` holds `NotWiredAutoRelease` (grep -n). `:144` holds `NotWiredHeldJobs`. `LibraryWiring.cs:58` registers the concrete `TokenBroker`. `TokenBroker` implements `ISessionSubjects` (class line 15).
- PRIOR WORK:
  - Code search `SecretStoreAutoRelease`: 0 (control `NotWiredAutoRelease`: 4).
  - `ISessionSubjects` has 0 hits under Server (control Sessions: 2 downloaded files).
  - Branches (243 by paginated GET): none for the store. `b2772b/x337-session-subject-read` is UPSD-A.
- Seat id: `x350` appears in 0 OXPd Briefs names (control `x349`: 2). `.tools/b2808*` 0 (control `b2807` 1). `heavy-slots` reads `2\n` (od -c). 0 `wave1-*` locks.
- BACKLOG on disk:
  - 392 is at `:3088`. Its PR 230 evidence line is `:3095` and its PR 237 evidence line (R442) is `:3096`.
  - R441's order rule under 400 is at `:3164`. `awk NR` grep -c printed 1 for each quote.
- UP34 to UP38 already exist at BASE, so the design note's "new cell UP34" is renamed. The kit's new cells are UP39-UP42 (highest at BASE: UP38, by `grep -o`).

## D-decisions (the drafter's)
- D1: the four branches are NEW cells UP39-UP41 plus a UP27 row `on`, not rows in UP29. UP29's closing good 303 and its users-choose rig would not hold under a fixed policy. This deviates from the design §2.6 and is offered as Q4.
- D2: the tenant is `EntraOptions.TenantId`, resolved at each call (Q6). Under the design's (a), a host built without Entra settings still starts, because the broker resolves lazily (LibraryWiring:229-231). The adapter only fails its call.
- D3: `ISessionSubjects` resolves to the `TokenBroker` singleton, not to `ITokenBroker`. A rig that swaps in a fake `ITokenBroker` would get the real broker's subjects. DERIVED: no Server test file names `ISessionSubjects`, and the UP cells use the real broker (`PanelFakes.cs:443-516`).
- D4: the cells spec and the README spec live in `kit-tools/cells_x350.txt`, which is sha-pinned, so the kit stays under 10 KB.

## Questions with defaults (none needs Kam; all are Tuesday's)
- Q1: where the store lives. Default (a): the host's own secret store, same partition, A$0 (design Q-UPSD-1 a). Option (c), Azure tables, would add a resource and a cost and needs the grant's board line first. Pick (a) and no Kam word is needed.
- Q2 (= Q-UPSD-3): other exceptions. Default (a): mapped to `PanelAutoReleaseException`.
- Q3 (= Q-UPSD-4): retention. Default (a): no deletion; On and Off are both written.
- Q4: the four branches. Default (a), as D1.
- Q5: owed item 407 (a cell reading a restored session). Default (a): not in this kit, because `SessionSubjectsTests.cs` is not owned.
- Q6: the tenant. Default (a), as D2.
- Q-UPSD-2 is settled by PR 230. Q-UPSD-5 is settled by PR 237.

## Chain inputs (rule 4)
| Step | Its inputs, and where each comes from |
|---|---|
| 1 | `<src>` and `<aft>` (exist now), BASE (GET) |
| 2 | `cells_x350.txt` (`<src>`) and the clone (step 1). Its compile error is expected. |
| 3 | `<aft>` files, README spec C (`<src>`), test files (step 2) |
| 4 | the frozen json (`<src>`, copied in step 3) and the built clone (step 3) |
| 5 | the 7 paths (steps 2-3) and the S6 sha |
| 6 | the staged set (step 5) |
| 7 | the commit message (`<src>`), the rules count (step 5), the hosted numbers (measured) |

## UNMEASURED / never run
- **Nothing was compiled or run:** not the C#, not the mutants, not a test.
  - `mutants_c3.py --list` ran on the frozen json: "LIST: 5 mutants, 1 suites, 6 cells", rc 0. Each OLD text occurs once in its AFTER file (count printed 1 for 5 of 5).
  - `words.py` printed clean on the commit message, the new file and the added lines of the 3 edited files. Its control printed "CONTROL FIRED: 13 of 13".
  - The owned-path check, the staged-hash compare, the mutant red sets and the totals (+32 and 5813) were NEVER RUN on a real output. The kit says so.
- How a cancelled request times on the host (UP41) is UNMEASURED.
- Whether the `[Theory]` rows count as written is PREDICTED.
- `dotnet --version` was not invoked. The 10.0.404 pin is copied from the form kits.
- Code search is the default-branch index. It was used beside the downloaded blobs, never alone.

## Outside the fences
- **Writes:** the kit, its `.measured`, this report, and `fleet/state/s482/d2808/` (scratch: `src/` blobs, `after/`, `kit-tools/`, job logs, `tree.txt`, `branches.txt`, `getblob.py`, `mkafter2808.py`, `readbytes2808.py`, `disjoint2808.py`).
- **Reads:**
  - GitHub by `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`. Blobs were fetched by sha with the git blob sha verified. The key-path filter skipped 0, and no tarball was used.
  - OXPd `BACKLOG.md`, `CLAUDE.md` and the Briefs listing, by read verbs only.
- **Not done:** no `cd`, no build, no `az`, no ssh, no host HTTP, no Jira, no card read, no credentials folder opened. Read-list total: 92818 B by program (`readbytes2808.py`).
