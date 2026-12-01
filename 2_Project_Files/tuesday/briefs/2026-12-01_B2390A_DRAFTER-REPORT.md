STARTABLE: NO

# B2390 lane A drafter report: kit X166, OXPd 1.x card path slice 2 (WC-1)

Drafter: read-only, Opus, for Tuesday s355. Clocks by `date`: first read `Tue  1 Dec 2026 18:36:25 AEDT`; last check `18:50:24 AEDT` (main still `21764321`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390A/`.

**Outputs:**
- Kit `tuesday/briefs/2026-12-01_B2390A_SEAT-X166_oxpd2-card-path-slice-2.md`: 253 lines, sha256 prefix `b60df59cc29f1b3f` at 18:50.
- Its `.measured` sidecar: 124 claims, 124 measured. `stamp_check.py <kit>` rc 0; the `____` count is 9 (S1 to S8 and the last line).
- This report.

## BLUF
- **The kit is complete, but NOT startable now. The plan's partition for row 3 (B2388D) is wrong in practice.**
  - The decode needs ONE `ProjectReference` from the Agents project to `Datasec.Suite.Cards` (owed item 207 says so).
  - NuGet lists every project of a reference closure in each lock file. MEASURED over all 56 locks: `closure equals the lock's project entries in 56; mismatches 0`.
  - So that one line rewrites **4** lock files: Agents, Agents.Tests, **`src/Datasec.Suite.Server/packages.lock.json` and `tests/Datasec.Suite.Server.Tests/packages.lock.json`**. The Server references Agents at `Server.csproj:10`.
  - CI restores with `--locked-mode` (`ci.yml:41`, `:102`). Leaving those two locks stale fails both legs.
  - Both locks are X162's paths, and X162's D-N5 rewrites them. The program printed `overlaps total: 2` (X166 vs A_X162). The plan-row paths alone printed `overlaps total: 0`.
  - The slice-1 kit (B2237) and plan B2388D both said "both lock files". Neither counted the closure.
- **The kit therefore launches only after X162 lands** (or Tuesday ends X162 unlanded), with no live lane owning a Server path. Both are REFUSE AT ONCE items, and S2/S3 carry them.
- **Scope of the slice:**
  - `Oxpd1CardDecoder`: one landed `CardReadAssembler` per reader of each device, `Input` reports only, ordinal order, monotonic `TimeProvider` time under one lock. A reader opens on ordinal 1 of a server context. Created or revoked readers are forgotten. `MaxReaders` is 64.
  - `Oxpd1CardRead`.
  - `IOxpd1CardSink` and `Oxpd1CardReportHandler`, which join slice 1's checked endpoint to the sink.
  - Item 206 closed by a README line.
  - 12 cells, 19 cases, 11 mutants. One G1 gate.

## Decisions Tuesday makes at the stamp
1. **Q-C0, the start.**
   - Default: wait for X162's landing; X166 owns the two Server lock files (lock entries only, checked by a script at Step 3/6).
   - Alternative: re-kit now with NO product reference to Cards: a decoder port in Agents, with Cards referenced only by the test project. That is startable beside X162, but the product path would not decode through Cards until a Server lane binds it.
   - A third option was rejected: `PrivateAssets` on the ProjectReference to keep Cards out of Server's lock. It is UNMEASURED and Server still needs `Cards.dll` at run time.
2. **Q-C2, opening on ordinal 1.**
   - Default: a fresh reader, or a new server context, opens only on HP's ordinal 1, and an event with no server context id is not decoded. This rule exists because the cards library warns that a fresh or reset assembler gives out the rest of a read as a card (`CardReadAssembler.cs:56`; Reset's remark).
   - Cost: a lost ordinal 1 silences that reader until the next start of reading.

Other questions with defaults: Q-C1 (TimeProvider), Q-C6 (sink interface), Q-206 (README line), Q9 (names).

## Facts re-measured (instruments)
- `gh api -X GET commits/main` at 18:36:46 and 18:50:24 printed `21764321695af27d50539d0b32dceed20dce7e28` (tree `43866d18...`). Open PRs: 0. `matching-refs/heads/b2388` 0 rows; `heads/b2390` 0.
- Own clone `<d>/clone` (`--depth 1`): 948 files.
- `closure.py` (sha256 `658461fa...`, run 18:42:25, `<d>/closure_out.txt`):
  - 56 locks checked, 0 mismatches.
  - The Agents ProjectReference changes 4 locks; 0 of them list cards today.
  - Its control (the Cards closure equals the locks that list cards) printed `equal: True`.
  - Disjointness over X162, X163, X164, X165, R370 and X166, 15 pairs: plan paths 0; true paths 2. The controls printed 1, 2 and 3.
