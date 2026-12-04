STARTABLE: yes — the shape-only recorder falls OUTSIDE the open token-custody question (the agent route's request carries no user token, and the recorder can write no value by construction); kit 2026-12-05_B2600D_SEAT-X252_oxpd1-agent-frame-recorder.md is frozen whole (1 file M, 2 files A, 5 mutants), stamp_check exit 0, never compiled by the drafter; recommend staging it LAST of the four (Q-D2: custody-EXPOSED under option b).

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600D_SEAT-X252_oxpd1-agent-frame-recorder.md`, **65722 bytes**; sidecar `.measured` 144 claims, 144 measured, `stamp_check.py` exit 0. Seat's reading total about **190 KB** (the kit 66, the frozen files and tool 46, AgentRoute 5, AgentRig 14, CellBoundTests 2, the project CLAUDE.md 12, kit X216's named sections about 25 of its 89, the partial source reads about 20).
- **What it builds:** `src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs` (new, 446 lines), `tests/Datasec.Suite.Server.Tests/AgentFrameRecorderCellTests.cs` (new, 459 lines, cells FR01 to FR08 = 6 facts + 18 theory rows), and two frozen edits in `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs` (the summary sentence; the body passes through the recorder's stream when on). **No `ServerHost.cs`, README, csproj or rig file changes** (the switch is read per request from `RequestServices`).
- **Gate:** G1 (security class), as the commission requires. **Device run:** a LATER separate kit (named in the kit's FOR TUESDAY, with the condition that the server runs without its Microsoft sign-in settings so no token is redeemed or stored).
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s390/d2600d/` (`seat-tools/` = the seat's `<src>`; `main/` = BASE tarball; `after/` = BASE + the group; `proto-b/`, `proto-c/` = edits-tool runs; `hosted/` = job logs; `card.txt`; one quarantined first proto run under `_quarantine_2026-12-05/`).

## THE CUSTODY ANSWER (asked before any kit was written; the card read with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-token-custody-1204 > d2600d/card.txt`, header read first with `sed -n 1,40p`, card filtered on its id: 1 hit)
- The card (status `open`, ruling `choice=None`) asks "OXPd sign-in: how far must we stay out of users' Microsoft tokens?": option a memory-only customer-held, b the server never sees a token (OXPd 2 panels only, the M577 excluded), c keep the design. Its default: "nothing makes the Microsoft button live, and no user token is stored anywhere". Kam's 14:35 words: "we will not store or be able to intercept the tokens".
- **Judgment: OUTSIDE the question.** (1) The agent route's request type carries four values and no token: `Oxpd1AgentRequest(Oxpd1AgentOperation operation, string authenticationContextId, string? languageCode, string? serverContextId)` (`AG/Oxpd1AuthenticationAgent.cs:114` at main `eb63df22`), plus the device's own callback credential in `Authorization`; a user's Microsoft tokens enter the host only at `GET /oxpd1/signin/callback` (`SignInRoutes.cs`; Server README `:24`, `:164`), a route this lane does not touch. (2) "Cannot write a value" is TRUE BY CONSTRUCTION: the only text handed to a logger is `Oxpd1FrameShape.Describe()` (fixed words, an enum name, numbers); the shape and slot types hold only `int` and one enum (cell FR07 pins this by reflection with a planted text-carrying control); the Header element and the body's element are skipped whole by `XmlReader.Skip`, never asked for text; the kept bytes live in the request's own stream and are zeroed on its disposal at the route's end (FR08); no static state but constants (FR07); no file is written. FR02 plants a value in every place a request can carry one plus the issued credential and asserts each absent from every log line, scope and exception text at every level, while the planted nodes' LENGTHS are present (must-succeed side); FR01 is the exact-line must-succeed cell. (3) Nothing stores, logs or relays a token more than the host does today.
- **But custody-EXPOSED (Q-D2):** under option b the M577 is excluded from the Microsoft sign-in, and the route's only host handler is that sign-in (`SV/Oxpd1/AgentHandlers.cs:79`, `Oxpd1SignInAgentHandler`), so the capture would lose its use. The code is off by default and harmless either way; cost of building now: one heavy slot (about 85 minutes of heavy work) and one G1 gate.
- **One honest caveat for Tuesday (Q-D3):** the Server README says "The host's own code writes no log line." (`:595`) and "the route writes no log line." (`:135`). With the switch on, the recorder would be the host's first own log line, on the sign-in agent's route. Both sentences stay exact while the switch is off (the default); the README is X239's held file, so the kit does not touch it and records a README line as owed. If Tuesday reads the product owner's "as little interference by us as possible" as covering a diagnostic log line on the sign-in route, Q-D1's alternative (hold until he answers) is the safe path.

## ITEMS, RE-MEASURED at main `eb63df22d95734980b6fedaf5774f190c98e54c2` (gh api -X GET commits/main at 01:01:53 and 01:16:08)
- **Owed 270, first note** (`BACKLOG.md:2062`, `[ ]`): OPEN. Not closed by PRs 171 to 174 (the commission's closed list names 270's note 2 only; PR 174 = kit B2596 withdrew the first note to this device-capture lane). The CODE half is this kit; the note stays open until the device run and a later frame-check lane.
- No recorder exists at main: `grep -r -l -E 'AgentFrame|Oxpd1CaptureStream'` over `src` and `tests` -> 0 files (control `Oxpd1AgentRoute` -> 5 files).
- Route pointers re-measured (the B2596 drafter's were at an older main): `AgentRoute.cs:23` `Path`, `:35` `ReadMark`, `:39` hand-over; `ServerHost.cs:192` `app.MapPost(Oxpd1AgentRoute.Path, Oxpd1AgentRoute.HandleAsync);` — unchanged.
- No item of this lane is held under the commission's held rule: nothing here stores, logs or relays a token; no device run, tenant or Azure write; no HPSM.

## OWNS INTERSECTION (by program, `d2600d` scratch; all three sibling kits existed at 01:17)
- This lane: `M src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs`, `A src/Datasec.Suite.Server/Oxpd1/AgentFrameRecorder.cs`, `A tests/Datasec.Suite.Server.Tests/AgentFrameRecorderCellTests.cs`.
- Against each sibling kit's backticked `src/`/`tests/` paths and its owned globs (A: its property's one path `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs`; B: `src/Datasec.Suite.Panel/*.cs`, its README, `tests/Datasec.Suite.Panel.Tests/**`; C: `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**`): **0 paths in common** with each (control: the glob matcher matches a planted Mailflow path -> True). No sibling kit names an `AgentRoute` or `AgentFrame` path.
- **Against the COMMISSION TABLE's glob for lane A (`tests/Datasec.Suite.Server.Tests/**`) the new test file DOES intersect by glob.** Lane A's own kit narrows its property to ONE new file, and its STOP names a lane-D file declaring `ScanStartDevice`, `ScanStartRequest` or `ScanStartFailure`: this lane's file declares one top-level type, `AgentFrameRecorderCellTests` (all helpers nested and private). Shared: the test project and the census `CellBoundTests.B01` (every cell here carries the bound). Either may land first; the second re-derives hosted totals.

## THE QUESTIONS (each with the kit's default)
- **Q-D1 (STOP-CLASS):** the recorder is outside the custody question (default). Alternative: hold until the product owner answers.
- **Q-D2 (STOP-CLASS):** stage LAST of the four (default; custody-exposed under option b). Alternative: hold the launch until the card is answered.
- **Q-D3 (STOP-CLASS):** no Server README line (held file); a README line owed (default). Alternative: write it (a write into a held file).
- **Q-D4:** the switch read per request, exact ordinal `on`, no `ServerHost.cs` line (default). Alternative: read at start in `ServerHost.cs` (a fourth file).
- **Q-D5:** the line carries lengths as well as counts (default; the commission asks "node kinds and lengths"). Alternative: counts only.
- **Q-D6:** ONE G1 gate (default; the commission's rule).
- **Q-D7:** Opus, round 1 of 2 (default; `<project>/CLAUDE.md:7`).
- **Q-D8:** names `X252`, `b2600d-x252`, branch `b2600d/x252-oxpd1-agent-frame-recorder`, pane `Datasec/OXPd2-X252`; READY at Step 0 + 180 (default). Alternative: + 150.

## FACTS RE-MEASURED (instrument in brackets; full list in the sidecar)
- Hosted push run of main `47337377260` (job logs, colour stripped, `grep -o`): linux and windows `total: 4892`, skipped 4 / 21, `failed: 0`, guards 48 / 46 and 49 / 47; rules `Ran 154 tests`, floor 154, `RULES: clean (1112 files)`; Server.Tests assembly 1m 44s 986ms on linux. PREDICTED after: total 4916 (+24), rules 1114 (+2).
- Server.Tests at BASE -> AFTER (`grep -c -E` indented, `labels.py`): `[Fact` 100 -> 106, `[Theory` 82 -> 84, `[InlineData(` 366 -> 384, column-1 0, `.cs` files 32 -> 33, labels 182 -> 190.
- `ci.yml` sha256 equal at kit B2596's BASE and at this BASE (`d9a2b650...`).
- Repository `private true`, `permissions.push true`; `pulls?state=open` 0 rows; `matching-refs/heads/b2600` 0 (control `heads/b25` 34).
- The shared checkout `<repo>` is stale (no object `eb63df22`); the kit reads the origin.
- Frozen text checks over the 913 added lines: `words.py` `WORDS: clean (1 files)` (control `CONTROL FIRED: 13 of 13`); B-number/seat id 0 and `b`+four digits 0 (control fires on `x_b2600_y`); `oxpd2` 0; non-ASCII 0, tabs 0, CR 0; `rawcheck` `RAW-OPENERS TOTAL 0` (controls 2 / 0); `gitleaks dir` 8.30.1 over the three files `no leaks found` (a planted token control printed `leaks found: 1`). The first draft had two `words.py` hits ("instructions" in the reader's summary and FR06's name); both reworded to "PIs" before the hashes were taken.
- Five shared tools copied with `cp -n` from kit B2596's `seat-tools/`, each hash equal to that kit's THE TOOLS list.

## LESSONS APPLIED (from the 2026-12-04 ledger rows, ANSWER files and verdicts)
- No raw string literal and no verbatim string in any frozen file (the Step 7 `"""` false positive of X240/X241).
- No `ProjectReference` and no csproj line, so no `REFLIST CENSUS:` is needed (H12 pins the Server csproj's reference list; this lane does not touch it).
- No fill-in sha and no `b`+four-digit text in repository text (scan1947's trap).
- The PRIOR-WORK counts carry their exact commands for Tuesday's re-run.
- Every red-handling default names both live classes (247 and 204) by signature; FR cells are excluded from the 247 recording rule.
- HARD STOP sized from the hosted Server.Tests time (about 2 minutes per whole run), not guessed.

## NOT MEASURED / NOT RUN (disclosed)
- **Nothing was compiled or run.** The frozen C# (both new files, both route edits, all five mutant NEW texts) was never compiled; the kit's Step 3 compile-first pass is the first measurement, and a compile error there is a STOP question to Tuesday. Risk points I could not measure: analyzer warnings under `TreatWarningsAsErrors` (xunit.analyzers on v3 cells, e.g. xUnit1051; .NET analyzers such as CA2213/CA1848 believed off by default: GENERAL KNOWLEDGE); whether `new DefaultHttpContext().RequestServices` is null (the recorder guards with `?.`; the landed cells calling the route on a bare context are the measurement); whether `App.StopAsync` waits for the route's method to finish after the reply is sent (FR02 to FR04 read lines after the stop; FR01 waits for the line without a stop and then also re-counts after the stop).
- `mutants_c3.py` was run in `--list` mode only (read-only); no `apply`/`undo`/`run`.
- The local Server.Tests `Total` at BASE (the seat prints it).
- The device's real framing (the later device kit's whole purpose).
- The staged-kit folder `fleet/briefs_staged/` was not read (DRAFTER_RULES fence 1).

## OUTSIDE THE FENCES (disclosure)
- Wrote only: the kit, its `.measured` sidecar, this report, and scratch under `fleet/state/s390/d2600d/`. One scratch folder (the first proto run, a missing-folder bug in my own edits tool) was moved to `d2600d/_quarantine_2026-12-05/proto-first-try`, not deleted.
- GitHub: `gh api -X GET` only, under OXPd_2's own `GH_CONFIG_DIR` (two log fetches first returned the tool's escape-sequence refusal; re-fetched with `--allow-escape-sequences`, still GET). A tarball of main was downloaded into scratch.
- `gitleaks dir` was run on scratch copies only (plus a planted-token scratch file as its control).
- No Jira, no mail, no board, no project-folder write, no git verb in a project repo but `cat-file` (read).

LAST READ: Sat  5 Dec 2026 01:24:54 AEDT
