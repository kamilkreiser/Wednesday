# GATE B2566 (G1, round 1 of 2): NexusAI seat N217 PART F, branch `b2561d/nl3-xss-csv`

Reviewer: read-only G1 gate (Opus 5.5). Clocks from `date`: started Fri 4 Dec 2026 11:32:23 AEDT; heads read 11:32:45; own jest runs 11:35:41 to 11:36:02; written after 11:37:12 AEDT.
Form: commission B2566, with the form, fences and rules of B2550 and B2455 (read whole).
Writes: only this folder. Scratch: `/private/tmp/claude-501/s/952791475228/scratchpad/b2566/` (a clone of the seat's clone, my own `npm ci --ignore-scripts`, my probes and jest outputs). No write in any NexusAI path except the two lock acquisitions the commission allows.

## Heads (GET under the NexusAI GH_CONFIG_DIR, 11:32:45)
- `refs/heads/b2561d/nl3-xss-csv` = `6d466419b6275943c80ff70afd343c676b0d8bbe` (K-F), parent `15452d3d3af702df3d12517fd72e5cd16cd8564b` (A-F), parent `af5d5d044f51290495f92911318cd814680c297f` (K-R). Compare K-R...K-F: ahead 2, behind 0, 8 files (the 7 A-F paths and the counts file).
- main = `cf387a78190f552b957d7ade33833e199e4c407d` (unmoved since the kit was drafted).
- **PR 293 (part R) is OPEN, NOT merged.** Head `af5d5d04` = K-R; mergeable true, state `unstable`. Check runs on `af5d5d04`: 8, of which 7 completed success and `build` in_progress. So this head's base today is main `cf387a78` plus part R's two commits. After 293 lands by merge commit, main becomes that merge commit (tree = K-R's while main stays still), and this branch reads ahead 2, behind 1, with only its own 8 paths in the PR's diff.
- Check runs on `6d466419`: 1 (`audit-production-deps`, success; the branch push). No PR yet, so no PR build, no PR CodeQL.
- Identity: all four commits (A-R, K-R, A-F, K-F) have author and committer `88359143+kamilDatasec@users.noreply.github.com`, which equals the seat clone's configured `user.email` (compared by equality).

## Judged item by item

1. **Frozen rows: PASS.** In my scratch tree at A-F, `apply2561d.py <tree> check` printed `CHECK2561D APPLIED (base-shaped 0, applied-shaped 19, of 19)` (frozen sha256 `e694b683...b9f2b` equal to the kit). Numstat K-R..A-F: first-run-setup.js 7/7, index.js 14/13, rd1015 2/2. Blobs at A-F are `f3dc8c87...`, `988690d3...`, `6d04914f...`, equal to the drafter's TRIAL. **Nothing else changed in the two scripts:** `apply2561d.py revert` on copies of A-F's three files gave back K-R's blobs exactly (`5134247f`, `ab285419`, `c8c904b1`, 3 of 3) and `check` then read `BASE (19, 0, of 19)`. I read every line of the product diff: 7 escapes in `buildColumnMappingUI` (the `col === currentMappedValue` test is unchanged), 10 writes in index.js, the C0 comment, and the C1 rule `... && !/[",\r\n]/.test(text) ? text : cell` (operator precedence correct: `===` binds before `&&`, which binds before `?:`). index.js `escapeHtml` uses textContent (it writes `0` as "0" and gives "" for null and undefined). Every changed index.js write is element text, so leaving quotes alone there is safe.
2. **The property per ticket: PASS.** All four files read whole. rd1075 lifts the REAL `buildColumnMappingUI` with the script's own `escapeHtml` (not the rd1070 no-op stub). It plants the markup payload, and the quote payload in the attribute positions B2, B3 and B4. It reads back by attribute names, `dataset`, `.value`, `.selected` and textContent. rd1064 lifts each shipped renderer with rd1014's HELPERS, and rd1065 lifts `showKeyInsights`. rd1060 lifts the four shipped exports with `csvCell` and `csvNumberCell`, and parses them with its own quote-aware reader: header width equals each row width, the planted `1,=1+1` stays intact, no cell equals `=1+1`, and X5 keeps the row count. K1 pins ordinary rows byte for byte. RD-1065: R1 and R2 show no `[object Object]`, K1 shows a string unchanged, R3 shows null and no-message as empty. **My own run (lock `b2566-gate`, scratch tree):** at K-F, the 4 new files plus rd1015 gave 49/49 green. With the products reverted to K-R, exactly `B1-B7,S1 | D1-D10,S1 | R1,R2,R3 | U4,U5,X1-X5` were red, every K cell was green (so K equals BASE), and rd1015 at BASE was green.
3. **The turned cells: PASS.** T1 removes exactly `'1,234'` and `'a"b'` from U2, and T2 removes exactly `'\n=1+1'` from U3. Nothing else in rd1015 changed. The rd1060 file's U5 pins those three values quoted. I also measured that the UNTURNED rd1015 (blob `c8c904b1`) against the applied index.js is red on exactly `U2,U3` (15 cells). That reading was RELAYED in the kit; it is now MEASURED.
4. **Red sets and mutants: PASS.** `reds-f.tsv` and `mut2561dF.tsv` are dated 09:52:51, before the lane started at 10:39:34. A program check found fields 1 to 4 of the mutant tsv equal to the frozen pairs (19 of 19). I parsed the seat's 19 mutant JSONs: each failed set equals the prediction exactly. MF2 was red on B2, B3 and S1 (one line holds both attributes). MR1 was red on R1, R2 and R3. MC1 was red on U4, U5 and X1 to X5. No K cell was red in any mutant, and the lane's judge lines were 84, PASS 84. **My own re-run (lock `b2566-gate-2`)** of MI4, MC1, MR1, MF3, MI6m and MF2 gave the same exact sets, and the tree was back to `APPLIED 19/19` with porcelain 0. No HOLD 70 correction was made, so there are no before/after shas to read. The departures from THE CELLS' wording (F3) were declared before the lane and do not change any cell's property.
5. **Shapes outside the property: see F1, F2 and F5.**
6. **Counts and verify: PASS.** K-F's counts change only `_updated`, 6919 to 6953 tests and 449 to 453 suites. 6919 + 34 (9+12+5+8) = 6953 and 449 + 4 = 453. The seat's logs read `VERDICT: PASS - 6953/6953 tests passed across 453 suites (jest exit 0)` in both `verify-linux-update.log` and `verify-plain.log`, with 453 PASS suite lines and 0 FAIL in each, so the HOLD 72 live red classes did not fire. Local CodeQL `K/cq/f1`: `RESULT rc 0 PASS (KEPT high+ 0, NEW high+ 0)`, results head 29 and base 29, `cq.rc` 0. gitleaks: the seat's range and staged prints read no leaks, with a control of 3. Identity lines: see Heads.

## Deploy (re-read 11:33)
`deploy-demo.yml` at the head (blob `597b3487`, unchanged): `on: push: branches: [main]`, `paths-ignore` covering only `**.md`, `docs/**` and `tests/**` (lines 26 to 32). Its build job (line 53) and deploy job (line 91) are gated on `vars.CI_DEPLOY_ENABLED == 'true'`. Repository variables total 0, organization variables visible to the repository 0, and environment variables of `demo` and `dev` 0 each. The newest deploy-demo run (on main `cf387a78`) concluded `skipped`. So a landing starts deploy-demo and its jobs skip. This review deployed nothing.

## Findings

**F1 (Minor): RD-1064's other "supply percent" write is left raw and is reachable. The kit's I4 wraps the guarded one.**
- FOUND: index.js `renderPrinterDetailHtml` line 7843 at the head, `<td><strong>${c.percent}%</strong></td>`, has no type guard. The I4 site (7467, the low cartridge table) is reached only when `typeof c.percent === 'number' && c.percent < 25`, so D4 needs a getter to reach it. RD-1064 names "the supply percent", and A-F already edits the next line (I5b, 7844). The seat listed this as Candidate C-1, and the A-F message says "The percent cell of the printer detail is not changed."
- TESTED: a plain-node probe in my scratch lifted the shipped `renderPrinterDetailHtml` (with `escapeHtml`, `escapeAttrValue` and `supplyColourDot`) and rendered it in jsdom. Percent `40` made 0 `img[onerror]` elements (the control). Percent `<img src=x onerror="p=1">` made 1. NOT tested: whether any supplies feed sends a text percent (UNMEASURED, as the ticket says).
- Effect: not a regression (it was raw at BASE) and it does not block this landing. But **RD-1064 must not be closed on this PR.** A one-row follow-on is needed: `escapeHtml(c.percent)` at 7843, plus one cell.

**F2 (Minor): STATUS Candidates leaves out the kit's shapes (i), (ii) and (v).**
- FOUND: kit LEFT FOR OTHERS (1) asks for `Candidates` with file, line and expression for (i) first-run-setup.js 4503 `<strong>${category}</strong>` and (ii) the 3380 selector `.sample-data-preview[data-for="${expectedCol}"]`. STATUS `## Candidates` holds only C-1 to C-4. Counts over the whole STATUS: `4503` 0; `expectedCol` 4, all inside test-file diff lines (`expectedColumns`), none a Candidate. (v) appears only partly, in NOT TESTED.
- TESTED: grep counts with a positive control (`C-1` 1). Both lines were confirmed at the head by `sed` and `grep -n`.
- Effect: a records gap, not code. The records seat or Tuesday should carry (i) and (ii) from the kit text.

**F3 (Info): the seat departed from THE CELLS' wording, each departure written down and each sound.**
- The kit's rd1065 K2 ("null and no-message read as empty") is RED at BASE as worded: at BASE they read "null" and "[object Object]". It cannot be a control, so this was a kit defect. The seat added R3 for it (red-first, caught by MR1) and narrowed K2 to the count line. I confirmed K2 green at BASE.
- D4 reaches I4 only through a getter that reads 5 twice and then the markup. In practice the object spread `{ host, ...c }` takes the third read. STATUS says "read again when the row is written", which is close but not exact. The cell is a defence-in-depth pin for a guarded write.
- The payload markers use `rd1075`, `rd1064` and `rd1065` rather than the kit's `rd2561`, so that no build id is committed. This is consistent with the HOLDs.

**F4 (Info): the "predicted" mutant sets were rehearsed before the lane.**
- FOUND: `K/tools/probe/shim.js`, a plain-node runner that mimics describe, test and expect over jsdom, ran the cells outside the lock (STATUS FM "Rehearsal"). It is not jest and uses no ports, and the lane is still the measurement. But the red sets were measured in rehearsal, not predicted, so they were not an independent prediction. Disclosed by the seat.

**F5 (Info): I2 and I5 are drafter-found additions to RD-1064, not sites the ticket names.**
- The ticket lists the risk tables' sheets, the risk level results' total sheets, an anomaly row's sheets, a recent scan's total sheets and the supply percent. I2 (a recent PRINT's total sheets) falls under the title's "sheet counts". I5 (supply capacity, 2 lines) falls only under the general property ("count fields read from the data ... no number conversion"). The A-F message lists both under RD-1064. Records should name them as drafter-found additions (Q-4).

**F6 (Info): X4 drives only the job-history section of the all-tabs export.**
- The all-tabs anomalies number cells (csvNumberCell calls at index.js 6133 and 6154 at the head) are not planted by an X cell. They share the one C1 rule, which U4 and U5 pin, and MC1 reverts the rule as a whole. The risk is low and nothing needs to change.

## Not tested by this gate
The PR's CodeQL and hosted build (there is no PR for this branch yet). Real Linux. A real browser. A spreadsheet application and a semicolon-separated reader. Where each answer field comes from. I did not re-run the whole suite. I read the seat's two verify logs instead.

## Landing
See `landing.txt`. PR 293 (part R) lands FIRST, after its own `build` (in_progress at 11:32) reads green. Then this branch, by MERGE COMMIT pinned to `6d466419b6275943c80ff70afd343c676b0d8bbe`. Never squash, never rebase (CLARIFICATIONS.md:2067). HOLD 23: land only after the hosted build of the part F pull request reads green.

GATE B2566-N217F: GO WITH FINDINGS @ 6d46641
