STARTABLE: yes — kit `2026-12-05_B2613A_SEAT-X258_oxpd2-app-pages-owed-286-288-300-297.md` (79110 bytes) builds owed 286 (its three cells and the border), 288 and 300 whole and 297's PageScan part, as 24 FROZEN edits in 11 modified files; `stamp_check.py` exits 0 (133 of 133 measured).

# B2613A drafter report (lane A, seat X258, the sweep's OXA: the app pages)

Drafter: read-only, Opus. Clocks by `date`: first `04:36:23 AEDT`, last `04:59:39 AEDT` Sat 2026-12-05. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2613a/`. Read whole: the commission B2613, the commission B2605, `DRAFTER_RULES.md`, the commission B2581, sweep B2604C (head, sections 1, 2, 5 to 7), kit B2605A (stamped, whole), kit B2596 (the frozen-edit form, sections D to Stamp), ANSWER-1 to X253, the verdicts B2611 whole and B2608/B2609 findings.

## BLUF
- **BASE moved, and the kit says so.** The commission relayed `1bc553cb` (PR 180). My GET of `commits/main` at 04:51 printed **`4842d5433e2b8557192018e4b3e7e642fbcdc79d`**: pull request 178 landed at 2026-12-04T17:49:35Z. `compare 1bc553cb...4842d543` reads ahead 1 and behind 0. Its three files are `ci.yml`, `build/tests/test_oxpd1_edition.py` and `build/tests/test_release_followups.py`. It is the not-a-stop move the commission foresaw, and the kit pins BASE to `4842d543`. The only `ci.yml` line that differs is `FLOOR=154` -> `FLOOR=159` (`:253`). The push run of `4842d543` was in progress at 04:51, so **S2 must print its hosted numbers**. PREDICTED: total 4941, rules 1122, unit and floor 159.
- **The lane changes cells, comments, one README and one unused text key. It changes no rendered byte.**
  - The `tests` group has 19 edits in 8 files; the `product` group has 5 edits in 3 files. Each OLD text was found once (`edits_x258.py proto`).
  - The expected diff has 44 added and 42 removed lines.
  - Every executable's total is +0, the hosted total is +0 and the rules count is +0.
- **The proofs:**
  - Red first for SP11 only: after the tests group alone it reads 16 texts against an expected 15.
  - Four ESCAPE PAIRS, in kit B2596's census-escape form. Each frozen mutant applied at BASE leaves its suite green, PREDICTED. After both groups, each turns exactly ONE cell red.
  - **Per the commission's B2611 lesson, every mutant's red set is predicted EXACTLY.** The kit lists every cell of the suite that reaches the mutated code and says why each stays green.
- **Gate: G2 by default (Q-A6).**

## Items, re-measured at BASE (MEASURED over the `1bc553cb` tarball; the 11 lane files are identical at `4842d543`)
| Item | State | Read |
|---|---|---|
| 286 MF05, MN01, MN04 | OPEN, in kit | `MailflowPageTests.cs:95` pins the text and the Inbox link separately. `MailflowFollowUpTests.cs:14` pins only the cut names. `:59` pins up to the footer only. |
| 286 border | OPEN, in kit | `Mailflow/README.md:41`-`:43` and `MailListPage.cs:13`-`:15` say "row heights" and give no arithmetic or border. The README held no numbers even at the landing `d398ed1a` (GET raw). |
| 286 unreachable arm | NOT in kit (Q-A5) | `MailListPage.cs:24`. The item's own owed list does not name it. |
| 287 | NOT in kit (Q-A2) | Half 1: `.p-l .lst` (`PanelStyle.cs:203`), written by `BrowsePage.cs:168`. The module README `:77`-`:80` (root, OXK's) says the split is drawn "as the Large pages of the v2 screens draw it, with or without a pane". Half 2: the host routes and fakes (OXPD2-92), which are excluded as custody. |
| 288 | OPEN, in kit | TM08 `:136` and SP10 `:209` read `RowsPerPage(PanelProfile.Standard)`. TM06 `:112` and SP09 `:192` have stale names. `FindSite` appears on 2 lines, both its own definition. Its "mutant ran on bytes one line off" note is history. |
| 297 PageScan part | OPEN, in kit | The four app copies (sha `ce6f7923…`) say "ahead … by one tag, div". The Panel copy differs only in the summary and in `"h3", "b"` (diff). No test, tool or workflow reads a `PageScan.cs` text. |
| 297 other parts | NOT in kit (Q-A3) | The module README part is OXK's. `BrowsePage.cs:147`-`:148` is in this lane's paths but not in the commission's row. |
| 300 | OPEN, in kit | `Mailflow/README.md:63` is 234 characters. The re-wrap at width 120 keeps every word. The first four lines of the paragraph are unchanged. |

## What I measured (instruments and controls)
- **Mailflow literals:** `<d>/tools/proto_render.py` re-states `PanelShell.Render`, `RenderOutcome` and the inbox row.
  - T1 MF05: 3 of 3.
  - T2 MN01: equal.
  - T3 MN04: EndsWith True. Control: a planted tail gives False.
  - Re-statement control: equal to the landed MF01 row, while a wrong handle differs.
  - This is NOT the C#: the seat's Step 3 run is the proof.
- **`Assert.EndsWith(string, string, StringComparison)`** is already used in landed tests, e.g. `Identity.Tests/FindTests.cs` (`grep -l`).
- **Test census:** `cells.py` gives labels Mailflow 30, OneDrive 34, Teams 24 and SharePoint 31, equal at BASE and AFTER by `cmp`. Indented counts: Fact 22/26/17/22, Theory 8/8/7/9, InlineData 27/37/28/47. Column-1 counts are 0. The derived totals are 49/63/45/69.
- **Mutant reach:** `where.py` finds every cell that renders the mutated paths. `ByteCount`/`65536` occur only in TM08, SP10 and MF09.
- **Mutants file:** `mutants_c3.py --list` gives rc 0 and `LIST: 4 mutants, 3 suites, 85 cells`. Each OLD occurs once at BASE and once AFTER; each NEW occurs 0 times at BASE.
- **Text checks:**
  - `words.py --control`: `CONTROL FIRED: 13 of 13`.
  - `words.py` over the 44 added lines: `WORDS: clean`.
  - B-number and seat scans: 0. Controls fired.
  - `oxpd2`: 0.
  - Non-ASCII bytes: 0.
  - `rawcheck TOTAL 0`. Its control gives opener 2 and close 0.
- **Secrets:** gitleaks over `<d>/proto` reports `no leaks found`. Control: a planted `ghp_` token gives `leaks found: 1`.
- **Hosted run of `1bc553cb`** (run 47386556013, job logs):
  - total 4941 on both legs; skipped 4 and 21;
  - guards 48/49 (46/47);
  - `Ran 154`, floor 154, `RULES: clean (1122 files)`;
  - CELL-WATCH 0.
- **Toolchain and repo:**
  - dotnet `10.0.404`; gitleaks `8.30.1`.
  - `heavy-slots` holds `2\n`, and no `wave1-*` folder exists.
  - `.private` and `.permissions.push` are true; `gh auth status` reports logged in.
  - In `<repo>`, `core.sshCommand`, `user.name` and `user.email` are set and the deploy key file exists (existence test of that one file; the folder was not listed).
  - About 682 GiB free.

## OWNS intersection
- `disjoint.py` over BASE's 1122 paths plus the lane's 11 gives A 62, B 34, kit B2600D 3, X239 3 and X238 0. X238 has no repository path, per its kit's PARTITION at `:85`.
- Result: **`pairs 10 overlapping 0`**, and all 11 lane paths fall inside A. A planted control gave `pairs 10 overlapping 1`.
- Lane B's kit appeared at 04:53. Its THE FILES are three Jobs paths, 0 of them in A's globs. Its own partition also prints 0 against this lane's 62.

## Chain inputs (DRAFTER_RULES, MEASURED LITERALS 4)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, S1-S8 | stamp |
| 1 | `<src>` (9 files), origin, S2 | drafter, GitHub, stamp |
| 2 | BASE files, edits, diff, json | Step 1 |
| 3 | built BASE, json, `keep-base`, edits | Steps 1-2 |
| 4 | both-groups tree, json, `keep-compile` | Steps 3, 1 |
| 5 | compiled tree, `keep` | Step 4 |
| 6 | green tree, diff | Steps 5, 1 |
| 7 | staged tree, words.py, edits, message | Steps 6, 1 |
| 8 | commit, origin/main, hosted3, S2 | Step 7, stamp |

No step reads a file that a later step makes.

## Questions for Tuesday (each default is assumed in the kit)
- **Q-A1 (STOP-CLASS):** remove `FindSite` (default), or render it.
- **Q-A2 (STOP-CLASS):** owed 287 is out (default). Alternative: drop `lst` at `BrowsePage.cs:168` and in `OneDriveV2Tests.cs:13`'s constant. That changes a rendered page and leaves the root README stale until OXK.
- **Q-A3 (STOP-CLASS):** 297's PageScan part only (default). The BrowsePage v2 summary could come later by addendum.
- **Q-A4:** the stale host-route sentences in the app READMEs are out (default; this is a new record, below).
- **Q-A5:** the unreachable arm is unchanged (default).
- **Q-A6:** G2 (default).
- **Q-A7:** Opus, round 1 of 2.
- **Q-A8:** names, and the window Step 0 + 90 / + 75 / + 150.
- **Q-A9:** no visual change.

## New for records (also in the kit's FOR RECORDS)
- **Stale host-route sentences.** The Teams, Mailflow and SharePoint READMEs say the host routes are not built (`TA/README.md:5`, `:54`; `MF/README.md:5`, `:60`; `SA/README.md:5`, `:70`). But `ServerHost.cs:205`-`:211` maps the SharePoint sites, libraries and folder GETs, the Teams joined and channels GETs, and the Mailflow inbox and message GETs. P3 re-wraps one of those paragraphs with no word changed, as owed 300 orders. The kit names this in OUTSIDE THE FRAME so the gate sees it was known.
- **`SharePointText.AllSites`** is also a text no page shows (`SA/SharePointStrings.cs:15`). It is not owed.

## UNMEASURED
- Every test number: nothing was built, compiled or run.
- Whether the xunit runner prints the `WEIGHT` lines.
- The true byte margin at Large.
- BASE `4842d543`'s hosted numbers: its run was in progress.
- How the panel draws any page.
- **The red sets are DERIVED from reading the cells, not run.** The escape pairs and the mutant run are the measurement.

## Reading size and window
- The seat's reading is about 255 KB: kit 79 KB, edits 17 KB, diff 19 KB, about 45 KB of whole sources, about 55 KB of cell pages, about 10 KB of BACKLOG and the X216 sections.
- About 54 short heavy jobs.
- Window: READY at Step 0 + 90, HARD STOP at + 150.

## Outside the fences (disclosure)
- **Written:** the kit, its sidecar, this report, and files under `<d>` only. `<d>` holds the tarball, `proto/`, `after/`, the tools, `seat-tools/` (six tools copied with `cp -n`, plus `edits_x258.py`, `mutants_x258.json` and `x258_expected.diff`), and the gitleaks control file.
- **Not done:** no project, Jira, GitHub write, mail or board. No `/tmp`. No `cd` succeeded: one command held an inert `cd_=` assignment and one held a subshell `cd` that the hook-refused call never ran.
- **Refused attempt:** one `rm -rf` of a scratch path was refused by the no-delete hook. Nothing was deleted.
- **First census false zero:** a first census through a symbolic link (`<d>/r`) read 0. The real path read 27. The kit now carries that lesson.
- **Commands not run:** no build or test of any kind; `decision_queue.sh` was not run.
- **Credential paths:** `3_Access_Keys/` was touched only by an existence test of one file. No credential file was opened.

LAST READ: 04:59:39 AEDT 2026-12-05
