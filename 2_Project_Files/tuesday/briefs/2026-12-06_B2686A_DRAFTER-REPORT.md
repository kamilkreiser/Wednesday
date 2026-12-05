STARTABLE: YES, after Tuesday answers Q-H1 (the split), Q-H2 (the unwired job source) and Q-H3 (spend before release) in words at S4. Kit B2686A (seat X291, lane OXHR2) is PART A of a SPLIT: the Universal Print pick page and its release served by the host over a job source that is not wired (303's host half), plus 361, 369 and 372. Twelve paths (9 M, 3 A), 17 frozen text edits, the C# the seat's to frozen decisions, 29 cases, 7 product mutants, Opus C2, one G1 gate, one heavy slot.
SPLIT: YES, stated first. PART A = this kit. PART B (not drafted) = U3/U4 and their POST (314), H5, 367's sweep, the common and option pages (324), the other States.
MAIN: cdd365488c9830c0f87d676967a0e047b38e6d12, 7 of 7 check-runs `completed success` (GET 06:16:01 and 06:32:12); open PRs 0.
READ LIST: about 187 KB (the kit 59992 B + 106539 B of items 2 to 8 by `readlist.txt` + 21066 B for the frozen texts' diff). Under the 250 KB bound. Kit 59992 B (under 60 KB). Sidecar 23500 B, 124 claims.

# Drafter report B2686A (commission B2686; Tuesday s440, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2686A_SEAT-X291_oxpd2-up-pick-and-release-host.md`, sidecar `<kit>.measured`.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s440/d2686a/` (seat tools in `seat-tools/`).
- **First `date`:** `Sun  6 Dec 2026 06:15:56 AEDT`.
- **Seat id X291 is free:** `ls briefs | /usr/bin/grep -c -i X291` printed 0; control X290 printed 3. B2686A names: 0 before writing. No target existed.

## Differences from the commission and the sweep (read at source; these come first)
1. **The lane is SPLIT (the commission's Size L clause).**
   - My measure (DERIVED): the nearest landed form, kit B2667A (lane SRVSP, 7 paths, 34 cases, seat-written C#), needed TWO resume kits (B2667B, B2667C) before pull request 200 landed.
   - OXHR2 asks for about three times that surface: six UP pages with three POSTs, seven common pages with three POSTs, the States, two sweeps and three READMEs.
   - The split line is in the kit's THE SPLIT. PART A is sized at about half of B2667A's code (2 new product files, 4 small edits, 1 cell file, 29 cases). The text edits are frozen by a tool, so the seat writes no README line.
2. **There is no job source to serve the UP pages from.**
   - The release core (`src/Datasec.Suite.UniversalPrint/Release`) decides with no network. The IPP request builder has no transport.
   - Their README says "the job list reading that fills a `HeldJob`" is later work. That module is OXU3's and a STOP for this lane.
   - So PART A adds a host-side seam `IPanelHeldJobs`. Its production registration (`NotWiredHeldJobs`, the shape of `NotWiredCallbackSink`) fails every read and release.
   - In production, the pick page answers `503` with its own list-unavailable state, and nothing is released or printed. This is Q-H2 (STOP-class).
3. **`UniversalPrintLayout.RowsPerPage` is `internal`** (`UniversalPrintLayout.cs:18`), and the Panel csproj gives no `InternalsVisibleTo` to the Server.
   - PART A therefore adds ONE public member, `HeldJobsPage.PageSize`, in the form of `BrowsePage.PageSize` (Q-H4). This adds a ninth modified path (`HeldJobsPage.cs`), which is inside the OXHR2 row.
4. **The release must not release twice** (the Panel README: "the host must still refuse a second job").
   - The session has no remove verb. PART A adds `PanelSession.TryTakeRefs`, which is all or none.
   - Handles are spent BEFORE the source is called and stay spent after a failed or unknown release. This is Q-H3 (STOP-class).
5. **`PanelRoutes.RenderAsync` writes 200 only, and `WriteAsync` is private** (`:815`, `:819`). PART A adds one internal overload carrying a status (D6), for the `503` list-unavailable page.
6. **Item 367 is not reachable in PART A:** the host makes no `JobMap`. It goes to PART B or later, and stays open.
7. **Item 303 does not close:** its i5 (layout and the Enter key on the printer) is untouched. 361, 369 and 372 are ticked.
8. **Panes changed while I drafted:**
   - At 06:20: X290 was live and held slot 1.
   - At 06:32: `Datasec/OXPd2-X292` was also live (a beside seat of commission B2687, by its name), and no lock was held.
   - The kit says X290, records seats and B2687's beside seats do not count against X291. S3 names which ones may run.
9. **`heads/b26` refs moved from 31 to 32** between 06:20 and 06:29. That is X290's branch, by inference (UNMEASURED which ref). The kit cites 32.

## BLUF
- **Frozen texts:** `texts_x291.py` makes 17 edits in 5 files: the Server README (T01-T10), the Panel README (T11-T13), the UP README (T14-T15), the States README (T16) and `JobSpool.cs` (T17).
  - `proto` printed `GROUP texts: 17 edits in 5 files, 0 new files`; a second `apply` refuses with rc 1.
  - `git apply` of `x291_texts.diff` in a fresh scratch repository gave `equal 5 of 5`; `--check` on the applied tree refuses with rc 1 (the control).
  - Added lines: 66. Non-ASCII 0, trailing spaces 0, ids 0, `b`+4 digits 0, `oxpd2` 0; each control fired. `words.py` printed `WORDS: clean (1 files)`.
- **The seat's C# (D1 to D7):**
  - `PanelHeldJobs.cs`: the seam, records, exception and `NotWiredHeldJobs`.
  - `UniversalPrintRoutes.cs`: `HeldAsync` and `ReleaseAsync`, with the order and statuses frozen.
  - `PanelSessions.cs`: the `HeldJob` kind, its factory and `TryTakeRefs`.
  - `PanelRoutes.cs`: the status overload of `RenderAsync`.
  - `HeldJobsPage.cs`: `PageSize`.
  - `ServerHost.cs`: one registration and two maps, in both editions.
- **Cells UP01 to UP11, 29 cases** (3+5+1+1+1+4+3+6+1+3+1). Labels `UP##` are 0 in Server.Tests (control: TS 7).
- **Seven mutants**, frozen by property; the seat writes the json from its code: `mNoKey`, `mNoSpend`, `mNotAllOrNone`, `mNoSlice`, `mListFailError`, `mCountsTrusted`, `mPicksOnly`.
- **Predicted hosted numbers:** 5155 -> 5184; rules 1129 -> 1132; unit and floor 162. READY at Step 0 + 300.

## Facts re-measured (instrument; control)
- **main** `cdd36548` by `commits/main` GET at 06:16:01 and 06:32:12, one parent `e00d8a19`. Check-runs 7 of 7 success. Open PRs 0. `matching-refs/heads/b2686a` 0 (control `b26` 32).
- **Tarball** 1129 files, equal to the sweep's tree count. Key-path names in the tarball listing: 0.
- **BACKLOG** sha256 `56e2747f...`: the live file equals the sweep's copy. Items 303 `:2362`, 314 `:2451`, 324 `:2530`, 361 `:2814`, 367 `:2857`, 369 `:2871` and 372 `:2892` were each read whole by `sed`.
- **OXPD2-81** was read with the project's `jq.py issue` (a GET; token in-process, never printed): Backlog, with two comments of 12-04 and 12-05.
- **Censuses over `<d>/src`:**
  - `UniversalPrintPaths` 0 files in SV (control `PanelPaths` 14 lines); `HeldJob` 0 lines in SV (control 17 in Panel).
  - `.Sweep(` 0 lines in src (control 19 in tests).
  - The print-path pattern counts 4 lines in `PanelRoutes.cs`, which is R1's control.
- **Line pointers:**
  - `PanelRoutes.cs:313`-`:318` (the form read), `:815`, `:819`.
  - `PanelSessions.cs:162`, `:163`, `:390`.
  - `ServerHost.cs:136`, `:217`.
  - `HeldJobsPage.cs:23`, `:80`, `:121`.
  - `UniversalPrintViews.cs:89`-`:92`.
  - `PanelAppRouteCellTests.cs:643`-`:647`.
  - `BrowsePage.cs:134`.
  - `Sinks.cs:18`.
  - `UniversalPrintLayout.cs:35` writes `name="job" value="` + handle, which UP01's regular expression reads.
- **Disjointness:** `disjoint2686a.py` (the sweep's tool plus this kit's 12 paths) printed:
  - `pairs 78 overlapping 0`; `28 of 28`;
  - `KIT modified in tree 9 of 9 | KIT added absent from tree 3 of 3`;
  - `KIT inside the OXHR2 row 12 of 12`;
  - `KIT vs every other set overlapping 0`;
  - 4 new controls True, plus the sweep's 6.
- **Machine:** `heavy-slots` `2\n`. `<project>/.tools` names `x291|b2686`: 0 (control 12). Briefs `x291|b2686a`: 0 (control `x290` 2).
- **Seat tools:** the six reused programs each hash equal to kit B2684A's list (`heavy.py` `df9add82`).
- **stamp_check:**
  - `--selftest` printed `selftest: OK`.
  - `stamp_check <kit>` rc 0: `124 claims, 124 measured, 0 not measured`.
  - 121 lines were filled by `tools/fill_sidecar.py`, which makes fixed-string counts over named BASE, AFTER, tool and fact files, or says why a line is not a literal (9 are the seat's own PREDICTED values or frozen names). 3 were measured by hand.

## D-decisions (Tuesday's defaults, in the kit)
- D1: the seam is `IPanelHeldJobs`, with `NotWiredHeldJobs` in production.
- D2: the `HeldJob` handle kind and `TryTakeRefs`, all or none.
- D3: `HeldJobsPage.PageSize` is public.
- D4: the two routes, with their order and statuses.
- D5: handles are spent before the release.
- D6: the `RenderAsync` status overload.
- D7: one registration and two maps.
- D8: the 17 frozen text edits.
- D9: the records lines.

## Q-questions for Tuesday (8; STOP-class: Q-H1, Q-H2, Q-H3)
- **Q-H1 (STOP), the split:** default is PART A as named. Alternatives: the common pages and States first, or no split.
- **Q-H2 (STOP), the job source:** default is an unwired seam with a `503` list-unavailable page. Alternatives: `403` NotAllowed, or no route until a real source exists.
- **Q-H3 (STOP), spend before release:** default is all or none, kept spent after a failure. Alternative: spend on success only, which risks a double release.
- Q-H4: the public `PageSize`. Q-H5: the counts check gives `503`. Q-H6: G1. Q-H7: names and window (READY at Step 0 + 300). Q-H8: records.

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S7; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | `<lane>/gate/texts_x291.py` | Step 1 copy |
| 4 | texts applied; built BASE; empty `keep-compile`; the seat writes `mutants_x291.json` here before `--list` | Steps 3, 1 |
| 5 | compiled tree | Step 4 |
| 6 | green tree; json; `keep` made here | Steps 5, 4 |
| 7 | tree after mutants | Step 6 |
| 8 | staged tree; `words.py`; message file | Steps 7, 1 |
| 9 | commit; `origin/main`; `hosted3.py`; S2 | Steps 8, 1; stamp |

## UNMEASURED / PREDICTED / NEVER RUN
- **No C# exists:** the seat writes it. Nothing was compiled, built, tested or mutated. Every count is PREDICTED, and the mutant red sets are traced by reading.
- **The seat window fit is DERIVED, not measured.** The kit keeps the 70/75 band and the handover form as a backstop.
- **RELAYED from kit B2684A FACT 5** (the same `cdd36548`): BASE's hosted numbers (5155, rules 1129, unit 162). Also relayed: dotnet 10.0.404, gitleaks 8.30.1 and `Directory.Build.props:6` `TreatWarningsAsErrors`.
- **Not read:** whether a real Universal Print job list reports a name, pages and a time for every job (the seam's record asks for them). Also not read: the panel browser's Enter-key submit (303 i5).
- **Not read:** commission B2687's kits (X292's paths). That they are disjoint rests on sweep B2685's program (DOCS, DOCSD and OXR4 against OXHR2: overlap 0).

## Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `<d>`:
  - `src/`, `after/`, `applyrepo/` (`git init` in scratch), `out/`, `tools/`, `gen/`, `seat-tools/`;
  - `facts.txt`, `readlist.txt`, `hashes.txt`, `disjoint.txt`, `tree.txt`, `oxpd2-81.txt`, `ox.tar.gz`.
  - Superseded prototypes and two superseded sidecar skeletons were moved to `<d>/_quarantine_1/`, not deleted.
- **Hooks refused three of my commands; none ran:**
  - a zsh `======` separator;
  - `git -C $A init` (a variable path; re-run with the literal scratch path);
  - an `rm -r` of my own scratch (quarantined instead).
- **`stamp_check.py --selftest`** writes its own cases under the system temp folder (`/var/folders/.../T/`). That is the tool's behaviour; I wrote nothing to `/tmp`.
- **Reads:**
  - GitHub with `gh api -X GET` under OXPd's `GH_CONFIG_DIR`.
  - Jira with one read of OXPD2-81 through the project's helper (GET).
  - BACKLOG and `CLAUDE.md` read only.
  - `tmux list-panes` three times; the `.tools` listing, `heavy-slots` and the X290 lock's `owner.txt` (read only).
- **Not done:** no `cd`, no `/tmp` write, no `decision_queue.sh`, no build, test, az, ssh or docker. No write in `<project>`.

LAST READ: Sun  6 Dec 2026 06:34:22 AEDT
