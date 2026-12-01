STARTABLE: YES

# B2412A DRAFTER REPORT: kit X173 (OXPd_2, the Teams follow-up of gate B2397, F1 and F2)

Written 2026-12-02 by the read-only drafter (Opus) for Tuesday s357, lane A only. The last `date` before this report printed `Wed  2 Dec 2026 04:26:11 AEDT`.
- Kit: `2026-12-02_B2412A_SEAT-X173_oxpd2-teams-followup-b2397.md`, 292 lines, 9 stamp slots (`____`), last line `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 116 claims. `stamp_check.py <kit>` exits 0 with `116 claims, 116 measured, 0 not measured`.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412A/`. Seat tools: `.../d2412A/seat-tools/`.

## BLUF
- **STARTABLE: YES.** The lane is tests plus README text: two landed files replaced whole, `src/Datasec.Suite.Teams/README.md` and `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs`. No `.cs` byte under `src/` changes. Both paths are inside the lane's own folders, and the partition program found 0 overlap with lanes B and C, PR 117 and the shared set.
- **F1: I recommend shape (i), the README, and the kit builds that.** The Limits line now says three things:
  - a refused address leaves no trace of its form (`MalformedFileItem`, page 0, item 0; its text names no character and no address and does not say the address was the cause);
  - the read-again request has gone out and the file stays uploaded;
  - so the first tenant run reads the form from Graph's own answer for the stored item (the same GET and select), not from this module.

  Why not shape (ii):
  - a count of refused characters is a product change against the module's failure-text rule (`TeamsBrowseException.cs:28`: the text is built "ONLY from the kind and the page and item" numbers);
  - it needs a reason path through `ReadItem`'s null returns and a G1 gate;
  - it tells the first tenant run less than the item read does, and nothing posts to a tenant yet.

  In neither shape does any address text, character or tenant data reach a message or log. The new cells also pin the whole failure text on every refused row.
- **F2: two new cells.**
  - `M14`: DEL, with a tilde control row.
  - `M15`: U+0080, U+0085 and U+009F, with a tilde control row.
  - Each refused row puts one character inside the path, where the landed bidi and accent rows sit.
- **Three mutants:**
  - `mDelTaken`, the gate's named 0x7F upper-bound survivor, turns M14 red.
  - `mC1Taken` takes 0x80 to 0x9F and keeps DEL refused. It turns M15 red.
  - `mFailureTextGrows` turns both red.
- **Deviation from the commission's literal words (Q2):** the gate's 0x7F mutant cannot red-prove the C1 rows. Under it, 0x80 and above stay above the bound (DERIVED from `if (c < '!' || c > '~')` at `TeamsMessages.cs:241`). So C1 gets its own mutant.
- **Size:**
  - Rig `git diff --stat`: `2 files changed, 75 insertions(+), 6 deletions(-)`.
  - 6 new cases. Teams.Tests goes from 179 to 185, PREDICTED.
  - Hosted predicted 3938 on both legs (BASE a8a07d6a 3932 + 6). Rules 970, guards 40 and 41, unit and floor 121: all unchanged.
- **Lane C riding in A:** this kit holds ONE commit and one MANIFEST. Folding lane C in would need a second MANIFEST, a second commit and an ADDENDUM. My default is that C stays its own lane (folders disjoint either way). The call is Tuesday's at the stamp, on lane C's report.

## FACTS RE-MEASURED (instrument and control)
- **Origin (all `gh api -X GET` under the project `GH_CONFIG_DIR`, 04:14 to 04:25):**
  - main is `a8a07d6ae524bfa9e234987a8051c14c19929432`, from PR 116, merged 2026-12-01T16:59:25Z.
  - 1 open PR: 117, head `e1dae070`, 9 files, all Server.
  - `matching-refs/heads/b2412` is 0.
  - `.private` and `.permissions.push` are both `true`.
  - PR 112's 3 files are the lane's.
  - `compare e83e3bdd...a8a07d6a`: 11 files, 0 Teams.
