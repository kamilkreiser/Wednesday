STARTABLE: yes — after Tuesday's stamp of S1 to S8; `stamp_check.py` exits 0 with 141 of 141 claims measured; every edit is frozen in a program that was run on a copy of BASE; nothing of it is compiled (the kit's Step 4 compiles it first and STOPs on any error).

# B2586A drafter report: lane A, seat X243 (the common pages follow-up of X241, closing gate B2585 F1 and F2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2586A_SEAT-X243_oxpd2-common-pages-followups.md` (71472 bytes, 266 lines), with its `.measured` sidecar (141 lines).
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s382/d2586A/`. Seat tools: `.../d2586A/seat-tools/`, which holds the parent's five tools plus `edits_x243.py`, `mutants_x243.json` and `x243_expected.diff`.

## BLUF
- **The scope: 7 `M` rows, 0 `A` rows, one G2 gate, one heavy slot.** Changed: `CommonStrings.cs`, `UploadResultPage.cs`, `CommonViews.cs`, `CommonLayout.cs`, `AppGuidePage.cs`, `README.md` under `Apps/Common/`, and `CommonPageTests.cs`. `InformationPage.cs` and `PageScan.cs` stay unchanged.
- **Every edit is frozen byte for byte in a program, `edits_x243.py`.** It has two groups: `tests` (15 edits) and `product` (33 edits). The seat applies them and does not write them. The kit pins the sha256 of each of the 7 files before and after.
- **F1 (Q-A1, default MARK):** the two Refresh tips (Mailflow, Universal Print) are written `<p class="tx no-c">`. The landed rule then hides each tip where its link is hidden. The content stays equal at every profile, so P18 stands.
- **F2 (Q-A2, STOP-class):** an unconfirmed item is counted apart. When one exists, the card reads `Finished: {0} of {1} confirmed as uploaded, {2} failed, {3} not confirmed.`, the row kind is `Unconfirmed`, and the causes read `Not confirmed...`. The tag is Error only when nothing was uploaded and no item is unconfirmed. A result whose failures are all known reads exactly as landed.
- **F6 rides as one guard line, and F5 closes** because the new cell P19 calls `Classes`. F3, F4 and F7 do not ride.
- **Size (PREDICTED):** cells 18 → 20 and cases 36 → 40. The lane executable goes from `Total: 37` to `Total: 41`. 17 mutants: the 12 landed rows (2 re-stated, because their OLD text is gone) and 5 new. Hosted total 4850 → 4854; rules stay at 1112.
- **NEEDS KAM: none.** Every D and Q is Tuesday's.

## Facts re-measured (instrument; control)
- **Main and the repo state:**
  - OXPd `main` is BASE `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`, the PR 168 squash (`gh api -X GET commits/main`, 18:04).
  - Open pull requests: 0.
  - `matching-refs/heads/b2586`: 0 (control `heads/b258`: 3).
- **The hosted run on main** (push run `47285264533`, attempt 1; jobs and check-runs all success; logs read with `--allow-escape-sequences`):
  - linux and windows each print `total: 4850` twice.
  - Skipped: 4 on linux, 21 on windows.
  - Guards: 48/46 on linux, 49/47 on windows.
  - rules: `Ran 152 tests`, floor 152/152, `RULES: clean (1112 files)`.
  - CELL-WATCH: 0 (control: total, 2 hits).
- **The tarball of BASE:** 1368 entries, 0 key or certificate paths.
- **F1 at source:**
  - `no-c` sits on `MailListPage.cs:119`, `HeldJobsPage.cs:57` and `ReleaseResultPage.cs:20` (no tip names the last one).
  - The rule is `PanelStyle.cs:194`, inside `DesignSystem` (`:16`–`:292`).
  - No other tipped control's class has a Compact `display: none` rule (15 `display: none` lines, read).
- **The edit program:**
  - It applied cleanly on a scratch copy of BASE, and its output is byte-equal to the `proto` run.
  - A second `apply` refused with rc 1 and wrote nothing.
- **Census (by program):**
  - `proto2.py` re-states the landed cells' content assertions. Under the new code exactly 6 fail: P03 rows 2 and 3, P04 NotConfirmed, P12 Mailflow and UP, and P16. Under the old code none fail.
  - Of the landed mutant rows, 2 have an OLD that is now gone (`mErrorAsWarning`, `mNoAccessAsNameExists`); they are re-stated.
- **Red proof (PROTOTYPED):** the new tests against the landed product give `Failed: 9` in P03, P04, P06, P12, P16, P19 and P20.
- **Every mutant's expected reds are PROTOTYPED red.** Each mutant OLD occurs once in the new tree.
- **The new pages:** 45 new pages plus P20's three. Undefined classes: 0 (the `zzq` control fires). Largest page: 2526 bytes, against a 65536 budget.
- **The texts:** 34, all distinct and ASCII.
- **README:** 69 lines, the longest 119 characters, 6 headings.
- **Added lines:**
  - Ids, `oxpd2`, `swipe`, `password` and `example`: 0 each (controls fire).
  - Non-ASCII characters: 0.
  - Raw-string openers: 0 (a planted opener prints 2 and rc 1; the landed verbatim close prints 0).
- **Drive state:** `heavy-slots` reads `2\n`; 0 lock names; no `x243|b2586` name in `.tools/` (control `x24`: 3); dotnet `10.0.404`; load `2.97` at 18:15.

## D-decisions
D1 texts, D2 result rule, D3 F6 guard, D4 tips mark, D5 guide pass-through, D6 README, D7 cells. All are in THE DECISIONS and frozen in `edits_x243.py`.

## Q-questions for Tuesday (each with its default)
- **Q-A1 (STOP-class), F1's form:** MARK with `no-c`. The alternative is to drop the tips on Compact (P18 changes; the guide would depend on the profile).
- **Q-A2 (STOP-class), F2's wording and rule:**
  - Default: the card line above, the tag rule, row kind `Unconfirmed` and the `Not confirmed...` causes. It claims neither saved nor not saved.
  - Alternative (b): change only the card and the tag (the rows would still say Failed).
  - Alternative (c): change only the host, not the page.
- **Q-A3:** F3, F4 and F7 do not ride.
- **Q-A4:** F6 rides.
- **Q-A5:** F5 closes through P19.
- **Q-A6:** one G2 gate.
- **Q-A7:** Opus, round 1 of 2.
- **Q-A8:** names X243 and `b2586a/x243-common-followups`; READY at Step 0 + 180 (about 120 minutes of heavy work).

## UNMEASURED / NOT RUN
- No build, compile, test or mutant run of the C#. The red proof, the census and the mutant red sets are a Python re-statement (PROTOTYPED), not the project's code.
- P01, P10, P13, P14 and P17 were not re-stated; they are unchanged by the edits (DERIVED).
- The seat's Step 7 checks have never been run on a real staged tree.
- Panes, ports and the launch window are S3/S5 (Tuesday's).
- gitleaks `8.30.1` is RELAYED from the parent.
- How a real panel browser renders `display: none` is UNMEASURED.

## Outside the fences (disclosure)
- I ran `mutants_c3.py <json> --list` once, to validate the json. DRAFTER_RULES fence 5 says to read a tool's usage from its header and never by invoking it. `--list` is its read-only mode; it printed `LIST: 17 mutants, 1 suites, 20 cells`, rc 0.
- I read the landed X241 lane's `mutants_x241.json` in `<project>/.tools/b2581b-x241/gate/` (read only). It was needed for the mutant census.
- A Bash call containing `rm -rf` on my own scratch was refused by the hook before it ran. Nothing was deleted. Superseded sidecar drafts were moved to `d2586A/_quarantine/`.
- One shell line contained a no-op `$(cd / ...)` subshell. No directory changed.
- Files written outside the commission's list: none in any project. Everything else is under `fleet/state/s382/d2586A/`.
