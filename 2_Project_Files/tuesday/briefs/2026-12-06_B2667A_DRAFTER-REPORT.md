STARTABLE: YES — kit X283 (sweep B2657's lane SRVSP) serves the SharePoint scan from the host, builds owed 345's two cell rows and closes owed 346. All three were re-read as open at BASE 1dd593c6. Seven paths (6 M, 1 A); decisions, labels and 13 mutants frozen, the C# the seat's (kit X266's form); nothing compiled by the drafter. No change is needed in either STOP folder.

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2667A_SEAT-X283_oxpd2-sharepoint-scan-345-346.md`, 84988 bytes, 259 lines. Sidecar `.measured`: `stamp_check.py` printed `182 claims, 182 measured, 0 not measured`, rc 0 (its `--selftest` printed `selftest: OK`). 9 stamp slots left as four underscores; last line `READ-WHOLE-BY-TUESDAY: ____`.
**Seat tools:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s431/d2667a/seat-tools/` (6 files copied with `cp -n` from kit X279's; each sha256 equal to X279's THE TOOLS; `heavy.py` `df9add82...` = X279's S8).
**Prototype:** none of the C# (kit X266's form: the seat writes the code). Scratch prototype of D6's two opening edits only: `git diff --no-index --stat` printed `2 files changed, 2 insertions(+), 2 deletions(-)`. Every test number is PREDICTED.

## Differences from the sweep and the commission, where my read at source wins (these come first)
1. **Form: kit X266's "you write it to THE DECISIONS", not X279's frozen lines.** X279 froze 154 added lines; this L lane adds two routes, a receiver branch, a session kind and 34 cells. Freezing that uncompiled would stack an untestable text. Names, routes, statuses, orders, labels and mutant rows are frozen.
2. **345's two catch arms cannot be reached from the create** (DERIVED, D7, Q-S6 STOP-class). `GraphClient.CurrentTokenAsync` (`GraphClient.cs:536`, catch at `:547`-`:549`) turns ANY token-source exception into `GraphCallException` `Unauthorized`, `EntraException` of `SessionGraphTokens.cs:82` included. `MailComposer.CreateDraftAsync` throws only `ArgumentNullException` for null args, which the route never passes. So:
   - the item's "mutant that drops it from the catch" is an equivalent mutant;
   - MC08 proves the catch with the failures as they arrive: two rows, both 503 `TryLater`;
   - mutant `mCreateCatchNarrowed` (filter loses `GraphCallException`) pins that both rows go through that catch. It edits `MailflowRoutes.cs`, which the commit leaves unchanged.
3. **The list id is held with each column ref, not the library ref** (D2, Q-S8). The sweep says "held with the library". But `LibrariesAsync` re-adds the library ref on every listing, which would drop it. The library ref keeps the module's `LibraryEntry` (its constructor is `internal`, `LibraryEntry.cs:6`; `FindLibraryListAsync` needs one).
4. **The column-write failure outcome is not decided by any source** (Q-S2 STOP-class). Read for it: A8 rows 52, 53 and 57 (`:154`, `:155`, `:159`), 02 `:100`, `:203`, `:551`, and a program over CLARIFICATIONS (13 lines in 11 C-entries, none rules it). Default: 502 as the Teams receiver does for a stored file whose post failed; the file stays.
5. **The source has no column cap; the page caps at 10** (`LibraryScanPage.cs:13`, OXA's file). Default: offer the first 10 (Q-S3 STOP-class). Changing the page is the STOP rule's split.
6. **Compact: no columns and no Graph read** (A8 row 53; 02 `:100`; 02 `:604` maps the 4.3-inch class to Compact).
7. **AppGraph is in an SRVT file** (`ST/PanelAppRouteCellTests.cs:721`, outside this lane). The new cell file wraps it with its own `LibraryGraph` handler: lists, columns, the fields PATCH, the session body, and an eTag on the final piece (the landed FakeGraph has none, `PanelFakes.cs:278`). So no SRVT file and no `PanelFakes.cs` change.
8. **Main moved since the sweep:** PRs 196 and 197 (`compare` ahead 2, behind 0, 10 files, none of SRVSP's 29). Hosted totals 5099 -> 5107; unit and floor 161 -> 162 (`ci.yml:253` `FLOOR=162`). Every SRVSP MEASURED line re-reads unmoved: `ServerHost.cs:210`-`:211`, `ScanRoutes.cs:592`, `MailflowRoutes.cs:260`, `TeamsRoutes.cs:16`, 02 `:551` and `:100`.
9. **Pull request 198 is open** (X282, READY at 94985c93): 5 README paths, disjoint.

## BLUF
- **Host:**
  - `SharePointRoutes.ScanPageAsync` (GET `/panel/sharepoint/scan`): handles as `FolderAsync`. At Standard and Large, ONE lists read and ONE columns read, first 10 columns offered. At Compact, none.
  - `ScanAsync` (POST): the Teams POST's order. `col-` fields are refused at Compact; value rules by kind. Every refusal makes no Graph request. Then `StartScanAsync`, 303 to the folder page.
  - `ScanTarget.SharePoint`. The receiver uploads with conflict `fail`, then ONE `SetColumnValuesAsync` per file when values were given. Any failure gives 502.
- **346:** both openings become "Every read route answers". The SharePoint summary gains a scan paragraph.
- **Cells:** SP01 to SP08 (32 cases) and MC08 (2): +34. Hosted total 5107 -> 5141; rules 1128 -> 1129 (PREDICTED).
- **Gate:** one G1 gate, Opus C2. Window: READY at Step 0 + 360. One heavy slot.

## Facts re-measured (instrument; control)
- **BASE:** `git ls-remote origin refs/heads/main` at 00:33:52 printed `1dd593c6d1433a33b0697ff83f8b49443ce87876`. All 7 check-runs completed success. Open PRs: 1 (198). `matching-refs/heads/b2667a` 0 (control `heads/b26` 24). `private` and `push` both true.
- **Push run 47517874193 of BASE** (job logs, colour stripped):
  - linux and windows `total: 5107`, skipped 4 / 21, failed 0;
  - guards 48 / 49 (46 / 47 for edition oxpd1);
  - `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1128 files)`.
- **Tarball of BASE:** 1128 files = tree GET's 1128 blobs (`truncated false`); key paths 0.
- **Partition** (`disjoint2667a.py`):
  - SRVSP row re-derived: 29;
  - the kit's 6 M in the row, and the A path absent and inside the glob;
  - against SRVT 7, SRVR 15 and X282 5: overlapping 0 each;
  - 4 controls True.
- **Census at BASE** (`census.py`, `labels.py`): Server.Tests 37 files; Fact 116, Theory 104, InlineData 463, MemberData 1, column-1 0; labels 220. New labels: `Task SP`+2 digits 0 (control TS 7); `Task MC08_` 0 (control MC07 1).
- **Records:** BACKLOG copy sha `5cbe02f2` = live. 344 `[x]` `:2674`, 345 `[ ]` `:2682`, 346 `[ ]` `:2689`. 345's `Entra` 0 lines in the cell file (control `create403` 3).
- **Machine:** `heavy-slots` `2\n` (od -c, 00:33). Lock names in `.tools` 0 (control 1). `.tools` `x283|b2667` 0 (control `x28` 3). Briefs 0 (control `x28` 7). `words.py --control` printed `CONTROL FIRED: 13 of 13`.

## D-decisions (Tuesday's defaults, in the kit)
- **D1:** the slice.
- **D2:** LibraryEntry with the library ref; a new `Column` kind with the list id.
- **D3:** the page.
- **D4:** the POST and the value rules.
- **D5:** the target and the receiver.
- **D6:** 346 and the summaries.
- **D7:** 345.
- **D8:** no new route switches SharePoint off.
- **D9:** how MC08 is built inside its file.

## Q-questions for Tuesday (default first)
- **Q-S1 (STOP):** the slice as D1.
- **Q-S2 (STOP):** column-write failure gives 502 and the file stays.
- **Q-S3 (STOP):** first 10 columns.
- Q-S4: Compact gets no columns, and a `col-` field there gives 400.
- Q-S5: value rules.
  - An empty field writes nothing.
  - An unchecked box writes nothing.
  - A number must match `^-?[0-9]{1,15}(\.[0-9]{1,15})?\z`.
  - A date is written as 00:00 UTC.
- **Q-S6 (STOP):** 345 is closed by cells only, with the equivalent mutant recorded.
- Q-S7: plain upload; a name already taken gives 502.
- Q-S8: list id held per column.
- Q-S9: one G1 gate.
- Q-S10: names and window.
- Q-S11: 13 mutants.

**Q count: 11, of which 4 are STOP-class (Q-S1, Q-S2, Q-S3, Q-S6).**

## Chain inputs
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, S1-S8 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S8; GitHub |
| 2 | files at BASE | Step 1 clone |
| 3 | the reading | Step 2 |
| 4 | tree with files; `mutants_x283.json` written in Step 4 before `--list`; empty `keep-compile` | Steps 3, 1 |
| 5 | compiled tree, rows undone; `keep` made in Step 5 | Step 4 |
| 6 | green tree after mutants | Step 5 |
| 7 | staged tree; `checks_x283.py` and message written before 7; `words.py` | Steps 6, 1 |
| 8 | commit, `origin/main`, `hosted3.py`, S2 | Steps 7, 1; stamp |

## UNMEASURED / NEVER RUN
- **Nothing was compiled or run.** That covers the C#, every cell, every mutant, `checks_x283.py`, and the analyzer outcome under `TreatWarningsAsErrors`.
- **Not run by me:** `--list` on the json, `clone.py`, `hosted3.py`, `heavy.py`, `mutants_c3.py`.
- **Not proven:** whether a broker sign-in with a token holding a space, and the armed ArgumentException wrapper, reach the create as D9 derives. The kit makes either failing a STOP.
- **Not measured:** how Graph really answers lists, columns, the conflict session and the fields PATCH, including how it matches a list by name.
- **Not measured:** the date's time zone in a tenant, and the device's real form POST.
- **Not measured:** the Server.Tests local Total at BASE. 598 is RELAYED from X279's after-group run.
- **Not read:** cards. The lane needs none.

## Outside-the-fences disclosure
- **One `cd` typed:** in one Bash call I wrote `(cd /dev/null 2>/dev/null; true)` inside a subshell, the same slip B2659C's drafter disclosed. It ran no command in any folder and wrote nothing. This breaks the "never type `cd`" fence in letter.
- **Writes:** only the kit, its `.measured`, this report, and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s431/d2667a/`:
  - `src/`, `tar/`, `hosted/`;
  - the BACKLOG, 02 and CLARIFICATIONS copies;
  - `tools/`, `seat-tools/`, `proto/`;
  - `facts.txt`, `disjoint.txt`, `lane_paths.txt`, `tree.txt`, `claims.txt`, `stamp_check.out`, `sidecar.new`, `files_base.txt`, `appgraph.txt`.
- **Reads:**
  - GitHub by `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`;
  - in `<repo>`, `git ls-remote` only;
  - `<project>` `CLAUDE.md`, `BACKLOG.md`, `CLARIFICATIONS.md`, Design 02, A8, `.tools` listing and `heavy-slots`, the X279 and X282 STATUS files, and the Briefs listing.
- **Not done:** no `Source_Documents/`, no `/tmp`, no `decision_queue.sh` verb, no Jira, Azure, mail, board or device. No build, test or lock.

LAST READ: Sun  6 Dec 2026 00:51:03 AEDT
