STARTABLE: yes — owed 304 has one open code point (a printer id joined unescaped, MEASURED at e5faf6b5) and two text points, gate B2594 F1 is open at `CloudDeviceTokenHolder.cs:311`; the kit is drafted, its 12 edits applied clean on BASE's files, checks 5/5 PASS with controls 6/6 FIRED, stamp_check exit 0

# Drafter report B2605 lane B (seat X254, OXU Universal Print library)

Drafter: read-only, Opus 5.5, for Tuesday s392. First `date` 02:49:02 AEDT, last before this report 03:05:00 AEDT, Sat 2026-12-05.

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605B_SEAT-X254_oxpd2-up-library-printer-id-and-seam.md`, **69960 bytes** (`wc -c`). Sidecar `.measured` 19910 bytes; `stamp_check.py <kit>` printed `158 claims, 158 measured, 0 not measured`, exit 0.
**The seat's reading total: about 170 KB** (DERIVED: kit 70 KB, project CLAUDE.md 12 KB, BACKLOG item 304 3 KB, the five whole source files 49 KB, the partial test-support reads 17 KB, the named parts of kit X216 estimated at 20 KB of its 89 KB). That fits one Opus window with room to spare.
**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s392/d2605b/` holds `src/` (the BASE tarball, 1113 files), `base/`, `draft/`, `seat-tools/`, `prog/`, `hosted/`, `partition.txt`, `meas.txt`, `draft-*.txt`, `owed_304*.txt`, `branches.txt` and `card_custody.txt`. One earlier draft was moved, not deleted, to `_quarantine/draft-1`.

## BLUF
- **BASE:** `e5faf6b545c7094df66a2e5995013003da4c9124`. My GET of `commits/main` at 02:49 matches the relayed sha. Open pull requests: 0.
- **The change:** ONE commit modifies 5 files and adds none.
  - **D1:** a printer-id check (one address segment of unreserved characters, and not `.` or `..`) runs in the 3 places that serve all 5 builders.
  - **D2:** the seam's catch disposes the answer under the lock only when it is not the held object. This is gate B2594's own disposition.
  - **D3 and D4:** two summaries record F6 and F7 as design. Text only.
  - **New cells:** U22 (11 rows) and T18 (1). The Universal Print test executable is PREDICTED to go from 524 to 536 cases, and hosted from 4909 to 4921.
