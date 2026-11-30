STARTABLE: YES

# B2374D DRAFTER REPORT - NexusAI N201 counts rebase (lane D, seat N202)
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2374D_SEAT-N202_nexusai-n201-counts-rebase.md` (+ `.measured`, `stamp_check.py`: 74 claims, 74 measured, 0 not; the sidecar lines are mostly "prose name, seat measures"; the 20-odd real ones are listed there). Read whole: the commission, gate B2370 VERDICT.md and landing.txt, kit B2354C (all 169 lines), the frozen `static2354.py`, `v2133.sh`, `fillk2252.py`. First date 01:18:53 AEDT 2026-12-01.

## Q-section (Tuesday answers in the STAMP slot)
- Q-1: Opus builder for a mechanical merge plus two whole-suite runs? (default yes)
- Q-2: gate for the NEW head = a delta read only (tree property by program + hosted build), since the product bytes are the ones B2370 gated? (default yes)

## BASE-dependent facts the stamp must re-measure
- main sha `e2079d5d2f8a679f69b4a277c72bce4bd13f9fbb` (MEASURED 01:18:53); counts blob at main `ef6a8117` (6806/430); first-run-setup blob `235c7682`, settings blob `07c2d16b`; open PRs 0; `heads/b2374` length 0; old ref `heads/b2354c/l3-rd1014-kit3` = `873977c8` (all gh api -X GET).
- Predicted pair 6822/431 is DERIVED (6806+16, 430+1); N201's test file holds 16 `test(` cells (MEASURED). If main moves its counts again, the seat's STOP rule says "main's pair plus 16 and plus 1".
- Merge conflict set: counts file only, PREDICTED from `git merge-file -p` on the three real blobs (rc 1, one hunk). Main changed 3 files since merge base, N201 4, overlap 1 (compare API).
- The `check` tree slot is UNMEASURED (seat prints it).

## Frozen sentences and sources
Frozen M message: mine (scanned 0 hits, plain ASCII, control fires); K2 message = frozen `msg-C-K.txt` filled (fillk2252 printed "RD-1014: suite counts 6822 tests in 431 suites, ..."). FOR RECORDS text is the gate's corrected finding 1 (VERDICT.md), NOT kit B2354C's false "none outside the chat region" line: the kit tells the seat never to repeat it.

## Departures from the commission/form
No lane and no mutants (no product byte changes; cells gated by B2370); the check is two whole-suite runs plus a by-program tree property (new head = main + exactly 4 paths with blobs 435a8f24/f54d846d/17a3c332 + K2's counts). New branch name `b2374d/l3-rd1014-kit3-on-main`; counts conflict resolved by main's blob whole, then regenerated (no hand merge).

## Ran / NEVER RUN
Ran: gh api -X GET reads, git hash-object / merge-file on scratch blobs, fillk2252, names2252 (count 4), stamp_check, node -v. NEVER RUN: clone, git merge, npm, jest, verify, CodeQL, gitleaks, push, static2354 over a real diff. Pins: the kit changes no code, so no distinctive token to grep in `tests/`; PR 279's new test mentions neither script (0). Incident: my names2252 call printed the ban-list names to my tool output (stderr redirect form); no file holds them.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2374D/`.
