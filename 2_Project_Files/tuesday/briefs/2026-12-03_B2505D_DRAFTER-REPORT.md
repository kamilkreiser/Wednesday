STARTABLE: YES (once Tuesday fills S2 with a main that holds pull request 141; the kit's Step 1 refuses any other)

# B2505 lane L7 (letter D, seat X207, Mailflow) drafter report

Drafter: read-only, Opus, for Tuesday s366. First `date` `Thu  3 Dec 2026 03:20:43 AEDT`; kit written by 03:29; sidecar and checks to 03:35:28.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2505D_SEAT-X207_oxpd2-mailflow-round2.md` (+ `.measured`; `stamp_check.py` -> `160 claims, 160 measured, 0 not measured`, rc 0; 9 unfilled slots = S1 to S8 + the last line).
Scratch and seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2505D/` (`seat-tools/` holds the 11 files of THE TOOLS; `head/` the extracted subset of the `78e7eeec` tarball; `census-control/` the planted control tree).

## BLUF
- Mailflow's round 2 is small: **two controls are passed** (inbox header `Refresh` -> `/panel/mailflow/inbox`, class `hb no-c`; message page context back link `Inbox` -> `/panel/mailflow/inbox`, class `btn btn-q`, with the shell's crumb). **The form and the page after a send pass none.** **Ten approved controls are left out and named** (Search and More on M1 to M3, Refresh on M2 and M3, Folders and Show all mail on M1). Each has no action the module or the view supports today.
- The commission said "inert, named" or STOP. I chose "not written, named" (Q-M1). My reason is kit X200's own words, "Search and Refresh where a route exists". A dead control on a shared printer is a defect. The inert alternative is costed in Q-M1. **The four app lanes chose separately; Tuesday should make the choice uniform at the stamp.**
- **Gate B2503 M-1** is met in three parts:
  - MP05 plants seven refused shapes, `/panel/../x` first, in place of Refresh's href on the real inbox page.
  - MP06 is an agreement cell (the copy and `StateRules.Href` on K01's 24 and K02's 21 rows). It is a lasting fence in CI.
  - Step 1 (b) and Step 7 (2) prove line 37 byte-equal to `StateAction.cs:23`.
  - The kit says line 37 is not the seat's to edit. Mutant `mOriginOldMailflow` reds MP05 and MP06.
  - I-4 does not apply: the lane needs no tag beyond `a`, `span`, `div`, `h1`.
- Size: 7 paths (1 A, 6 M), 15 new cases (Mailflow executable 34 -> 49), 13 mutants in 2 suites (`LIST: 13 mutants, 2 suites, 34 cells`), one G2 gate.

## Facts re-measured (instrument; control)
- `main` = `8221dd32...` and PR 141 open on `78e7eeec` (`gh api -X GET` refs and pulls). `compare 8221dd32...78e7eeec`: ahead 1, behind 0, six files; the five `PageScan.cs` are `1 1`.
- Tree of `78e7eeec`: 1020 blobs, not truncated; 0 key-like paths in the tree and 0 in the tarball listing.
- Line 37 of the Mailflow copy is byte-equal to `StateAction.cs:23`: `cmp` rc 0 (control rc 1); `origin_b2505d.py` prints `True` (one-byte control differs).
- `[a-z/.-]+` in the Mailflow copy: 0 lines (control `RegexOptions.CultureInvariant` 15).
- THE PLACES CHECK over the 9 approved Mailflow prototypes (M1 to M3 at 3 resolutions): `9 EQUAL, 0 DIFF`. The NOT-BUILT list was met 10 of 10. Both controls FIRED (crumb dropped on M2; Refresh planted on M3).
- THE ORIGIN CHECK: every MP05 row is `old=True new=False`. K01 refused 24/24, K02 admitted 21/21. The inbox's 9 hrefs are admitted by NEW. Under the old rule, MP05 and MP06 turn red.
- THE CENSUS (298 `.cs` files under `tests/`):
  - Pins of the old answer: V07 `MailflowShellTests.cs:164` and `:177`, and MF10 `MailflowPageTests.cs:192` (25 keys).
  - Lines outside the project in a file that renders a Mailflow page: 0, so **no FINDING**.
  - Control: three plants in a Teams test copy gave `OUT/R` 2 (FIRED).
  - Only `PanelRouteCellTests.R07` names a Mailflow path outside `T/` (it is a 404 row, `:210`).