- **Proofs:**
  - RP-A (BASE's two product files) PREDICTS 9 reds: U22's 8 refused rows and T18.
  - 8 mutants, one per call site. Gate B2601's I1 showed that a red proof only reaches the first failed assertion, so each site gets its own mutant.
- **Gate:** G1. **Lock:** one OXPd heavy slot. **Window:** READY at Step 0 + 120.

## Items, re-measured at e5faf6b5
| Item | State | The read |
|---|---|---|
| 304 F1 (the reader's malformed optional reads, the password pair; sweep: CARRIED) | **CLOSED by PR 160** (`0b61c05f`) | `InfraAnswerTests.cs:200` U21 has 12 rows covering every shape the review's F1 named (`cat -n` read). PR 160's file list includes `InfraAnswerTests.cs` (GET). Dropped. Shapes still unrowed (empty password, two encryption values, a malformed language part) are named under OUTSIDE THE FRAME (i) for records |
| 304 F2 (Print-URI writes raw text) | **CLOSED by PRs 160/171** | `IppRequestBuilder.cs:217` refuses `c <= ' ' \|\| c >= '\u007f'` before the parse |
| 304 F3 (a summary states an unbuilt use) | **CLOSED by PR 160** | `IppFetchedJob.cs:14`-`:15` now read "whose names are on the creatable list ... in wire order". `copied into the job sent` 0 (control `creatable list` 1) |
| 304 F5 (printer id unescaped; sweep: MEASURED) | **OPEN → D1, U22, 6 mutants** | `:54`, `:260`, `:281` join the id. Its only checks are `ThrowIfNullOrWhiteSpace` at `:46`, `:78` and `:252`. `CheckPrinterId` 0 (control `CheckJobTarget` 4) |
| 304 F6, F7 (named nowhere) | **OPEN → D3, D4 (text)** | `IppJobPassword.cs:42` "The octets of the password." The library has no README under `Ipp/` (`find`: only `Registration/` and `Release/`) |
| Gate B2594 F1 | **OPEN → D2, T18, 2 mutants** | `CloudDeviceTokenHolder.cs:311` `answer.Dispose();` is unconditional. FACT 2 derives that BASE hands zeros to the next caller |

## OWNS intersection
- **The program:** `<d>/prog/disjoint.py` expands my two folders over the 1113 BASE paths (87, matching the sweep's OXU count). It printed `PAIRS 6 overlapping 0`.
- **Lanes checked:** B2605 lanes A (X253), C (X255) and D (X256); kit D of B2600 (X252, 3 files); X239 (3 files); B2604 lane A (R404 records files).
- **Controls:** 6 of 6 planted paths fired, and the own-glob control keeps `tests/Datasec.Suite.Panel.UniversalPrint.Tests/` out.
- **The other side:** kit X256 (`2026-12-05_B2605D_SEAT-X256_...md:147`) lists `src/Datasec.Suite.UniversalPrint/**` as NOT its own, so the partition holds from both sides.
- **Not yet on disk:** the kits of lanes A and C, so they were checked against the commission's table only.

## Questions for Tuesday (each default already assumed in the kit)
- **Q-B1 (STOP-CLASS):** close F1 with D2, so a held object answered and then thrown on by the seam is kept, as `Finish` keeps it (default). Alternative (b): dispose it and drop it from the entry, so the holder keeps less.
- **Q-B2 (STOP-CLASS):** REFUSE a printer id outside the unreserved characters, or equal to `.`/`..`, in all 5 builders (default). Alternative (b): percent-escape the id. Alternative (c): name the point in the summary only.
- **Q-B3:** record F6 and F7 as design in the summaries (default). Alternative: hold reasons to the keyword rule in code.
- **Q-B4:** treat 304's reader points as closed by U21 and add no new rows (default). Alternative: add 3 rows to U21.
- **Q-B5 (STOP-CLASS):** every Universal Print red outside RP-A's 9 and the mutant runs is a STOP (default).
- **Q-B6:** ONE G1 gate (default). Alternative: G2.
- **Q-B7:** READY at Step 0 + 120, push by Step 0 + 100 (default). Alternative: Step 0 + 150 if both slots are busy.
- **Q-B8:** names `X254`, `b2605b-x254`, branch `b2605b/x254-up-library-printer-id-and-seam`, pane `Datasec/OXPd2-X254` (default).

## Token custody
Card `datasec-oxpd-token-custody-1204` reads `open` (`decision_queue.sh show`, status line only). D2 changes only the catch of the `internal` test seam, which is null outside the tests (gate B2594 answer 2, RELAYED; the library's only `InternalsVisibleTo` is its tests). So no production path stores, logs or relays a token more. Q-B1's alternative (b) is offered for a holder that keeps less. Nothing is HELD.

## UNMEASURED
- **No C# was compiled and no test was run.** Every total, red set and mutant MATCH is PREDICTED. The kit's Step 4 compiles every frozen line and every mutant first, and treats a compile error as a STOP question.
- **BASE's local Universal Print total of 524** is RELAYED from gate B2594's reading of X246's logs. The tree is unchanged since `c69b8f11` (GET `commits?path=`).
- **Real print-service printer ids:** whether they always pass D1's set is unknown (no tenant read). The landed fixture is a GUID of the same shape.
- **RFC 3986's unreserved set** is general knowledge, cited as such in the kit.
- **Analyzer reaction** to `IsAddressCharacter` going unused under mutant `mPrinterIdAnyText`: the compile pass decides it.
- **Lanes A and C:** their kits were not on disk when I finished.

## CHAIN INPUTS (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>` with `heavy.py`, the origin, S2's numbers | the drafter's scratch, GitHub, the stamp |
| 2 | the files at BASE | Step 1's clone |
| 3 | the edits json and `apply_x254.py` | `<src>`, copied to `<lane>/gate/` at Step 1 |
| 4 | the built BASE, the edited files, the mutants json, empty `keep-compile` and `redproof` | Steps 1 and 3 |
| 5 | the compiled tree, the mutants json, `keep` made at Step 5 | Steps 3 and 4 |
| 6 | the green tree | Step 5 |
| 7 | the staged tree, `checks_x254.py`, `words.py`, the message file | Steps 6 and 1, and a file written before 7 |
| 8 | the commit, `origin/main`, `hosted3.py`, S2's numbers | Steps 7 and 1, and the stamp |

## RAN and outside the fences
- **GitHub:** GETs only, under OXPd's `GH_CONFIG_DIR` (commits, pulls, refs, branches, check-runs, job logs, tarball).
- **Local reads:** `awk` over BACKLOG (read only); `ls` of `.tools/` and `Briefs/`; `od -c heavy-slots`; `--version` of dotnet and gitleaks; `git rev-parse` in `<repo>` (read verb); `decision_queue.sh show` of one exact card id into scratch.
- **Files placed:** `heavy.py` and five tools in my own `seat-tools/` (`cp -n`; heavy.py sha256 `df9add82...` equals its source).
- **Not done:** no write in any project, Jira, mail, board or `/tmp`; no build, test, lock, az, ssh or docker.
- **Two self-reported slips, both refused before running:** one command carried a no-op `cd` and one an `rm`. The hooks refused both and nothing ran. The `rm` was replaced by a move into `_quarantine/`.

LAST READ: Sat 5 Dec 2026 03:05:00 AEDT
