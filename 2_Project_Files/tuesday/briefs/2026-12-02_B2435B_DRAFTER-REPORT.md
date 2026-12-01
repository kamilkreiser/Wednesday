STARTABLE: YES

# B2435 lane B (seat M182) drafter report: MPS lane 4 part 1

Kit: `2026-12-02_B2435B_SEAT-M182_mps-lane4-issued-acceptance-authref.md` (169 lines) and its `.measured` sidecar (108 claims, 108 measured; `stamp_check.py <kit>` rc 0). Scratch `fleet/state/s359/d2435B/` (main tarball, `t.json` the six tickets plus the control, `fill.py`, `auto2.txt`, `over.txt`, `_quarantine/kit.measured.v1` = the first sidecar, superseded after a rename). Clocks by `date`: first 09:39:55, last 09:52:25 AEDT.

## BLUF
- Startable on the stamp's defaults. **Scope (Q1, STOP-class): 237, 236's "accepted" half, 274 and 275. 273 is held:** D-11 (a) adopts seven sentences that exist only in the reviewer's prototype under `Source_Documents/` (GAP_ANALYSIS:204 cites `HTML:502-510`). No seat may read that folder, and no other file I could read holds them. 273's proposed names are still on the names table (N9), so one card covers the whole lane.
- **Design choice that keeps the risk small: "Issued" is derived, never stored.** It is the same fact the Home screen already calls "exported" (`QuoteFigures.cs:112`: a non-draft `proposal-generated` event on the version). Under R2 (a), Issued is therefore exactly "Approved and exported". There is no new `VersionStatus`, no change to the file format, and the 12 internal rules that read Approved keep reading it. Because of that, the follow-up rule "counts Approved or Issued" with no change to the figures. Only three places print the public status.
- The acceptance record is optional on the server and on the screen: send neither or both (Q2). Today's `{ outcome }` callers, the Home quick action and its e2e stay unchanged. The authorisation reference is optional on approve, and the approver stays `caller.User`.
- HOLDS: landing waits on the product owner's names card (R3 b); the words W-1 to W-6 go in the pack before any deploy (C-45); no history.md entry.

## Facts re-measured (instrument; control)
- main `10b7bbdc…` (gh api, 09:43:00); open PRs 0; `heads/b2435` 0 rows (control `heads/b2335` 1). PR search: 237 0, 273 0, 274 0, 275 0, 236 [85] (control 233 → 4).
- Jira GET 09:40:24: 236 Backlog 5 comments (newest 40420); 237/273/274/275 Backlog 0 comments; control 361 Done.
- `VersionStatus.Approved`: 6 lines in QuoteFigures.cs and 6 in QuoteEndpoints.cs (12 in all, summed). My first count said 11; I corrected it before the sidecar.
- `"Approved"` in openapi.json: 5 lines (case-sensitive), 11 (`-i`). `"Issued"` 0.
- **The test prefix `L4_` collides** with 2 existing tests (GateB36.cs:207, RebateDefaultNoRights.cs:223). The kit uses `Lane4_` instead (0 at base).
- `docs/API.md:418-421` currently says the Issued status is "a later change" and that nothing records `accepted`. The kit tells the seat to rewrite both.
- Toolchains: dotnet 10.0.404 and node v24.22.2 (`--version`).
- Panes: 0 of 12 named MPS.

## D-decisions (mine, for Tuesday's stamp)
D1 hold 273; D2 derived Issued; D3 optional acceptance pair, plus a correction clears it; D4 authorisation reference on the event only, not on the snapshot; D5 no `review/` folder; D6 Opus, row C3 (`model-routing.md:93`), because the code is not frozen and 274 is an identity rule; D7 READY at Step 0 + 300 minutes.

## Q-questions (each defaulted in the kit)
Q1 scope (STOP); Q2 acceptance optional; Q3 opus; Q4 the list filter and figures keep the internal status; Q5 the date is not checked against today; Q6 no review folder; Q7 four paths beyond the analysis list (QuoteFigures.cs, types.ts, fakeApi.tsx, stub/**); Q8 G1 Opus, with the gate asked by name about D2 and D3; Q9 no `info.version` bump; Q10 (STOP) land only after the names tap.

## Chain inputs (each step's inputs come from an earlier step or exist at BASE)
| Step | Input | From |
|---|---|---|
| 0 Step 0 / STATUS | the stamped kit | Tuesday's stamp |
| 1 setup | origin main S2, deploy key, repo identity | BASE |
| 2 baseline | the clone, toolchains | step 1, BASE |
| 3 predictions | baseline totals | step 2 |
| 5 red run | the two new cell files (written here) | step 5 itself, BASE helpers (`ApprovedRentalQuote` Duplicate.cs:18) |
| 6 source, commit 1 | the cells | step 5 |
| 8 mutants | commit 1 | step 6 |
| 9 sync, commit 2 | the commit 1 sha | step 6 |
| 10 checks | both commits | steps 6 and 9 |
| 12 push | the checks passed | step 10 |

## UNMEASURED
- No code was compiled and no test was run (no lock; the commission allows no build). Every total, every red, the set of existing tests that change (DESIGN 7), and the mutants' effects are the seat's to measure.
- Whether `QuoteFileStore` reads with `ApiJson.Options` (the unmapped-member refusal, which matters for a rollback).
- Which existing tests read "Approved" after a non-draft print.
- The Playwright e2e for 275 (not run; hosted CI runs it).
- The prototype's two alert texts for 275 (not used; W-3 to W-6 are the drafter's proposed words).

## Outside the fences
None. Reads covered: GET only (gh and Jira); a tarball of main in scratch; `.env` read by name in-process through a copy of the analyst's GET helper, never printed; `grep -l` over the project's records with Source_Documents, 3_Access_Keys and 4_Credentials excluded. No card was read and nothing was written to any project. One background grep over the briefs ran past its timeout; it was read only, its output was empty, and I re-ran it in the foreground.