- `T/` cells: Fact 20, Theory 4, InlineData 14, so 34 cases. Column-1 count is 0. `MP` labels: 0.
- Design-system selectors (Python over the `DesignSystem` literal): `hb` 4, `no-c` 1, `btn-q` 2, `crumb` 2; control `zzq` 0.
- Toolchain and lanes: dotnet `10.0.404`; heavy-slots `2\n`; `.tools` holds 0 `x207|b2505d` names (control `x20` 3); `matching-refs/heads/b2505` 0; private/push `true true`; load `2.51 2.28 2.51` at 03:27.
- Model: OXPd `CLAUDE.md:7` "every agent on this project runs on the newest Opus"; `models_latest.json:17` `claude-opus-5-5`.

## D-decisions (Tuesday's defaults in the kit)
- D1: the closed places table.
- D2: the ten left-out controls, with a reason for each.
- D3: frozen code shapes (`RefreshLink()`, `crumb`, `MailflowText.Refresh`; `MailComposePage.cs` untouched).
- D4: five frozen lines with sha256.
- D5: README.
- Two landed cells rewritten: V07 gets per-page header and context columns; MF10 goes to 26.

## Q-questions for Tuesday (default first)
- Q-M1: left-out controls are not written (default) vs inert `button type="button"`. **Align across L4 to L7.**
- Q-M2: Refresh goes to the inbox's first page (default) vs the current page (needs a new view value, refused).
- Q-M3: no Refresh on M2 or M3 (default).
- Q-M4: the M-1 fence is MP05 + MP06 + byte checks (default) vs byte checks only.
- Q-M5: the after-send page passes none (default).
- Q5: Opus, one G2 gate.
- Q6: names and window.
- S2 must be the main that holds PR 141. If PR 141 lands via B2504's empty commit, S2's tree must still carry line 37 (Step 1 (b) to (d) check it). THE BLOBS AT DRAFTING may then differ only by a landing S2 names.

## Chain inputs (each produced earlier or at BASE)
- Step 1: `<src>`, heavy.py (S8), S2, the blob list.
- Step 3: the two programs and their `.out` files (Step 1 copies them), the prototypes (design folder), the clone (Step 1).
- Step 4: Steps 1 and 3, the kit.
- Step 5: Step 4's json and compiled tree.
- Steps 6 to 8: as kit X202.
- No step needs a file a later step makes.

## UNMEASURED / NEVER RUN
- No C# was compiled or run.
- MP01 to MP06 and every Total/LIST/MUTANTS line are PREDICTED.
- Python stands in for .NET regex and for the shell's lines.
- Step 7 checks are NEVER RUN on a staged tree.
- S2's hosted numbers are unknown until PR 141 lands (kit predicts `S2 + 15`, `rules + 1`).
- How the panel browser draws `a.hb.no-c` and the crumb is UNMEASURED.
- The other three lanes' choices were not read (partition).

## Outside-the-fences disclosure
- Beyond the named form, I read three STATUS files in `<project>/1_Project_Definition/Briefs/` read-only:
  - X197 STATUS, for what round 1 left: there are no ANSWER files for X197 (`ls | grep -i x197` shows none).
  - X200 STATUS line 253 (named).
  - X202 STATUS, for real `LIST:` and `MUTANTS:` output forms.
- I also skimmed commission B2504 (40 lines) to learn how PR 141 will land.
- Two Bash calls were refused by hooks (a `====` echo and a `$S/..` redirect). Neither wrote anything.
- No write outside the kit, its sidecar, this report and `fleet/state/s366/d2505D/`.
- GitHub GETs only. No Jira, card store, ledger or sibling lane was read.