- **Pointers:** `tools/facts.py` over the tarball of a8a07d6a printed 27 hits with `MISSING 0` (`facts.out`).
- **Blobs at BASE:** each tree blob id equals `git hash-object` of the tarball file:
  - README `c79dc3db`
  - TeamsMessageTests.cs `91295c50`
  - TeamsMessages.cs `c7a02635`
  - TeamsBrowseException.cs `968f1157`
- **Partition:** `tools/partition.py` over the 970-blob tree:
  - lane A has 22 blobs;
  - overlap is 0 with lane B (25 blobs), lane C (19), PR 117 (47), the Oxpd1 adapter (14) and the shared set;
  - every planted control counted 1;
  - last line `overlaps total: 0`.
- **Cell census** (indented pattern, column-1 count 0):
  - folder at BASE: Fact 16, Theory 22, InlineData 163;
  - the file at the head: 4, 11, 77.
  - No Teams test reads the README or the failure text: `Teams call failed` counts 0 in all 9 files of the folder, and the control (`TeamsBrowseException.cs:35`) fires.
- **Lane tool on a scratch rig** holding BASE's 4 blobs:
  - dry-run, then apply, then `CHECK x173: PASS (2 files)`;
  - controls: `FAIL 2` before the apply, `REFUSED 3` on a second apply, and `FAIL 2` for check-range BASE..BASE.
- **Mutants:**
  - `--list` printed `LIST: 3 mutants, 1 suites, 40 cells`.
  - Each row was applied and undone on real input with `equal True`. A repeated apply was refused before any write.
  - The lane check afterwards printed PASS.
- **Words:**
  - `words.py`: `WORDS: clean (3 files)`, control 13 of 13.
  - B-number and seat-id scan (underscore-aware): 0 and 0, control 2.
  - Added lines: Task.Delay, Thread.Sleep and catch each 0 (planted control 1). Hosts: only `files.example.test`.
