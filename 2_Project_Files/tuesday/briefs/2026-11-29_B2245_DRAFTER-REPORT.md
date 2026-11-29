STARTABLE: YES once Tuesday stamps S1 to S8. S2 names BASE (`e0419ca0` or a later main that touches none of the lane's three paths, with that main's own push-run numbers and guards); S4 answers Q1, Q2 and Q3 in words; S8 is runner v3 `df9add82...`.

# B2245 DRAFTER REPORT: seat X124, lane L6 round 2 of 2 (gate B2243 F1: the cancel keeps the answered job-id text)

Commission: `tuesday/briefs/2026-11-29_B2245-B2247_OXPD-L6R2-AND-RECORDS-SPLIT_COMMISSION.md`, section F only. Drafter: read-only, Opus, for Tuesday s341. First `date`: Sun 29 Nov 2026 19:07:05 AEDT; sidecar write clock 19:25:35 AEDT. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2245/`.

Outputs:
- Kit `tuesday/briefs/2026-11-29_B2245_SEAT-X124_oxpd2-l6-scan-cancel-case-r2.md`: 80701 bytes, 228 lines, 9 unfilled `____` slots (S1 to S8 and the last line). Under the commission's 120 KB cap.
- Sidecar `...r2.md.measured`: 194 claims, 194 measured, `stamp_check.py <kit>` rc 0 (`<d>/gen/stampcheck.out`); written by `<d>/fill_sidecar.py` over a fixed corpus plus 21 hand entries (`<d>/manual.json`).
- Seat tools `<d>/seat-tools/` (9 files): six byte-equal to kit X119's (`cmp`: `clone.py`, `heavy.py` = runner v3, `hosted3.py`, `mutants_c3.py`, `run_step.py`, `words.py`); NEW `checks_l6r2.py` (`ca821d45...`), `commit-message.txt` (`fc9203b7...`, 330 bytes, 3 lines, subject 272), `mutants_l6r2.json` (`12a78809...`, the five frozen rows).
- Prototype (never compiled): `<d>/proto/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` (705 lines, `291acb29...`), `<d>/proto/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` (681 lines, `00c86783...`); diffs `<d>/gen/proto-code.diff`, `<d>/gen/proto-cells.diff`.

## BLUF
1. **The fix is exactly the gate's shape.** `Oxpd1ScanCall` gets `internal string? ScanJobIdText { get; private init; }`. The public `CancelScanJob(string, Guid)` sets it to the D form, so landed callers and the lower-answer undo stay byte-equal and record-equal. A new `internal static CancelOfAnswer(string, string)` checks the text through `JobId` and keeps it. `Finish` passes `result.Answer!.Value` to `UndoOf(call, string? jobText)`, and `Body` writes `call.ScanJobIdText`. `ScanJobId` stays a `Guid`, and `WithoutIds` is unchanged.
2. **Cells:** S06 gains a `mixed` row (`5cA70000-...-00000000C010`, which the row itself checks differs from the lower and the upper form). Each answered row dry-runs its undo and asserts, ordinal, that the parsed `scanJobId` equals the answered text. That is one new case: OXPd 1.x 264 -> 265, whole solution 3186 -> 3187, rules 849, unchanged, because both files are modified and none added. No landed assertion is removed; check 14 enforces this.
3. **A red-first run is added (Step 3a):** with the cells written but the code not yet, PREDICTED `Failed: 2` (S06 `upper` and `mixed`). This is F1 shown by a cell before the fix.
4. **Five frozen mutants:** `mCancelBodyLower`, `mUndoTextLower` and `mJobTextFromId` each put the lower D form back on a different path (S06 red). `mUndoOtherJob` is re-anchored (S03, S06, S13). `mPublicTextGone` guards the public factory (S01, by an empty `scanJobId` that the schema refuses). X119's other 13 rows sit on unchanged lines (13 of 14 OLD texts are found once in the prototype). Q4 defaults to not re-running them.
5. **Gate B2243 I2 / gate B2230 F1 stays out** (Q1, STOP-CLASS). The cut exists three times in `Oxpd1Client.cs` (`:270`, `:300`, `:337`), and the gate's fix shape needs the client's judges to know each caller's ids. That means a third owned path and changes to every caller's signature and cells: not small.

## Facts re-measured (instrument, control)
- **Origin** (`gh api -X GET`, 19:07:50 and 19:16:50, `<d>/gen/origin.out`):
  - main `e0419ca0a8fbab3152d61b56710c32c948ab2896`, tree `11d2d5cb...`, one parent `b893a4cc`, PR 81 (head `7891ee59`).
  - Open PRs 0; open code-scanning alerts 0; `matching-refs/heads/b2245` 0; the `b2235` branch still has 1 row.
  - PRs 70 to 81 are listed with their merge and head shas.
- **Path history** (`<d>/gen/basetest.out`):
  - `commits?path=` at e0419ca0: module and tests `e0419ca0 1707f14f e078e6f6`; contracts `e1802e24` newest.
  - Both owned files have exactly one commit, `e0419ca0`.
  - Blob ids: `Oxpd1Scan.cs` `c80d17a2...`, `ScanTests.cs` `4b8b0bf3...` (by `contents` and by `ls-tree` of the scratch tree).
- **The tree:** tarball by sha, indexed in `<d>/sim`. `write-tree` gives `11d2d5cb...`, equal to main's tree; 849 files.
- **Main's push run** (`hosted3.py --wait`): `HOSTED e0419ca0...: PASS` at 3186 / 849 / 4 / 21 / 117 / guards 30 / 31.
  - Control `--total 3187` gives FAIL 4, rc 1.
  - Tuesday's own reader (`fleet/state/s341/maine041/hosted.out`) ended PASS too. It was still waiting on windows when I started; its last line is PASS rc=0.
- **Anchors** (`<d>/gen/anchors.out`): every BASE and prototype `file:line` in the kit is printed by program, and `common.xsd:844` and `:850` are quoted from source.
- **xmllint, `scan.xsd`** (`<d>/xsd/results.out`): a cancel body with the id lower, upper or mixed `validates`; in braces or empty it `fails to validate`.
- **Machine at 19:16:54:**
  - dotnet 10.0.404, gitleaks 8.30.1, load `3.40 3.26 5.24`, 821 GiB free.
  - `heavy-slots` 2, no lock folders, `<lane>` absent.
  - Panes: `tuesday`, `Datasec/OXPd2-X122`, `Datasec/OXPd2-X123`, plus unnamed panes.
  - X124 appears in 0 Briefs names (control: X119 in 2).
- **Partition from both sides** (`grep -n` over the stamped X122 / X123 kits, 19:18): each names the two files only as X119's ("none of" its own). Each allows `Datasec/OXPd2-X124` beside it (X122 line 317, X123 line 312).
- **Project sources:** the sha256 of CLAUDE.md, BACKLOG.md and CLARIFICATIONS.md equal X119's recorded values; C-92 is still the last heading.

## Checks run on my prototype (each STOP-severity check: PASS with its control FIRED)
- **`checks_l6r2.py`:**
  - BASE's index: `CHECKS: 9 of 14 PASS`, all 14 controls FIRED.
  - Staged prototype: `CHECKS: 14 of 14 PASS`.
  - Planted bad tree (the Body line reverted, one `Assert.Single` removed): `CHECKS: 12 of 14 PASS` (checks 13 and 14 FAIL). Restored and `cmp` equal.
- **`mutants_c3.py`:** `--list` gives `LIST: 5 mutants, 1 suites, 13 cells` rc 0; a bad row gives `LIST REFUSED: rows mBad` rc 1. `apply`/`undo` of all 5 over the prototype gives `equal True` five times, and the file is byte-equal after.
- **`words.py`:** `--control` gives `CONTROL FIRED: 13 of 13`. Over the message, the added lines and the two prototype files: `WORDS: clean (4 files)`. B2xxx count 0 and 0.
- **`repo_rules.py`** (no `--source-documents`; no supplied-source folder beside the scratch tree): `RULES: clean (849 files)`. **`build/tests`:** `Ran 117 tests` OK.
- **gitleaks:** control rc 1 (moved to `<d>/_quarantine/gl-control`). The two prototype files, the message, the rows, `mutants_c3.py` and `checks_l6r2.py` under neutral names: rc 0.
- **NEVER RUN** (the kit marks each): any compile, the red-first run, the pin run, `mutants_c3.py run`, `checks_l6r2.py` over compiled code. All five mutants' red cells and every total are PREDICTED.

## D-decisions (each Tuesday's as coordinator; each a Q)
- **D1:** keep the text, never refuse the case.
- **D2:** the text is internal with a private init, so there is no public surface change.
- **D3:** one checking factory (`CancelOfAnswer`), so the text and the Guid cannot disagree.
- **D4:** `ScanJobId` stays a `Guid`; `WithoutIds` is unchanged.
- **D5:** S06 asserts the parsed body element, ordinal, through the public dry run.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS): gate B2243 I2 / B2230 F1.** Default a: out of this lane, owed to `Oxpd1Client.cs`. b: fold it in (3 owned paths, every caller re-celled).
- **Q2 (STOP-CLASS): the fix form.** Default a: keep the answered text. b: refuse non-lower answers, which the commission refuses.
- **Q3 (STOP-CLASS): where the text lives.** Default a: internal `ScanJobIdText` and `CancelOfAnswer`. b: a public string. c: an `internal init` set from outside, with no consistency check.
- **Q4:** the other 13 X119 rows. Default: not re-run. Alternative: run all 18, about 26 more heavy jobs.
- **Q5:** a cell for the public cancel's text. Default: none beyond S01 plus `mPublicTextGone`. Alternative: an S02 assertion.
- **Q6:** one G1 gate, round 2 of 2 of L6; Opus; READY at Step 0 + 240, push by + 210; pane `Datasec/OXPd2-X124`; about 25 heavy jobs.
- **Q7:** the names `b2245-x124`, `b2245/x124-oxpd1-cancel-case`.
- **Q8:** BASE = S2.

## Chain inputs (the kit's table)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; Stamp S2, S3, S4, S8 | Tuesday's stamp |
| 1 | `<src>` (9 files); `<repo>`'s local values; origin; BASE's push run | the drafter's scratch; `<repo>`; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | THE CELLS (a), THE CODE (b); restored and built clone | the kit; Step 1 |
| 4 | the pinned tree; `mutants_c3.py`; the frozen rows file | Step 3; Step 1 (copied from `<src>`) |
| 5 | the green tree | Step 4 |
| 6 | the staged tree; the tools | Steps 5 and 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; the fetch; Step 1 |

## UNMEASURED
- Whether the prototype compiles under `TreatWarningsAsErrors`. Points to watch:
  - `with` inside the record's own static factory.
  - `JobId(text)!.Value` in `mUndoTextLower`'s NEW text.
  - `d.Select((c, i) => ...)` in S06.
- That `XmlWriter.WriteElementString` writes an empty element for a null value (`mPublicTextGone`'s S01 red rests on it; derived from .NET's documented behaviour).
- Every PREDICTED total and red set.
- Whether an M577 ever answers a job id in upper or mixed case.

## For Tuesday's stamp
- **S2:** `e0419ca0`, 3186 / 849 / 4 / 21 / 30 / 31. If X122 or X123 lands first, use that main's own push-run numbers; the BASE test and the moved-main rule cover it.
- **S3:** X122 (%707) and X123 (%710) are live and allowed beside (other folders). Their kits name X124 as allowed beside them.
- **S4:** Q1 "a", Q2 "a", Q3 "a", in words.
- **S8:** `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`.
- **Size:** 80.7 KB.

## Outside-the-fences disclosure
- **No writes outside my files:** nothing in the OXPd project folder, GitHub, Jira, Azure, cards or mail. No lock or slot taken, no dotnet build or test job. Never `cd`; nothing deleted.
- **One `dotnet --version` call** (19:10 and again 19:16, inside the machine read): `'<project>/.tools/dotnet/dotnet' --version`. This is a version print, not a build, but it invokes the project's binary.
- **Project reads (read-only):**
  - `CLAUDE.md` lines 7, 25, 55, 56, 61, 82 and 83; the sha256 of `CLAUDE.md`, `BACKLOG.md` and `CLARIFICATIONS.md`, and a heading grep of `CLARIFICATIONS.md`.
  - `.tools/heavy-slots`; listings of `.tools/` and `Briefs/`.
  - `grep` of `[FAIL]` lines in `.tools/b2235-x119/logs/mt-mJobIdAnyText.log` (X119's own log, to copy xunit's real red-line form); the sha256 of `.tools/b2235-x119/gate/mutants_l6.json`.
  - `tmux list-panes`.
- **Scratch git:** `git init`/`add`/`commit` ran only in `<d>/sim`, with a scratch-only identity by `-c` there. `mutants_c3.py apply/undo` ran there too.
- **`sed -i`:** used on my own scratch files only (`fill_sidecar.py`, `manual.json`, a label in `basetest.out`).
- **gh api:** `-X GET` only, under the project `GH_CONFIG_DIR` (tarball, commits, contents, pulls, refs, code-scanning, and the push-run check runs and logs through `hosted3.py`).
- **Not read:** `Source_Documents/`, key folders (the tarball has no `*.key`/`*.pem`/`*.pfx`; the one folder named like `certificatemanagement` is HP's schema service, and its contents were not opened), `4_Credentials/` (except as `GH_CONFIG_DIR`), the NAS library, `fleet/briefs_staged/`, the ledgers, any non-Datasec project. No `decision_queue.sh` call.
