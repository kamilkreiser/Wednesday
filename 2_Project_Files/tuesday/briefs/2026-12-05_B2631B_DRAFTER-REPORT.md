STARTABLE: YES — lane B (OXAR, seat X267): gate B2628 m1, I1 and I5 are all still open at BASE bc60ff07, every line is frozen in seat-tools, and stamp_check exits 0.
Kit: `2026-12-05_B2631B_SEAT-X267_oxpd2-agent-recorder-guard-and-pool.md`, 64557 bytes (`wc -c`). Sidecar `.measured`: 184 claims, 184 measured. Seat reading total about 185 KB: kit 64.6, project CLAUDE.md 12.2, X216 sections about 25, edits program 27.8, expected diff 23.4, verdict parts about 8, source pages about 25.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s406/d2631b/`. Seat tools are in `seat-tools/`. Base and after trees are `main/` and `after/`. Job logs are in `hosted/` and the disjointness output is `disjoint.txt`.

## DIFFERENCES FROM THE SWEEP AND THE COMMISSION (my read at source; these come first)
1. **m1 form.** Sweep B2630's ticket sentence says "under the route's try". The kit puts the guard in the recorder instead, as `Oxpd1AgentFrameRecorder.Start` (null on any exception), and the route calls only that.
   - Why: at BASE the route's catches (`AgentRoute.cs:47`, `:52`, `:58`) map an exception to 503 (no byte read) or 400.
   - So moving the two steps into that try would still change the answer, which is exactly what m1 forbids.
   - Q-D1 offers the sweep's wording and the gate's "soften the sentence" option as alternatives.
2. **I1 reach.** The sweep names only the recorder's stream. The kit also overrides `ReadMark`'s span read and both copies.
   - The recorder's `Read(Span<byte>)` forwards to `ReadMark` on the route.
   - Without `ReadMark`'s own override, the base span read would still rent a pooled array.
   - The gate itself flagged `ReadMark` as "the same shape off (pre-existing)".
   - Q-D2 covers this.
3. **I5.** Lines `:135` and `:596` are confirmed at BASE (`grep -n`); `:596` becomes `:607` after the group. The kit also adds a Settings row and a new agent-route item. The environment form of the key is not written: it is GENERAL KNOWLEDGE only.
4. **Base numbers.** The commission's figures are confirmed: total 4985 on both legs, rules 1125, unit and floor 160, guards 48/49 (46/47), all from the job logs of run 47447549729. The lane adds no tracked file, so rules stay 1125. The predicted total is 4993.
5. **Seat id and owned paths.** X267 is unused: 1 file holds it, the commission itself; control `X264` gives 45 lines. The owned paths are exactly the sweep's 4.

## BLUF
- **The change:** one commit, 4 files modified, 17 frozen edits.
  - `Start` guards the switch read and the 65537-byte make.
  - `Read(Span<byte>)`, `CopyTo` and `CopyToAsync` are overridden on both streams. The copies go through `Oxpd1AgentRoute.CopyCleared` and `CopyClearedAsync`, which use the copy's own buffer and ZeroMemory it.
  - The README names the recorder in 3 places plus a Settings row.
- **New cells, +8 rows:**
  - FR09 (2 rows): services or configuration that throw. Two controls must fire. The route's answer must be byte-equal to its answer with no services.
  - FR10 and FR11 (3 rows each): a pool probe on the test's own thread, after a premise control that must fire.
- **Mutants:** 6 rows. `--list` printed `LIST: 6 mutants, 1 suites, 200 cells`.
- **Not compiled.** Nothing was compiled by the drafter. `TreatWarningsAsErrors` is on, so the kit's compile-first step makes any compile error a STOP question to Tuesday.

## FACTS RE-MEASURED (instrument; control)
- **main:** `gh api -X GET commits/main` at 10:48:54 printed `bc60ff078f99ef492ce609a035e939fbd4878b34` (PR 187). Open pull requests: 0. Seven check-runs, all `completed success`, at 10:53:10.
- **BASE file hashes:** the three code files equal kit B2620F's AFTER hashes (`shasum -a 256`), so PR 187 landed them byte for byte. README sha256 `1a1de773...`.
- **PRIOR WORK at BASE:**

  | read | result | control |
  |---|---|---|
  | `Oxpd1CaptureStream? Start(` in the recorder | 0 | `IsOn(HttpContext context)` 1 |
  | `override int Read(Span<byte>` in each file | 0 | `ReadAsync(Memory<byte> buffer` 2 |
  | `override void CopyTo(` | 0 | — |
  | `Oxpd1:AgentFrameRecorder` in the README | 0 | `agent route` (any case) 3 |
  | `FR(09\|10\|11)_` in the cells file | 0 | `FR0[1-8]_` 8 |

- **Refs and folders** (10:53:46):

  | read | result | control |
  |---|---|---|
  | `matching-refs/heads/b2631b` | 0 | `heads/b26` 13 |
  | `heads/b2631` | 0 | — |
  | `Briefs/` names `x267\|b2631` | 0 | `x26` 16 |
  | `.tools/` names `x267\|b2631` | 0 | `x26` 6 |

  `heavy-slots` reads `2\n` (`od -c`), and no lock folder exists.
- **Repository:** `.private` true, `.permissions.push` true.
- **Toolchain:** dotnet `10.0.404` (drive-local), gitleaks `8.30.1`.
- **Shared checkout:** `<repo>` is stale. `cat-file -e bc60ff07^{commit}` gave rc 128, and HEAD is `6e2629bc` (10:59:52).
- **Edits program:**
  - `proto` and `apply` on a copy of BASE: 17 `OLD-count 1` lines, then `GROUP all: 17 edits in 4 files, 0 new files`.
  - Re-applying to the applied copy is refused: rc 1 at `EDIT E02 ... OLD-count 0`, before any write.
- **Diff and test counts:**
  - Expected diff: 434 lines, 294 added and 11 removed.
  - `ST` counts BASE -> AFTER (labels.py and `grep -c -E`): `[Fact` 110 -> 110, `[Theory` 87 -> 90, `[InlineData(` 397 -> 405, labels 197 -> 200, `.cs` files 35 -> 35, column-1 count 0.
- **Text checks over the 294 added lines** (each with a control):
  - `words.py`: `WORDS: clean (1 files)`; its control printed `CONTROL FIRED: 13 of 13`.
  - B-number and seat scan: 0 (planted control 3).
  - `oxpd2`: 0 (control 1).
  - Forbidden calls: 0 each.
  - Non-ASCII, tabs, CR: 0.
  - Person names: 0 (control 1).
  - `rawcheck`: total 0 (control opener 2, close 0).
- **gitleaks** over scratch copies of the 4 AFTER files: `no leaks found`. Planted-token control: `leaks found: 2`.
- **Disjointness:** `disjoint2631b.py` is a narrowed copy of sweep B2630's program, run over the BASE tree.
  - Its 1125 files are the same set as the sweep's `tree.txt` (`cmp` of the two C-sorted lists).
  - OXAR vs OXHR, OXR2 and R414 printed `pairs 6 overlapping 0` and `OXAR owns exactly the four: True`.
  - All 4 controls printed `True`.
  - Lane A's kit names these 4 paths in its header and refuses `SV/Oxpd1/` and `SV/README.md` in its property (lines 3 and 59).

## D-DECISIONS (Tuesday's defaults; detail in the kit)
- **D1:** the guard lives in the recorder (`Start`).
- **D2:** both streams get the three overrides.
- **D3:** the README changes `:135`, adds a new item, adds a Settings row, and changes the Limits line (`:607` after).
- **D4:** the pool probe uses its own premise control.
- **D5:** no new field, sink or static.

## Q-QUESTIONS FOR TUESDAY (defaults already assumed in the kit)
- **Q-D1 (STOP-CLASS):** guard in the recorder. Recommend: the default.
- **Q-D2 (STOP-CLASS):** override both streams. Recommend: the default.
- **Q-D3 (STOP-CLASS):** the two sentences, the new item and the Settings row. Recommend: the default.
- **Q-D4:** 6 mutants, with no async-copy row and no ZeroMemory row. Recommend: the default.
- **Q-D5:** one G1 gate. Recommend: the default.
- **Q-D6:** Opus, round 1 of 2. Recommend: the default.
- **Q-D7:** names; READY at Step 0 + 180. Launch beside lane A (X266) in the second slot, with lane C as the third. Recommend: the default.

## UNMEASURED / NEVER RUN
- **Compilation:** no line was compiled. These points were checked only against GENERAL KNOWLEDGE:
  - `Stream.ValidateCopyToArguments` is a protected static.
  - Analyzer behaviour under `TreatWarningsAsErrors`: xUnit1051 is met by passing `Ct`; no CA rule at default level is expected to fire.
  - `Activator.CreateInstance` with 5 arguments is unambiguous.
  - `IConfiguration`'s members.
- **Pool-probe determinism:**
  - That `ArrayPool<byte>.Shared` hands back, on the same thread, the array just returned is GENERAL KNOWLEDGE. The cells' premise control turns it into a measurement at run time.
  - That the base `Stream.Read(Span)` and `CopyTo` rent arrays of 4096 and 81920 bytes is GENERAL KNOWLEDGE. If wrong, the mutant rows show it as a DIFFER, not a false green.
- **Mutant and hosted runs:** the `MUTANTS: 6 of 6 MATCH` line and every test total are PREDICTED.
- **Run time:** the window of about 95 heavy minutes is DERIVED, not timed.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** the kit, its sidecar and this report, plus scratch under `fleet/state/s406/d2631b/`. Two of my scratch trees were superseded and moved to `d2631b/_quarantine_1/` (a hook refused `rm`). Nothing was written in any project folder.
- **GitHub reads:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
  - The first log GET was refused for escape sequences and wrote empty files. It was re-run with `--allow-escape-sequences`, a read flag.
- **Not done:** no Jira call, no `decision_queue.sh` call of any form, no build or test, no `/tmp` write, no `cd`, no host HTTP, no az, ssh or docker.
- **One Bash call was refused by a hook** (an unquoted `======` separator) and re-issued with `----`. A recursive `grep -r` over `tuesday/briefs` timed out and was stopped; it was replaced by a top-level grep.
- **Not read:** lanes A and C (only the existing lane A kit's lines 3 and 59, for the partition), the ledger beyond today's and yesterday's row headlines, `briefs_staged/`, scoreboard, any WEDNESDAY tree.

LAST READ: Sat  5 Dec 2026 11:05:41 AEDT