- `facts.py` printed every `file:line` with `MISSING 1`, which is the planted control (`<d>/facts.out`).
- Cell census for Agents.Tests (indented; column-1 0): 6 files, `[Fact` 18, `[Theory` 19, `[InlineData` 140.
- New tokens: all 0 (controls 89, 14 and 1).
- The cell table, recounted by program: 6 Facts + 13 rows = 19 cases; 11 mutants; 10 owned files.
- Tools:
  - Six `<src>` sha256 values equal kit X162's.
  - `heavy-slots` reads `2\n`.
  - dotnet `.tools/dotnet` 10.0.404.
  - gitleaks 8.30.1.
- Panes at 18:43: R370, X163, X162, X164, X165. No X166.
- Seat id census:
  - `x166`/`b2390` in `.tools`: 0 (control `x16[45]`: 2).
  - In the briefs names: 0 (control 6).

## Frozen sentences and their source lines
| Frozen text | Source |
|---|---|
| Accessories README text | `README.md` `:8`, `:51` |
| Cards "One instance per reader..." | `CardReadAssembler.cs:5` |
| HP's ordinal-1 sentence | `Oxpd1AccessoriesEvents.cs:103` and `:104` |
| Items 206 and 207 | quoted whole from `<project>/BACKLOG.md` (lines 1549 and 1555), RELAYED |
| TAP-A gives `k7q9w2` and TAP-B gives `p3m8` | DERIVED by a program of `LegacyRfideasRoutine`'s table (`:36` to `:55`) |

## Landed cells that pin what the kit changes (grep over ALL of tests/)
None change.
- `Cards.Tests/NoLoggingReferenceTests.cs:33`: Cards still references the base class library only, because the reference goes from Agents to Cards.
- `Identity.Tests` and `SignIn.Tests` `LimitTests.cs:50` ban Cards in their own direct references. Neither project references Agents.
- `Server.Tests/HostCellTests.cs:258` checks the Server's direct references, which are unchanged.
- No `.cs` test reads a lock file.

## Working directory
The seat never runs `cd`.
- `heavy.py` 4th argument is `'<clone>'` (its env block is at `:398` to `:406`: offline proxies, `DOTNET_ROOT`, and the `CI` pop).
- `mutants_c3.py` and `run_step.py` take the absolute `<clone>`.
- `git -C`.
- Step 1 proves this with `/bin/pwd -P`.

## Chain inputs
| Step | Inputs | From |
|---|---|---|
| 1 | `<src>`, `closure.py`, BASE and its hosted numbers | drafter scratch; Stamp S2 |
| 2 | clone at BASE | 1 |
| 3 | reading, csproj line | 1, 2 |
| 4 | green code, rows file | 3 |
| 5-7 | green head | 4 |

## RAN / NEVER RUN
**RAN:**
- 6 `gh api -X GET` reads.
- One scratch clone.
- `grep`, `sed`, `awk`, `shasum`, `od`.
- `closure.py`, `facts.py`, and `fill_sidecar.py` (my sidecar filler; `os.replace` on my own sidecar).
- `stamp_check.py --init` and the check.
- A `words.py` copy over the frozen names and the subject (`WORDS: clean (1 files)`) and its `--control` (`13 of 13`). That copy is the project's seat tool, sha256 `6f932dc5...`.
- `tmux list-panes`, read only.

**NEVER RUN:**
- `dotnet`, any restore, build, test or mutant.
- `heavy.py`, `hosted3.py`, `mutants_c3.py`, `clone.py`, `run_step.py`.
- The seat's Step-3 lock-diff script and Step-6 checks. They are STOP-severity checks that have never run on real output; the kit's NEVER RUN rule routes a wording failure to `STOPPED: NEEDS TUESDAY`.

**Not established by a run:**
- The tool output lines `LIST: 11 mutants...` and `MUTANTS: 11 of 11...` are copied in form from `mutants_c3.py:97` and `:144`.
- All totals are PREDICTED as BASE + 19 cases, rules + 4, guards + 2 per leg. The guard figure is DERIVED the way X162 derived its own two assemblies.
- Whether the test project sees the Cards types transitively is PREDICTED; the kit STOPs if not.

## UNMEASURED
- Every reader's and device's reports.
- The exact lock JSON a restore writes. Its form is predicted from the Lab lock's `datasec.suite.jobs` entry (`:17`).
- The Server publish file difference.

## Outside the fences
None.
- I wrote only the kit, its sidecar, this report and the scratch folder `<d>`.
- I never ran `cd` and deleted nothing.
- I never opened `3_Access_Keys/` or the contents of `4_Credentials/`; I only pointed `GH_CONFIG_DIR` at it.
- I made no Jira, board, mail or device call.
- I read the architecture document §5.5.2 and §5.8 (project definition, not `Source_Documents/`) and the slice-1 kit B2237 by `grep`.
