STARTABLE: A (B2868A, N233, NX1) YES after N229-N231 land (Q-4 widens its scope by two test files; default yes); B (B2868B, N234, NX2) YES after A lands (census first; may end at the census); C (B2868C, M196, MP1) YES; D (B2868D, M197, MP2) YES (may end in a finding at its Step 3); E (B2868E, C120, C1) YES. No kit needs a word from Kam. Drafter B2868, Wed 2026-12-09, about 06:30 to 06:52 AEDT.

## BLUF
Five kits from SWEEP-0620. `stamp_check.py` exits 0 on all five (12, 9, 12, 6 and 16 claims measured). Mains by GET did not move since the sweep: NexusAI `5891b7e0`, MPS `9ccb7bf4`, Composer `132e461f`; 0 open PRs in each. Every cited line was re-printed from a tarball of each main (by GET; file counts 1127 / 748 / 993 equal the sweep's tree counts, a control).
**Three premises of the sweep corrected by measurement:**
1. **NX1 owns too little.** Two committed cells PATCH a value outside the sets, so they turn red: `rd988-feedback-triage-admin-only.test.js:129` sets clarity `rd988-marker` (asserted `:205`, `:206`, `:210`), and `rd801-feedback-log-injection.test.js:75` expects 200 for a status with CR/LF. Kit A owns both, with edits bounded by line (Q-4). The census is a grep census over the 7 files that PATCH `api/feedback`, so it is written PREDICTED-MINIMUM.
2. **NX1's clarity set has three values, not two.** The admin page offers `pending` and sends it on Save for an item with no clarity (`feedback-admin.html:109`, `feedback-admin.js:142`). A two-value check would break the admin page's Save.
3. **MP1 owns a fourth file.** `web/scripts/sync-contract.mjs` writes `SOURCE.txt` as well. It also reads the contract from a committed ref, so the lane takes two commits (A for the contract, B for the sync), as M187 did for #239.

## Per kit
| Kit | Path (bytes) | Owned | Gate | Model | Hosted at BASE |
|---|---|---|---|---|---|
| A N233 NX1 RD-1081 | `2026-12-09_B2868A_SEAT-N233_nexusai-rd1081-patch-refuses-unknown-values.md` (12829) | M `backend/routes/feedback.js` (PATCH block), A `__tests__/rd1081-feedback-patch-values.test.js`, M rd988 (E1 lines), M rd801 (E2 cell), M counts file | G1 | Opus, C3 `model-routing.md:93`, `models_latest.json:17` | Build: 7079 / 461 PASS |
| B N234 NX2 RD-1014 pt 2 | `..._B2868B_SEAT-N234_nexusai-rd1014-part2-census-then-text.md` (12274) | M the three scripts (census sites only), A `__tests__/rd1014-part2-outside-values-as-text.test.js`, M counts file | G1 | Opus, C3 | same |
| C M196 MP1 | `..._B2868C_SEAT-M196_mpscalc-contract-states-manual-line-refusal.md` (11708) | M `docs/api/openapi.json` (`:1696`, `:1702`), M `web/src/api/generated/{openapi.snapshot.json,schema.ts,SOURCE.txt}` | G2 (Q-1) | Sonnet, C2 `:92`, `models_latest.json:23` | Api 3908, Engine 767, Import 209, web 1759 / 151 (run 48053783648) |
| D M197 MP2 | `..._B2868D_SEAT-M197_mpscalc-v4-absent-calculates-as-before-239.md` (10947) | M `tests/MpsCalc.Api.Tests/QuoteApiTests.V4Contract.cs` (append only) | G1 (sweep) | Sonnet, C2 (Q-4) | Api 3908 |
| E C120 C1 PCOMP-66 | `..._B2868E_SEAT-C120_composer-pcomp66-rendered-scan-union.md` (11544) | M `packages/engine/src/secrets.ts` (`:35`-`:58`), M `packages/engine/test/b330-label-run-credential-shape.test.ts` | G1 | Opus, C3 | none: the repo has no workflows, CodeQL default setup only |

- **Model rows.** None of the three project CLAUDE.md files names a model (`grep -o -i -c -E 'opus|sonnet'` printed 0; control `datasec` printed 17, 9 and 5), and line 7 of each is not a model line. The routing table therefore stands.
- **Size.** The kits are 10.9 to 12.8 KB, over the 10 KB guide. N230, the NexusAI form kit, is 13.0 KB. The extra length is the corrections above and the standing lines.
- **Seat numbers.** The highest number in a file name under `tuesday/briefs/` is N232, M195, C119 and X385, so N233, N234, M196, M197 and C120 are mine. A content grep over the 4064 top-level files from the last 20 days found 0 files naming any of the five outside mine (control: `N232` is named in 6 files). A whole-tree content scan was started but had not finished when this report was written.
- **READY lines.** `READY B2868A-N233: <sha40>` (and the B/C/D/E forms) match `status_watch.sh:56` `"READY B"[0-9]*`; a bash `case` test printed MATCH.

## Partition (by program)
`scratchpad/d2868/partition2868.py` checked the five owned sets against 54 kits. That set is every `2026-12-0[89]_B28*_SEAT-*` kit, including B2867's X386 to X389 as they existed at 06:50, and matched full paths and bare file names. Open PRs: 0 in all three repos.
- The only hits are 4 read-list mentions in two landed records kits: N228 (STATUS `READY B2832A-N228`) and M195 (`READY B2832B-M195`). Neither owns a code path.
- Cross-lane, only `scripts/verify-expected-counts.json` is shared, between A and B. It is also shared with N229 to N231, and the kits run one at a time, as the B2853 lanes did.
- Planted controls fired. `backend/routes/feedback.js` in N230 gave 5 hits (rc 0 path). `packages/engine/src/secrets.ts` in X384 gave the X384 hit.

## D-decisions
- D1: Kit A widens NX1 to rd988 and rd801, with the edits bounded by line. The alternative is to stop the lane; that is Q-4 in the kit.
- D2: Kit A answers a falsy value as BASE does (ignored), which keeps the admin page's Save unchanged. This is Q-3.
- D3: Kit B makes Step 2 a census with a gate. 0 sites ends in a records STOP; 1 to 30 sites are edited; more than 30 is a STOP to split. My coarse frame (268 unescaped interpolations on tag lines; a planted line fired) is not a census, and the kit says so.
- D4: Kit C freezes the words and applies `sites` FIRST. The new fleetQuantity text contains `Not an internal input; not audited.`, which would make the sites anchor occur twice.
- D5: Kit D writes literals only after measuring them at `56be6107` and comparing at S2. If a figure differs, the lane STOPs with a finding; it never refits the pin. Eight commits sit between the two, including `4494f2d9` and `10e3ec3a`, and they may add members to the result.
- D6: Kit E rebuilds the 72 + 18 corpus members by shape with made-up user words. The gate's evidence may hold a first name, and `secrets.ts:41` does: removing that line is allowed, adding a name is not.

## Lesson checks (commission paragraph 2)
1. **Banned tokens against the lines the rules force to change:**
   - A: the added-byte check exempts removed lines. The `rd988-marker` ban is the required removal (3 lines at BASE).
   - B: a site line may already carry non-ASCII (15 candidate lines in index.js, 2 in first-run-setup.js), so the check counts bytes per hunk beyond those removed. The exemption is in the kit.
   - C: the generated headers of `schema.ts` and `SOURCE.txt` keep `·` and `—`, so they are exempt. `:1696` and `:1702` are ASCII (measured).
   - E: `:41` holds a name and `…`; it is exempt as a removal, and added lines are scanned.
2. **Predicted red sets:** A's neighbour census and E's and D's mutant red sets are written PREDICTED-MINIMUM, with the whole run as the measurement.

## Step inputs (MEASURED LITERALS rule 4)
- Step 0 reads the ticket, then Step 1 makes the clone and BASE. Each change uses BASE files plus the earlier step's output.
- C: commit A exists before the sync reads it. D: the literals (Step 3) come before the cells (Step 4). B: the census (Step 2) comes before any edit.
- No step needs a later step's file.

## Questions for Tuesday (defaults; none needs Kam)
- A Q-4: own rd988 and rd801, edits bounded (default yes). A Q-2: refusal words `<field> must be one of <values>`.
- B Q-2 and Q-3: the edit bound (1 to 30 sites) and what a census of 0 means.
- C Q-1: G2. C Q-2: the frozen words.
- D Q-3: if a figure differs, STOP.
- E Q1: rebuild the corpus by shape.
- Sequence: N229 to N231, then A, then B. C and D run in either order. E is independent.

## NEVER RUN / UNMEASURED
- Nothing was built, tested or compiled in any project (no lock was held). Every mutant and cell is uncompiled, and each kit says so.
- No Jira was read. NexusAI's only reader (`.tools/b2086/common2086.py:7`) opens the project `.env`, which the commission rules out. Each kit's Step 0 or 1 reads its ticket and STOPs on a mismatch.
- Not measured: B's real site count; D's literals and whether today's fixtures post unchanged at `56be6107`; E's caller-free status beyond the grep (`b353` pins it); the full RD-1014 row list.
- Panes were not read.

## Outside the fences
None.
- Writes: the five kits, five `.measured` sidecars and this report in `tuesday/briefs/`.
- Scratch: the session scratchpad `d2868/` holds the tarballs, logs and programs.
- All gh calls were `-X GET` under each project's own GH_CONFIG_DIR, passed as a variable. No `.env` or `3_Access_Keys` path was opened, no `cd` was used, and nothing was written to any repo, board, card, mail or Composer `content/` path.