- **Machine at 04:21:** load1 4.42, `heavy-slots` `2\n`, 747 GiB free, dotnet `10.0.404`.
- **BASE hosted (RELAYED, Tuesday's `fleet/state/s357/main_a8a07d6a_r2/hosted3.out`):**
  - every job succeeded on attempt 2: total 3932, succeeded 3928 and 3911, skipped 4 and 21, guards 40 and 41, rules 970, unit and floor 121;
  - its last line is `FAIL 4` only because the reader requires attempt 1.

## D-DECISIONS (Tuesday's defaults, D1 to D5 in the kit)
- **D1:** F1 by the README (shape (i)), with no diagnostic.
- **D2:** two cells (M14 DEL, M15 C1), each with a tilde control. Each mutant is precise to its class.
- **D3:** every refused row asserts the exact failure text, and `mFailureTextGrows` proves that assertion can fail.
- **D4:** the README rule line names DEL and the C1 controls, describing the existing bound.
- **D5:** frozen whole files through `x173_lane.py`. It is X172's `x172_lane.py`, changed only in its docstring lines, file folder and MANIFEST (diff hunks 2c2, 5,8c5,8, 10c10, 31,33c31,33).

## Q-QUESTIONS FOR TUESDAY (each with a default)
- **Q1:** F1 shape (i), the README (default), or (ii), a diagnostic (which would be G1).
- **Q2:** a separate `mC1Taken` for the C1 cell (default). The alternative is the gate's mutant alone, which leaves the C1 rows unproved.
- **Q3:** pin the whole failure text plus the third mutant (default yes).
- **Q4:** the README rule line names DEL and C1 (default yes).
- **Q5:** the red rule with X172's ANSWER-1 folded in.
  - Classes 247 and 204 are RECORDED in a local whole run.
  - A 204-class red is NEWS now that PR 116 has landed: record it and report it, but do not stop on it alone.
  - Any Teams.Tests red, any other red, and every hosted red is a STOP.
- **Q6:** names X173, `b2412-x173`, `b2412/x173-teams-followup`. READY at Step 0 + 180, push by Step 0 + 150.

## UNMEASURED / NOT RUN
- **No build or test was run, so the C# compile is unverified** (drafter fence: no lock). The kit's Step 3 compiles the frozen files and each mutant's NEW text once before any green run. A compile error is `STOPPED: NEEDS TUESDAY`. The constructs are copied from the landed file's own forms:
  - the M07 read and post shape;
  - `Record.ExceptionAsync`;
  - the M05 tuple;
  - `JsonNode.Parse(seen[1].Body)` on a `byte[]` body;
  - a parenthesised switch expression.
- **Whether .NET's `Uri.TryCreate` takes DEL or a C1 control inside an https path is UNMEASURED.** If it refuses one on its own, that row stays green under its mutant. The kit's row-level check catches this, marked NEVER RUN and STOP-severity.
- **Row-level `[FAIL]` counts are PREDICTED** (1, 3, 4), as are the `mutants_c3.py run` result and the Teams Total of 185.
- `hosted3.py`, `clone.py` and `run_step.py` were not run by me; they are byte-equal to X172's (same sha256).

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday |
| 1 | `<src>`: five tools, x173_lane.py, files/x173, mutants_x173.json, message.txt; plus heavy.py (S8), the origin, and S2's blobs and numbers | drafter scratch; Tuesday; GitHub |
| 2 | files at BASE, B2397 VERDICT, BACKLOG 215/257 | Step 1 clone; briefs; project folder |
| 3 | restored and built clone, x173_lane.py, mutants_c3.py and its rows | Step 1 |
| 4 | green tree, empty `<lane>/keep` (Step 3 moves its compile keeps to quarantine) | Steps 3, 1 |
| 5 | green tree with all mutants undone | Step 4 |
| 6 | staged tree, words.py, message | Steps 5, 1 |
| 7 | commit, origin/main, hosted3.py | Steps 6, 1 |

## WHAT TUESDAY DECIDES AT THE STAMP
- **S8:** place `<src>/heavy.py` (runner v3 `df9add82...`; the copy at `s356/d2404/seat-tools/heavy.py` hashes to it). The drafter did NOT copy heavy.py.
- **S2:**
  - re-read main; if PR 117 has landed, the blobs of the 4 Teams files must still equal the kit's, and the hosted numbers change;
  - say whether the attempt-2 numbers of a8a07d6a are taken, or whether a fresh read is needed.
- **S3:** X174, X175 and PR 117's seat are allowed beside this one. No OXPd2 pane was live at 04:21 (`tmux`, 0).
- **S4:** answer Q1 (F1's shape) and Q2 (the C1 mutant), plus Q3 to Q6.
- Lane C riding in A: default no (NOT DECIDED 2 in the kit).
- Spot-measure five sidecar lines and re-run `stamp_check.py`.

## OUTSIDE-THE-FENCES DISCLOSURE
- I made one scratch git repo (`d2412A/rig`) with a repo-LOCAL identity (`drafter rig`, `rig@invalid.example`). It has no remote and is not a project repo.
- One file was moved to `d2412A/_quarantine/`: a first mutants JSON whose escapes a shell heredoc had eaten. It was rebuilt with a quoted heredoc; nothing was deleted.
- Two hook refusals and advisories occurred:
  - an unquoted `=====` separator was refused, then re-run with `----`;
  - grep-case and grep-cut advisories were noted, with no absence claimed from a cut view.
- Downloads and GitHub reads, all by `gh api -X GET`: the tarball and tree of a8a07d6a, pulls 111, 112, 113 and 117 with their file lists, the compare, and `matching-refs`.
- Read-only reads in the project:
  - `CLAUDE.md` lines 7 and 82;
  - `BACKLOG.md` items 214, 215 and 257;
  - the `.tools/` listing, X168's `rows_teams.json` and X168's STATUS (grep);
  - `.tools/heavy-slots` (`od -c`).
- I read the B2397 gate files, kit X172 (stamped and pre-stamp), its report and ANSWER-1, the X168 kit (grep) and X169's headings.
- No dotnet build or test was run, no lock was taken, and nothing was written to the OXPd project. Nothing was read from `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` (beyond `GH_CONFIG_DIR`). No mail was sent and nothing was published. Lanes B and C's files were not touched.
