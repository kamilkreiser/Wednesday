STARTABLE: YES (kit X157, lane A: W1 scrub order + F2/F3 docs; may run beside X158 and pull request 102's seat, 0 shared paths; the stamp answers Q1 to Q6)

# B2374 lane A drafter report (read-only kit drafter, Opus, for Tuesday s353)

Commission: `tuesday/briefs/2026-12-01_B2374_OXPD-AND-NEXUSAI-NEXT-KITS_COMMISSION.md` (read whole). `tuesday/DRAFTER_RULES.md` read whole. Source: gate B2372 `VERDICT.md` (read whole). Template: kit B2358 X153 (read whole, 267 lines in two pages), its drafter report head and its `.measured`. Clocks by `date`: first `01:18:44 AEDT`; kit writing began `01:28:23`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374A/` (`<d>`).

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2374A_SEAT-X157_oxpd2-w1-scrub-order.md` (219 lines, 9 stamp slots). Sidecar `.measured`: `stamp_check.py` printed `88 claims, 88 measured, 0 not measured`, rc 0.

## BLUF
1. **BASE is no longer predicted: it landed while I drafted.** Pull request 100 squashed as `80eed6cd`, then 101 as `dc916df63fe63fe17111b114b2e898d330f799cb`, merged at 14:23:13Z (01:23 AEDT). I read `commits/main` at 01:26:15. The owned folders' 27 blobs at `dc916df6` equal the 27 at `60c9200c`: 27 of 27 path+blob, and a planted control gave 26. So the patches apply exactly as measured. S2 still re-measures it.
2. **The fix is a joined-run scrub, not longest-first.** `Oxpd1Soap.Scrub` now collects every occurrence of every value in the original text, joins the ones that overlap, and writes one placeholder per run. My probe ran program-made copies of each variant over the cell's 7 rows:
   - the list order (BASE's method) was red on 3 rows: admin-inside-agent, overlap, self-overlap;
   - the gate's longest-first was still red on 2 rows: overlap, self-overlap;
   - the frozen method was red on 0 rows.
   The commission allowed "an equivalent that provably leaves no fragment". The longest-first alternative is Q1.
3. **Frozen and partly run:**
   - the code and README are one patch (4 files, +56/-15);
   - the cells are one patch, a new `ScrubOrderTests.cs` with O01 (7 offline rows) and O02 (6 stub rows);
   - the 5 mutants are one rows file.
   - ONE build of the test project ran in scratch: `0 Warning(s)`, `0 Error(s)`.
   - O01 ran with `Total: 7, Errors: 0, Failed: 0`.
   - O02 is NEVER RUN, because its stub listener takes a system port outside 47780-47789.
4. **Red first is real, not a compile error.** With the cells patch alone at BASE, I predict `Failed: 5`: O01's 3 rows (MEASURED on the probe's copy of BASE's method) and O02's 2 `admin-inside-agent` rows (DERIVED).
   - The reverse-containment and equal-value rows are GREEN on today's code by construction. In list order the longer value goes first, or the two values are one.
   - This differs from the commission's wording ("RED on today's code"): those rows pin the `mAgentFirst` and `mNoMerge` mutants instead.
5. **F2 and F3 are closed in the doc text.** The verb "the device presents" sat on 6 lines (4 in `Oxpd1NetworkCredential.cs`, 2 in `Oxpd1Writer.cs`); after the patch it appears on 0. HP's line 693 is quoted.

## BASE-DEPENDENT FACTS THE STAMP MUST RE-MEASURE (S2)
- `main` sha40: I read `dc916df63fe63fe17111b114b2e898d330f799cb` at 01:26:15.
- The owned folders' blob list against `<d>/owned_blobs_60c9200c.txt`: 27 rows.
- BASE's hosted numbers:
  - `--rules 935` and `--unit 121 --floor 121` are MEASURED from rules job 141916614557's log.
  - `--total`, both skipped counts and both guard counts are UNMEASURED: linux and windows were `in_progress` at 01:26:36.
- The head's predictions: `--total` = BASE's + 13, and `--rules 936`.
- `ls-files | wc -l` = 935: the tree's blob count, `truncated` False.
- Line pointers in FACTS 2, all printed over `60c9200c`, whose blobs equal `dc916df6`'s:
  - `Oxpd1Soap.cs` 34 and 408;
  - `Oxpd1Client.cs` 183, 271, 295, 301, 338, 391 and 392;
  - `Oxpd1Writer.cs` 123, 179 and 577;
  - `Oxpd1NetworkCredential.cs` 6, 19, 20 and 39;
  - README 148 and 154;
  - `RecordFieldTests.cs` 223.
- Open pull requests: only 102 (`b2356/x152-n7a-panel-routes`, Server paths). `matching-refs/heads/b2374`: 0 rows.
- The sha256 of the five patched files, and `Oxpd1Client.cs` unchanged at `4dcd0302...`: `<d>/patched_sha.txt`.

## FROZEN SENTENCES AND THEIR SOURCES
- **`Request` summary (F2):** the source is gate B2372's F2 and the writer's two envelopes. The shown envelope is built with `shown: true` and holds the placeholder (I read `Oxpd1Writer.cs`, and R01 asserts it at `RecordFieldTests.cs:132`).
- **The credential summary (F3)** quotes `common.xsd:693`: "The network credentials to be used when accessing the URI ..." (`grep -n`). How a device presents it is UNMEASURED, as in the README Limits bullet already at `README.md:207`.
- **The README overlap sentence:** its source is the frozen `Scrub` code itself, and O01's 7 rows were run.
- **The Scrub summary:** its source is the code, plus the probe's measured list-order failure.
- **Banned-word scans:** `words.py` over all 198 added lines printed `WORDS: clean (1 files)`, with `CONTROL FIRED: 13 of 13`. A B-number or three-digit seat-id scan over the same lines gave 0 (`grep -c -E 'B2[0-9]{3}|X1[0-9]{2}'`).

## LANDED CELLS THAT PIN WHAT THE FROZEN CODE CHANGES (ledger s343, s346)
- **The census:** `git grep -c -i -F` over ALL of `tests/` at `60c9200c` (245 `.cs` files; control `Oxpd1Writer` 62 lines in 5 files). Each of these counted 0:
  - `ScrubOrderTests`, `inner-secret-0002`, `outer-left`, `outer-right`, `agent-only-secret-0003`, `loop-loop`, `00000000a002`;
  - `Oxpd1Soap.Scrub`, `Scrub(`;
  - `as sent or as it would be sent`, `the device presents`, `the record carries`, `SHOWN envelope`, `README.md`.
- **Name collisions, not pins:**
  - `O01_` appears in 3 other files and `O02_` in 2: OneDrive `BrowseTests`, Panel.OneDrive `OneDrivePageTests`, Sessions `SessionCellTests`. They are other classes, and mutant labels are class-qualified.
  - `synthetic-device-0002` appears at `Agents.Tests/Callbacks/CallbackFakes.cs:155`, another project's synthetic key.
- **Landed cells that run through `Scrub`, PREDICTED green:** R04, R05, K12 A1 to A18 (`ClientTests.cs:314`), and the scan and context fault rows. None has overlapping values (DERIVED by reading), and output for non-overlapping occurrences equals BASE's.

## WHAT I RAN
- `gh api -X GET` under the OXPd `GH_CONFIG_DIR`:
  - `commits/main`, the open pull requests, `pulls/100`, `pulls/101`, `pulls/100/files`;
  - the `e5322eb4...7969ce0a` and `7969ce0a...60c9200c` compares;
  - `git/trees/dc916df6?recursive=1`, the check-runs of `dc916df6`, and the rules job log.
- Two scratch clones:
  - `<d>/clone`, a local `git clone` of X153's lane clone at `<project>/.tools/b2358-x153/clone` (a read of it; nothing written there), checked out at `60c9200c` in scratch;
  - `<d>/clone2`, cloned from `<d>/clone`.
- `git apply --check`, `git apply`, and the control re-check.
- ONE `dotnet build` (the Adapters.Oxpd1 test project, Release, `CI=true`, scratch only, load1 4.41, no OXPd lock folder present).
- The test executable, filtered OFFLINE:
  - O01: `Total: 7 ... Failed: 0`;
  - the probe class: `Total: 1 ... Failed: 0`, which wrote `<d>/probe.out`.
  - A first try that combined `-method` and `-class` printed `Total: 0`. In xunit v3 those filters AND; I reran them separately.
- `mutants_c3.py --list`, then `apply` and `undo` of all 5 rows: each `undone ... equal True`.
- `gitleaks dir`: no leaks; planted control `leaks found: 1`.
- `words.py`, and `stamp_check.py --init`, fill, check.

## NOT RUN (NEVER RUN marked in the kit)
- O02 and any `StubDevice` cell (port policy).
- The whole executable and the whole solution.
- Any mutant built in place, and every mutant TEST run (`MUTANTS: 5 of 5 MATCH` is PREDICTED). The four `Oxpd1Soap.cs` mutant bodies did compile as program-made copies inside the probe. `mFaultUnscrubbed` was never compiled; it is a one-expression change.
- `hosted3.py`, because BASE's legs were still running.
- `repo_rules.py`, `release_guard.py`, `clone.py`, `run_step.py`, and the Step-6 check script.
- The seat's red-first run.

## D-DECISIONS (each a Q at the stamp)
- **D1:** the joined-run `Scrub`.
- **D2:** it lives in the one shared function, so every caller gets it.
- **D3:** the F2 summary.
- **D4:** the F3 wording on all 6 lines.
- **D5:** two README edits.
- **D6:** frozen cells (a change from kit B2358, where the seat wrote the cells from a spec).

## Q-QUESTIONS (defaults in the kit)
- **Q1:** the joined run, not longest-first.
- **Q2:** every caller, not write-only.
- **Q3:** all 6 doc lines.
- **Q4:** frozen cells.
- **Q5:** no F4 cell here.
- **Q6:** names X157 / `b2374-x157` / `b2374/x157-w1-scrub-order`, READY at Step 0 + 240.

## UNMEASURED
- BASE's hosted test total, skipped counts and guard counts.
- The test executable's `Total:` at BASE.
- O02's colours.
- Every mutant's real reds.
- Whether a landed cell outside the 15 labels goes red under `mNoMerge` (it throws on any overlap) or `mLongestFirst`. By reading, no landed value list overlaps.

## OUTSIDE THE FENCES (disclosure)
- I made one build and offline test runs in my own scratch. The commission allows "a single small build in scratch only if you say so": this is me saying so.
- I cloned from X153's lane clone, a local read of another lane's folder. I wrote nothing there, and no project checkout or repository was written.
- A probe file (`ProbeScrubMutants.cs`) sits in `<d>/clone` only. It is in no patch; its source is `<d>/probe_ScrubMutants.cs`.
- A helper file moved to `<d>/_quarantine/` (`mutants_x157.json.bodies.json`) instead of being deleted.
- I made no ref write, no push, no Jira call and no mail.
