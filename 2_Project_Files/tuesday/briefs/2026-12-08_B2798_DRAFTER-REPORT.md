STARTABLE: YES (after the Stamp; G1; Tuesday adds the launch line; part 1 of lane OXL only)

# B2798 drafter report: OXPd lane OXL part 1, seat X345

**BLUF.** The kit is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2798_SEAT-X345_oxpd2-oxl-lab-undo-owed-152-376.md`, 10231 B. Its sidecar `.measured` has 14 of 14 lines, and `stamp_check.py` exits 0.

- **Seat.** X345 is free: `ls Briefs | grep -i -c x345` printed 0 (control `x344`: 3).
- **BASE.** Main is `2272b752cac80e457a17ca5ad68d62d2b12530fe`, read by GET at 06:39, 06:45 and 06:47. It is PR 235's squash.
- **PRs 236 and 237.** Neither has landed; both were open at 06:39.
- **The change.**
  - One product change, `LabFiles.cs`. It is frozen as `<aft>`, sha256 `850b1ad3...`.
  - Two new test cells: U09 (4 rows) and L02 (6 rows).
  - One README.
- **Gate.** G1.
- **Run.** Nothing was built, compiled or run.

## Items: state and evidence (BACKLOG.md read on disk; Lab code read in the 2272b752 tarball)
| item | state | evidence | in kit |
|---|---|---|---|
| 152 code half | OPEN | `LabFiles.cs:456-460`: when `File.Exists` is false the folder is skipped (`continue`), after its listing succeeded at `:446-448`. The README half landed in PR 207 (`README.md:346-349`). | YES |
| 376 | OPEN | No cell holds a folder with read but not search permission. U06 (`Oxpd1WriteTests.cs:542-590`) sets `UnixFileMode.None` only (grep 1). | YES (U09 + README) |
| 155 lab half | PARTLY | Both of the item's own proposals have landed: the README clause (PR 172) and the client's mark (PR 225, `Oxpd1Soap.cs:42`). The Lab reads no mark: `removed:children` in `src/Datasec.Suite.Lab` printed 0 (control Adapters: 2). **Refusing on the mark is unsafe:** `common.xsd` NetworkCredentials holds `userName`, `password` and `domain`, and `Oxpd1Writer.cs:948` writes `networkCredentials` into the product's own agent record. So every register beside such an agent would be refused (DERIVED). | Wording only (Q1) |
| 313 lab half | OPEN | `Oxpd1Command.cs:694-697`. The literal `only a button write takes a --button- option` appears in 0 test files (control: the unregister literal, 1). The server half landed in PR 190. | YES (L02) |
| 267/292 (R07) | PARTLY | The guard half is DONE: `ProbeTests.cs:13` is 120 s (PR 172). R07's wait on the stub's own signal is OPEN; it needs a clock seam in `PrintCommand` (a product change and a design). The W11 half is Server, so it is out of this lane. | NO: **next part** |
| OXPD2-95 | DONE in code; records open | Read by GET (status Backlog, updated 12-05). "Done when: the cell stays within its guard in a loaded whole-solution run, or its load form is recorded as known." PR 172 raised the guard to 120 s (its own 12-05 comment; `ProbeTests.cs:13` at BASE). No code is owed. **Dropped:** it is a records or observation call. | NO |

No item needs the M577, Azure, a deploy or a new word from Kam. The 155 behaviour choice (Q1) is Tuesday's.

**Next part (OXL part 2):** the R07 clock seam in `src/Datasec.Suite.Lab/Commands/Print/PrintCommand.cs`, with `PrintTests.R07` and `PrintStub.cs` to match. It is M, G1, and needs a design Q. If Q1 = b, the 155 refusal also goes here.

## Lock and slot
- **Slot.** One OXPd heavy slot through `heavy.py` (a byte copy of X344's, `df9add82...`).
- **Measured at 06:41.** `heavy-slots` read `2\n` by `od -c`. `ls .tools | grep -c ^wave1-heavy` printed 0, so no slot was held at that read.
- **Lanes beside it.** X343 and X344 are READY, with PRs 237 and 236 open.

## Overlap with PRs 236 and 237 (`s482/d2798/disjoint2798.py`, output `disjoint2798.out`)
- **X345's rows.** 4 rows, all present at BASE (tree GET: 1165 blobs, `truncated: false`).
- **Overlap.** PR 236 (5 files: Graph, SharePoint, Onboarding) and PR 237 (3 UP files): 0 shared in both directions, and 0 files of either PR are inside the Lab prefixes.
- **Controls.**
  - Planting an owned row into the 236 list: 1, FIRED.
  - Planting `PrintTests.cs` into the 237 list: 1, FIRED.
  - The lookalike prefix `Lab.TestsX/`: 0, as designed.

## X332's S4, quoted (`2026-12-08_B2758B_SEAT-X332_oxpd2-m577-phone-signin-window.md` line 79)
"ALLOWED beside: a pane named Datasec/OXPd2-X<n> or Datasec/OXPd2-R<n> that Tuesday launches after this stamp as a build or records seat; Tuesday launches no seat that runs azbridge, touches the M577 or deploys the server before WEND. Any other pane holding OXPd2 is a REFUSE."

`Datasec/OXPd2-X345` matches the pattern. The kit runs no azbridge, no printer and no deploy; the Lab cells use local stubs. It is allowed.

`tmux list-panes -a` at drafting showed `%0` Tuesday and two unnamed panes.

## Read list
- `s482/d2798/readbytes2798.py` gives **67275 B** at BASE. Control: CLAUDE.md whole = 12166, the same as `wc -c`.
- With the kit it is about 77 KB, under 250 KB, so ranges are named.

## Hosted numbers (GET; check-runs of 2272b752: 7, all success)
- **Tests.** Linux total 5754, skipped 4; Windows total 5754, skipped 21.
- **Guards.** 48/46 (oxpd1) on Linux and 49/47 on Windows.
- **Rules.** `RULES: clean (1165 files)`, `ran 162, floor 162`.
- **Kit total.** `--total 5764` = 5754 + 10 (DERIVED).

## Status line
`status_watch.sh:56` holds `"READY B"[0-9]*`. A bash `case` on `READY B2798-X345: <sha40>` matched; the control `READY: x` did not match that pattern.

## Questions (each with a default)
- **Q1 (155):** (a) README wording that the lab does not refuse on the mark, and why (default); (b) refuse on the mark, a G1 behaviour change that refuses every register beside a credentialed agent.
- **Q2 (U09 on Windows):** (a) return early, as U06 does.
- **Q3 (size):** accept 10231 B. To fit, I cut the context band to one line.
- **Q4 (155 close):** both of the item's own proposals have landed, so whether a records pass ticks 155 after this lands is Tuesday's reading.

## Chain inputs
| step | needs | from |
|---|---|---|
| 1 | `<src>`, origin, S2 | BASE |
| 2 | clone, T0 | Step 1 |
| 3 | `<aft>`, the json | `<aft>`, `<src>` |
| 4 | the green tree, json copy, `keep` | Steps 3, 4 |
| 5 | 4 AFTER hashes | Step 3 |
| 6 | the staged set, the message | Step 5, `<src>` |
| 7 | the commit, `hosted3.py` | Steps 5-6, `<src>` |

## Tools (`<src>` = `s482/d2798/kit-tools`; sha256 in `s482/d2798/tools_sha256.txt`)
- **Byte copies** (`cmp` equal) of X344's `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py` and `words.py`.
- **New:**
  - `owned_x345.txt` (`ea204a42...`)
  - `mutants_x345_frozen.json` (`c12fccff...`): `--list` printed `LIST: 3 mutants, 1 suites, 3 cells`.
  - `commit-message-x345.txt` (`09669df2...`): `WORDS: clean`; control `13 of 13`.
- **Mutant OLD texts.** The mNotEntered and mFolderTerm OLD text occurs once in `<aft>/LabFiles.cs`. The mButtonPost OLD text occurs once in BASE `Oxpd1Command.cs`; without the `;` it occurs twice.

## UNMEASURED / never run
- No build, compile or test. U09 and L02 are specified, not written.
- The mutants' red sets and T0 + 10 are PREDICTED. The 3 refusal rows of U09 going red at BASE is PREDICTED from item 152's measure on macOS.
- That a 0400 or 0600 folder lists on Linux (hosted) was not measured.
- The `Directory.Exists` and `File.Exists` behaviour on a folder that cannot be entered was read, not run. The dangling-link row of U07 implies that `File.Exists` is true for such a link (DERIVED).
- The owned-path program and the staged-hash compare were never run on a real output.
- Not run: `hosted3.py`, gitleaks, CodeQL.
- Jira: one GET of OXPD2-95.

## Outside the fences
- **Writes.** This report, the kit, its `.measured`, and `fleet/state/s482/d2798/`: tarball, extracted `src/` (key paths excluded; 0 matched in the listing), `after/`, `kit-tools/`, job logs, programs and `_quarantine_2026-12-08/` (my own superseded drafts).
- **GitHub and Jira.** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`. Jira was read through a copy of the s439 `jira_get.py`, GET only, with the token read in-process and never printed.
- **Never done.** No `cd`, no project write, no `decision_queue.sh`, no mail.
