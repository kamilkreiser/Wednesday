STARTABLE: YES (part 1 only), after the stamp answers Q-X0, a STOP-class scope question.

# B2785 drafter report: kit X340, OXPd lane P3, part 1 (C1 scan options)

**BLUF.**
- Kit: `2026-12-08_B2785_SEAT-X340_oxpd2-p3-scan-options-page.md`, 10062 B, 71 lines.
- Sidecar: `.measured`. `stamp_check.py` exits 0 (5 of 5 claims, plus 17 extra `x-` lines for spot checks).
- **P3 cannot be built whole without an adapter path.** "Start the scan with them" needs the host to build changed options, but `Oxpd1ScanBasicOptions`'s constructor and `Values` are `internal` (`Oxpd1Scan.cs:333`, `:335`). The only `InternalsVisibleTo` names the adapter's tests (`Datasec.Suite.Adapters.Oxpd1.csproj:6`). B2721F line 46 says the same: "P3 adds one method".
- The sweep's "P3 owns no Adapters.Oxpd1 path" holds for the READS (`:457`, `:378`, `:375` are public), not for the send.
- By the commission's STOP rule, I split P3:
  - **Part 1 (this kit):** the draft, the device report, the options, change and reset routes, Reset and change as forms with the key, and the draft dropped at scan start and session end. The choices are not sent to the printer.
  - **Part 2 (not drafted):** the starter files and the three scan pages' Options links with their page tests. It needs an adapter lane first, after OX2, which owns `Adapters.Oxpd1/**`.

**Heavy lock.** One OXPd heavy slot, through `heavy.py`: restore, build, the Server and Panel.Common executables, 7 mutants and the chain.

**Read list.** 165065 B, under 250 KB (`s477/d2785/readbytes.py`). Every file above 20 KB is read by named range: PanelRoutes, PanelSessions, Oxpd1Scan, OptionPageTests.

**Facts re-measured (instrument, with control):**
- **Main.** `892c977a` by GET at 03:15:22, with 0 open PRs. The sweep's tarball equals main for 1157 of 1157 blobs (git hash-object against the tree from GET).
  - Control not run. A planted mismatch was not tried, so a zero-diff from a broken comparator is not excluded. The counts are 1157 blobs compared and 0 missing.
- **Partition** (`disjoint2785.py`):
  - X339 overlap is 0. The control (planting `SV/README.md`) printed 1, FIRED.
  - 14 of 14 owned rows are inside the sweep's 22.
  - 0 rows are on the STOP list. The control (planting `Oxpd1Scan.cs`) FIRED.
- **Unowned files that pin types:**
  - `CommonPageTests.cs:317` pins the exported types of `Apps.Common`. The kit tells the seat to add no public type there.
  - `OptionPageTests.cs:341` is owned.
- **Free labels.** `SQ01` is in 0 files (control `CR01`: 1 file). `O18_` gets 0 hits (control `O17_`: 1).
- **Records.** Main's CLARIFICATIONS.md and BACKLOG.md have the same sha256 as the sweep's copies: `e583e6b5`… and `ac70bf6a`….

**D-decisions (mine):**
- D1: split P3 as above.
- D2: the owned list is 14 rows (4 A, 10 M), a subset of the sweep's 22.
- D3: the change page is put inside `ScanOptionsPage.cs`, because the sweep's list has no new page file.
- D4: the original size row and the image adjustment row are left out. The original size's default is not public: `FileType` and `ColorMode` are the only public defaults, `:338` and `:341`.

**Q for Tuesday (each with a default):**
- **Q-X0 (STOP-class):** build part 1 only. (b) Wait for an adapter lane and kit P3 whole.
- Q-X1: the change page goes in `ScanOptionsPage.cs`. (b) A new file.
- Q-X2: the original size row is left out. (b) Use the first size the printer lists.
- Q-X3: no Options link in part 1, and the draft is opened only by cells. This means part 1 ships with no user-reachable page.
- Q4: the provisional set, then the public default, then no row.
- **Model note:** routing row C2 (`model-routing.md:92`) lists Sonnet first. The commission and the project's `CLAUDE.md:7` ("every agent on this project runs on the newest Opus") say Opus, so the kit says Opus, with `BRIEF_SEAT_LEVEL=opus`.

**Inputs table (each step's inputs are made by an earlier step or exist at BASE):**
- Step 0 needs the kit and the stamp.
- Step 1 needs `<src>` (exists) and the clone (made in Step 1).
- Step 2 needs the BASE build (Step 1).
- Step 3 needs the cells (Step 2).
- Step 4 needs the product text (Step 3).
- Step 5 needs Steps 3 and 4.
- Step 7 needs Steps 5 and 6.

**UNMEASURED and never run:**
- No build, compile or test was run, and no mutant was written or run. The predictions are the seat's.
- The hosted numbers are RELAYED from kit B2780 at the same BASE: 5650, 4/21, 162, 48/49.
- Not measured: whether the M577's profile read is fast enough for a person waiting at the panel, and whether a printer sends the UI context header on a form POST.
- No ports are needed, because the in-process test host uses none. No port check was run.

**Outside the fences: none.**
- Writes: the kit, the sidecar, this report and `s477/d2785/` only. An earlier sidecar was moved to `s477/d2785/_quarantine/`, not deleted.
- Reads only. `gh api -X GET` was run under OXPd's `GH_CONFIG_DIR`.
- None of these: `cd`, a key folder, Jira, mail, cards, HPSM, M577, azbridge, Azure, or the X339 pane.

LAST: Tue  8 Dec 2026 03:23:48 AEDT
