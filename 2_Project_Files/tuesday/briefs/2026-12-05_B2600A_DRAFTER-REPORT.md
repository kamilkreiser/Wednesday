STARTABLE: yes — owed 262 only (272 and 293 are closed at source and in BACKLOG.md by pull request 143); one frozen ADDED test file (3 cells, 8 cases, 4 mutants), no product line, no shared file; nothing held under the token word.

# B2600A drafter report: lane A, seat X249, OXPd Server tests (sweep B2580 row OX10)

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600A_SEAT-X249_oxpd2-server-scan-start-answered-device.md`, **60014 bytes** (sha256 `84bbe7df4c7275109d1bdd38501d814f8cf904db4366b6b49e8a659b57068b0b`). Sidecar `.measured` 15205 bytes; `stamp_check.py <kit>` printed `124 claims, 124 measured, 0 not measured`, rc 0.
**Seat tools:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s390/d2600a/seat-tools/` (5 tools copied `cp -n` from kit B2596, hashes equal to its list; plus `PanelScanStartDeviceTests.cs`, `mutants_x249_b2600a.json`, `stoplist.sha256`). `heavy.py` is NOT placed: Tuesday places it (S8; kit B2596's copy hashes `df9add82...249c28`).
**Reading total for the seat (DERIVED, `wc -c`):** about 165 KB: the kit 60 KB, the frozen file 20.5 KB, the source excerpts of READ WHOLE item 6 about 54 KB, kit X216's named sections about 15 to 20 KB, the project CLAUDE.md, six CLARIFICATIONS entries and item 262 about 15 KB.

## BLUF
- The lane is owed 262: the host scan starter's checks of an ANSWERED device call have no Server cell. The kit adds ONE frozen file, `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs` (372 lines). It holds N26 (every call answered), N27 (6 rows: a fault or a malformed answer at each of the three calls) and N28 (a UI context id the library refuses, so an exception becomes the refusal). It also holds `ScanStartDevice`, an `IStartupFilter` on the rig's own host. That class copies the landed `SessionEndDevice` pattern: path and namespaces come from a dry run, and the record points at the rig's own port and pin.
- No red-first run is possible, because the cells pin landed behaviour. The proof is 4 mutants of `Oxpd1PanelScanStarter.cs`, never committed: `mFileFromDefaults` turns N26 red, `mStartNotExecuted` turns N26 and N27 red, `mStartUnchecked` turns N27 red, and `mCatchRethrows` turns N28 red. Each OLD occurs once at BASE, and `--list` printed `LIST: 4 mutants, 1 suites, 185 cells` with rc 0.
- Predicted results: hosted total `4892` -> `4900` on both legs, rules `1112` -> `1113`, unit/floor 154, guards unchanged.
- The drafter compiled nothing. Step 4 of the kit compiles the file and each mutant first; any compile error is a STOP question.
- The heavy window is sized honestly: X248 measured about 5 minutes of heavy work against a predicted 70. This kit estimates about 30 minutes, so READY falls at Step 0 + 90.

## Items, re-measured at BASE `eb63df22d95734980b6fedaf5774f190c98e54c2` (GET `commits/main` after `date` printed 01:01:30)
| Item | State | The read |
|---|---|---|
| 262 (stub device, answered-call checks) | **OPEN, built by this kit** | `BACKLOG.md:2002` reads `262. - [ ]`. Under `tests/Datasec.Suite.Server.Tests`, 0 files name `GetDefaultBasicOptions`, `ScanStartDevice` or `PanelScanStartDeviceTests` (control: 2 files in the Oxpd1 adapter tests). The only cell reaching the device call is N17 (`PanelDeviceCellTests.cs:360`), whose device answers no scan call. |
| 272 (CW01 rows) | **CLOSED by PR 143** (`030e7ac3`), ticked by the records pass of 2026-12-04 | `BACKLOG.md:2077` reads `272. - [x]` with a `Closed:` line. At source `CertificateWatchCensusTests.cs:22`-`:30` holds 9 rows, 3 of them `-extra`. |
| 293 (wire rows, README row, R04) | **CLOSED by PRs 143/144/149**, ticked 2026-12-04 | `BACKLOG.md:2232` reads `293. - [x]`. R10 (`PanelRouteCellTests.cs:342`) sends the five owed forms (`:337`-`:341`), R11 is at `:362`, and `Server/README.md:46` words a final `/` as not refused. The sweep's "293 MEASURED open" was a false open: it searched for `http://`, but R10's absolute form is `https://` (`:347`). `%00` appears only in 293's title, not in its owed rows: Q-A2. |
| Items closed by PRs 171-174 (the commission's list) | none in this lane | `compare a1c8eadc...eb63df22`: 47 files, 0 under `src/Datasec.Suite.Server` or `tests/Datasec.Suite.Server.Tests` (control: `Panel/` 14). |
| Held under the token word / card `datasec-oxpd-token-custody-1204` | **none held** | The starter's credential is the device's admin password, not a user's Microsoft token. The lane adds tests only, and its device keeps yes/no answers instead of values (D4). The card was read via `decision_queue.sh show` (status open, 3 options). There is one exposure, Q-A8: under option b the M577 leaves the Microsoft apps, so this starter may lose its caller. |

## D-decisions (Tuesday's as coordinator)
- **D1:** the cells call the host-bound starter directly from DI, not through the scan route.
- **D2:** 272 and 293 are not built. `PanelPathGuard.cs` is owned but stays unchanged.
- **D3:** the starter's first two checks have an outcome half that is equivalent under the library's rule (`Oxpd1Scan.cs:501`): an answered options call without HP's options is `MalformedAnswer`. A mutant that drops the whole check cannot compile, because the pattern variable would not be definitely assigned. So the option rows of N27 pin the chain stopping, but no mutant is claimed for them.
- **D4:** no value is kept or logged. Every cell asserts that no captured log line holds the admin value, the secret or a cell's UI context id.

## Q-questions with defaults (all in the kit)
- **Q-A1** scope = 262 only. Recommend yes.
- **Q-A2** the `%00` residue of 293's title is not built: R10's name says five forms, and the records closed 293. Recommend the default.
- **Q-A3** call the starter directly rather than through `PanelPaths.OneDriveScan`. Recommend direct.
- **Q-A4** record D3 as equivalent, with no product change. Recommend the default.
- **Q-A5** gate tier G2 (tests only). G1 is the alternative because the cells sit on the admin-credential path. Recommend G2, with the token question in the brief.
- **Q-A6** names, and READY at Step 0 + 90 / push by + 75. Recommend the default.
- **Q-A7** Opus, round 1 of 2.
- **Q-A8** build now despite the custody card's option b. Recommend build now: tests only, cheap.
- **Q-A9** a 247-class red of a landed Server cell in the lane's own Server-tests or mutant runs is RECORDED, not a STOP. A red of N26-N28 outside the mutant run is always a STOP. Recommend the default.

## OWNS intersection (MEASURED by program, `<d>/partition.txt`)
- My kit owns exactly ONE path: `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs` (A).
- **Against kit B2600B (X250)**, 5 files read from its THE FILES (Panel root + `Panel.Tests`): 0 hits against my globs; my path appears in their files 0 times; their globs hit my path 0 times.
- **Against kit B2600C (X251)**, 4 Mailflow files: 0 hits in either direction.
- Controls: a planted `tests/Datasec.Suite.Server.Tests/X.cs` hits my glob (1), and a planted `src/Datasec.Suite.Panel/X.cs` hits B's (1).
- **Kit B2600D (X252) was not on disk** (`ls briefs | grep -c '^2026-12-05_B2600D'` printed 0 at 01:19:37), so it was checked against the commission's table only.
  - Lane D's "tests in a NEW file" may land under `tests/Datasec.Suite.Server.Tests/`. That would hit my commission glob, but not my one path.
  - The kit makes a STOP at rebase of any lane-D file with my file name or my four type names (`ScanStartDevice`, `ScanStartRequest`, `ScanStartFailure`, `PanelScanStartDeviceTests`).
  - **Tuesday should re-run the intersection once D's kit exists.**
- X238/X239 (held) files: 0 in common.
- Kit B cites `tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:611` as a read (not in its THE FILES), so there is no write overlap.

## The new file's own checks (MEASURED over the frozen text)
- Size and bytes: 20516 bytes and 372 lines. 0 bytes outside printable ASCII + LF, 0 tabs, 0 CR, a final LF, 0 trailing-space lines.
- String forms: 0 `"""`, 0 `@"`, 0 `$"`.
- Cell bound: 3 indented `[Fact`/`[Theory` lines, each with `Timeout = HostRig.CellTimeoutMilliseconds` (cell B01 requires it), and 6 `[InlineData(`.
- Scans: the B-number/seat-id scan is underscore-aware and printed 0 (control 2); `(?i)b[0-9]{4}` printed 0 (control 1); `words.py` printed `WORDS: clean (1 files)` (control `13 of 13`).
- Banned names in the kit: underscore-aware name scan 0 (control 1); card ids in the kit 0.
- The token words `password`/`secret` DO occur in the file, because it asserts that values are absent. The kit's Step 7 says these are expected.

## Facts re-measured with instruments (selection; full list in the kit's FACTS and the sidecar)
- BASE push run `47337377260`: linux and windows `total: 4892`, skipped 4/21, guards 48/49 (46/47), rules `RULES: clean (1112 files)`, `Ran 154 tests`, floor 154. The Server tests assembly ran in 1m 45s hosted.
- No open PRs. `matching-refs/heads/b2600` returned 0 (control `heads/b25` 34). `.private`/push `true true`. `heavy-slots` is `2\n` and no `wave1-*` lock exists.
- Toolchain: dotnet `10.0.404`, gitleaks `8.30.1`. Load at 01:11: 1.44.
- Cell census at BASE: 182 labels, 182 unique, 0 in column 1, 182 of 182 with the bound. After the file: 185. `[InlineData(` 366.
- `launch_when_cool.sh`'s header holds NO OXPd slot rule: it is a load waiter, and the slot rule lives in `heavy.py`'s header lines 8-17. The kit says it takes ONE OXPd heavy slot through `heavy.py`.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Input | Produced by / at BASE |
|---|---|---|
| 0 | kit + S1-S8 | Tuesday's stamp |
| 1 | `<src>` (incl. `stoplist.sha256`), `heavy.py`, origin, S2 numbers | drafter scratch; Tuesday S8; GitHub; stamp |
| 2 | files at BASE, frozen file | Step 1 clone; `<lane>/gate` |
| 3 | restored built BASE, frozen file | Steps 1, 2 |
| 4 | tree with file, json, empty `keep-compile` | Steps 3, 1 |
| 5 | compiled tree, rows undone, empty `keep` (made in 5) | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, `words.py`, message file | Steps 6, 1, written before 7 |
| 8 | commit, origin/main, `hosted3.py`, S2 numbers | Steps 7, 1; stamp |

## PRIOR-WORK commands Tuesday re-runs at the stamp
- (a) `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2600a --jq length` should print 0. Control: `heads/b25`.
- (b) Over the BASE tarball, or by `git grep` at S2: `grep -rl -i -E 'ScanStartDevice|PanelScanStartDeviceTests|GetDefaultBasicOptions' tests/Datasec.Suite.Server.Tests` should list 0 files. Control: the same over `tests/Datasec.Suite.Adapters.Oxpd1.Tests` lists 2.
- (d) `/usr/bin/grep -n -E '^262\. - \[ \]' BACKLOG.md` should print 1 line.

## UNMEASURED / NEVER RUN
- Nothing was compiled, built or tested. The 8 new cases, the Server tests executable BASE `Total`, every mutant's red set, and that the file compiles under `TreatWarningsAsErrors` (xunit analyzers included) are all PREDICTED.
- What Kestrel or the rig logs at Trace: N26-N28 assume at least one captured line exists (`Assert.NotEmpty` control). That is GENERAL KNOWLEDGE, not run.
- What a printer answers to any scan call.
- Lane D's file list.
- `gh auth status` was not run as such, but every `gh api -X GET` under OXPd's config returned data.

## Outside the fences (disclosure)
- Read-only throughout. Writes were limited to:
  - the kit, its sidecar and this report;
  - scratch under `fleet/state/s390/d2600a/` (tarball, `base/`, `hosted/`, `tools/`, `seat-tools/`, `card.txt`, `claims.txt`, `meas.txt`, `fill.py`, `labels_*.txt`, `partition.txt`).
- No `/tmp` write, no project-folder write, no Jira, no GitHub write, no mail, no board post. No `cd` (the hook refused one attempt; it was re-issued without it).
- The card was read only by `decision_queue.sh show <exact id>` into scratch; no `list` verb was used.
- Read in Tuesday's tree: the commission, DRAFTER_RULES, commissions B2581 and B2561, sweep B2580 whole, kits B2596 (whole) and B2593A (head), verdicts B2594, B2595, B2598 and B2599 (findings), ledger rows dated 2026-12-04, the `launch_when_cool.sh` header, the `stamp_check.py` header, and the B2600B/B2600C kits (OWNS/FILES sections only).
- No `B259?*_ANSWER-*` file exists (`ls | grep` printed none).
- Read in the project: `BACKLOG.md` (items 262, 272, 293), `CLAUDE.md` lines, `.tools` listing, `heavy-slots`. No key folder was opened (0 key paths in the tarball).

LAST READ: Sat  5 Dec 2026 01:19:37 AEDT
