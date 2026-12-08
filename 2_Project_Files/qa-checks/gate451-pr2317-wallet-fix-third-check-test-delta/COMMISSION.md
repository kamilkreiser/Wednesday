# COMMISSION: QA GATE gate451-pr2317-wallet-fix-third-check-test-delta, TIER 1, PR 2317 (Refs KS-1831: wallet registration, sign-in and the link route prove the key belongs to the address), SHORT THIRD CHECK OF ONE TEST FILE'S NEW CELLS, Secuura Blockchain, 2026-12-08

You are an independent, adversarial QUALITY GATE, not a builder. FINDINGS ONLY: you fix nothing, push nothing, comment nowhere, review nowhere, merge nothing, write nothing to Linear or GitHub, send no message to any person, and deploy nothing. Model: `claude-opus-5-5`, tier 1 (routing row `G1`). Why tier 1: a sign-in and credential surface. Verdict shape: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate449-pr2317-wallet-fix-regate-delta/verdict.md`.

RULED BY KAM, NOT YET IN AN ARTEFACT: decision card secuura-pr2317-third-check-round-1208, live board 2026-12-08 14:14, verbatim: "Decision secuura-pr2317-third-check-round-1208: a — One short third check, then merge". Option a's detail, verbatim: "An independent check reads only the new test cases (one file). On its yes the fix merges to develop under the tested-merge rule. Any deploy still comes to you as its own card." This is the THIRD check round on PR 2317, allowed by that ruling. Also ruled today, live board 14:15, verbatim: "Decision secuura-wallet-fix-what-it-newly-refuses-1208: a — Build as planned; decide at the deploy card": not judged here.

## HOLDS
Nothing merges on your verdict alone; Wednesday reads it whole and gives the word. No deploy. No container.

## WHAT THIS GATE IS FOR, AND WHAT YOU DO NOT JUDGE
Gate 449 returned NO GO at head `6170c1f2dd71baf0083fd887763f7f33d185a440` (its verdict line 1) for ONE test gap, G449-2317-1: mutants G2j and G2k of the comparison at `cip8.ts:184` survived the 88 cells (its lines 18 to 27). READ GATE 449'S VERDICT WHOLE FIRST.
- Judged here: the DELTA `6170c1f2` to `2ca0c055`, its 9 new cells, and the body now.
- CARRIED, NOT RE-TESTED: everything gates 447 and 449 measured about the fix itself. ONE line: could a tests-only delta disturb it, and how you know.
- NOT IN SCOPE: gates 447's and 449's Notes; the newly-refuses card; originate; any deploy, box or database.

## WHERE YOU WRITE
Only inside `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate451-pr2317-wallet-fix-third-check-test-delta/` (the coordinator makes it, with `_work/` and this COMMISSION.md, before launch; if it is missing, write nothing and say so in your reply): `verdict.md`, `STATUS.md`, and EVERY other file under `_work/`. **Nothing else at the top of the lane.** Prefix every scratch name with g451. Never write under `/Volumes/DevMASTER/!CODING/` (read verbs only). Run NO git command inside `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` (the seat's clone `s-u40-a` is there: cat or sed only). Run NO script in the seat's record folder. Gate 449's `_work/` is READ-ONLY: read it or `cp -c -R` from it; run nothing in place. Shell rules (hooks enforce them): no `cd`; never `rm` (`mv -n`); no shell word starting with an equals sign; never discard stderr (`cmd > out 2>&1; rc=$?`, print `$rc`); a grep that finds zero needs a positive control; every time from `date -u`, pasted. Open no file under any `4_Credentials` or `3_Access_Keys` folder (the GitHub line is the only use). No `az`, no Linear, no deploy, no mail, no at-sign character in anything you write.
GitHub is READ-ONLY (GET): `export GH_CONFIG_DIR='/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config'`, then `env -u GH_TOKEN gh api user --jq .login` must print `kksecura`; anything else: STOP and say so. Use only `env -u GH_TOKEN gh api <GET path>`. Repository `Secuura/Distributed_Secuura`. Never print a token. Job logs are a GET (`actions/jobs/<id>/logs`); if refused, NOT TESTED.
**Machine.** `cp -c -R` gate 449's `_work/g449-node24` (v24.23.0) and `_work/g449-clone` into `_work/`; run only copies; `node --version` with every count. Fetch `refs/pull/2317/head`, `refs/heads/develop`; shallow false, no promisor, no alternates (else STOP). node_modules offline only, as gate 449 did; lock sha256 at both heads. Suites ONE AT A TIME; `uptime` first; wait while load1 is 24 or more.

## THE SUBJECT (pins: re-read each before the first measurement and before the verdict; paste both `date -u` lines)
The coordinator's GitHub read as kksecura at 2026-12-08T03:14:57Z (re-read it):
- **PR 2317**, into `develop`: open, not merged, not draft, mergeable true, mergeable_state unstable; head 2ca0c055b972b5753df17790b4ddb666fc3a5d23; 4 commits (3d2466ff4d60, 2430a17fb8ef, 6170c1f2dd71, 2ca0c055b972 by 12-hex prefix, in GitHub's order); 4 files; +550 -2.
- develop tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3.
- PR body without the newline jq adds: 8459 bytes, sha256 9ce7b844fd59daee93cb1694b999bfdb56ecb48ee4ea1c6be2e5bb2fcbd8fa43.
- Check rows on that head at that read: 22; 14 success, 4 skipped, 4 failure.
- **FIRST ACT, RE-PIN RULE.** Re-read the PR head and develop's tip. If EITHER differs from the pins: STOP, write `STATUS.md` saying so (what you read, `date -u`), measure nothing further.

## THE RECORD (claims under test, never facts)
- READY mail `/private/tmp/wed_newmail/batch_20261208T023822Z.txt`; wrap mail `/private/tmp/wed_newmail/batch_20261208T024139Z.txt`.
- Record folder (READ-ONLY): `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-40th/`: `HANDOVER.md`, `evidence/r2_counts_after.txt`, `evidence/r2_mutants.txt`, `evidence/r2_cells.diff`, `evidence/r2_checks.txt`.
- The builder's claims: ONE commit, 2ca0c055 on 6170c1f2, F1 only, +21 -0, F1 sha256 beginning 060bf3ce; F1 43 cells, the pair 97, auth suite 173 files and 2584 tests, node v24.23.0; G2i 5 of 97 red, G2j 1, G2k 1 on each of 3 runs; G2m NOT re-run; body lines 50, 51, 54 changed (line 54 carries a sentence the builder says the coordinator gave: judge it like any other).
- NOT RUN, the builder's mail verbatim: "the Schemathesis, Akto, Playwright and k6 platform suites; the other services' suites; any box or database; a real wallet extension; pre-push hook legs 3, 4 and 8 (SKIPPED, local stack not up); G2m against the 97 cells (the body says so)." For each item: does the gap matter for a GO, and why.

## THE CHECKS (each answered with instrument and rc; a hole is a finding; unreachable is NOT TESTED)
**T1. The delta is one test file.** Your own `git diff --numstat 6170c1f2 2ca0c055`, against `compare/6170c1f2...2ca0c055` (GET); a perturbed copy must differ. Expected (claim): `Blockchain/Dev/services/auth/src/__tests__/wallet-key-belongs-to-address.cip8.test.ts` only, +21. Anything else, or any change to `cip8.ts` or non-test source, is a Major. sha256 of `cip8.ts` at both heads, equal. F1's sha256 at 2ca0c055 against the claimed 060bf3ce (the seat's mutant run shows F1 uncommitted then: is the measured file the pushed one?). Commit message: closing word next to a ticket id, card ids, at-signs (planted control each).
**T2. The 9 new cells, line by line.** Each: asserts what its title says (`valid` false AND the reason); flips exactly the bit and byte it names (probe printing index and mask); together they pin bits 0 to 7 of byte 13 and the two-byte case as G449-2317-1 asked; none vacuous (instrument: a mutant making the comparison always match; every new cell goes red). Does the bit 0 cell repeat an existing (j) input?
**T3. Your OWN mutants**, text from gate 449's `_work/g449_mutants.py` (G2i line 18, G2j line 19, G2k line 20, G2m line 21), landed on a scratch copy of `cip8.ts` at 2ca0c055 (marker grep, one-file diff, rc), the PR's two new files only, red cells named, restored by sha256, worktree clean:
- G2j and G2k: both must go RED (G2k three runs). A survivor is a Major.
- G2i: the control (gate 449: 3 of 88 red).
- G2m against the 97: report its result. THE COORDINATOR'S RULING, asked for by gate 449's verdict line 27: a G2m survivor (the lossy-digest class) is a NOTE here, not a Major, on gate 449's own sentence there that no finite deterministic set of cells can kill that class; its prescribed smallest change named only the per-bit and two-byte cells. Quote line 27 and table line 65 by number. If you find that sentence false (a finite deterministic cell that kills G2m), that is a Medium, with the cell. G2j and G2k are NOT covered by this ruling.
**T4. Counts at the head** on v24.23.0: F1, the pair (twice), the auth suite; files, tests, failures, rc; each difference from 43, 97, 173 and 2584 given its cause.
**T5. The body, live.** Raw `body` twice, `cmp`; bytes and sha256 against the pin. `diff` against gate 449's `_work/g449_body_raw1.md`: changed lines listed; any outside 50, 51, 54 is a finding. Each figure on them against YOUR T3 and T4. Scans, planted positive control each: closing keywords (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved) next to a ticket id (0; 2 bare ones sit inside Kam's quoted words); card ids (0); at-signs (0).
**T6. The 4 FAILED rows.** `commits/2ca0c055.../check-runs?per_page=100` at start and before the verdict: count, next page or not. Name each red row; is it also red at 6170c1f2 (fresh GET; gate 449's reds there: Akto suite (PR), Code Security Gates, k6, Playwright) and on develop's tip (known to carry red jobs; ticket KS-1148)? A red green on both: its failing line (job log GET), and can this delta cause it.

## HOW FINDINGS ARE GRADED (gate 449's grades, re-pointed; give the reason for each grade)
Major: a file in the delta beyond the one test file, any change to `cip8.ts` or non-test source, G2j or G2k surviving, a red that develop and 6170c1f2 lack, an unexplained red, a body claim contradicted by measurement. Medium: a vacuous cell, a refusing cell that does not pin its reason, a cell whose name and behaviour disagree, an unreproduced figure, a claim stronger than its evidence. Low: a stale figure. Note: anything else. A NO GO names the exact fix; a GO WITH NOTES says per note why it does not block.

## NOTE TO LOOK AT, NOT RULE
The builder's claim: its clone's config gained `core.hooksPath=.githooks` in its round 1 push, written by the hook chain. Does that touch the PR's content? (Expected no.) Say how you know.

## BUDGET
Draft `verdict.md` as you go. At about 70 percent of context stop measuring and write the verdict, untested questions under NOT TESTED. Cap: about 10 KB.

## VERDICT FORMAT
`verdict.md` line 1 EXACTLY: `PR 2317: <GO | GO WITH NOTES | NO GO> (at head <the full 40-hex head you measured, copied from origin>; tier 1)`. Paragraph two states the SCOPE: a GO means the one test gap of gate 449 is closed at this head by cells that fail when the comparison is broken, and nothing but that test file changed; on a GO the PR may merge to develop under the tested-merge rule on the coordinator's word; the gate never merges, pushes, or writes to Linear or GitHub; any deploy is a separate card with Kam. Then: pins before and after (pasted `date -u` lines), BLUF in three lines, FOUND, TESTED, HOW (instrument and rc per check), NOT TESTED, findings `G451-2317-N`, each with severity, file and line at head, smallest change, evidence class (`MEASURED AT RUNTIME`, `PROBED`, `READ ONLY`). Own headings: GATE 449'S FINDING, ONE LINE; THE DELTA; THE NEW CELLS; THE MUTANTS; CARRIED FROM GATES 447 AND 449, NOT RE-TESTED; NOT RUN BY ANYONE; ANY RED CHECK; THE HOOKSPATH NOTE; PROVENANCE (`<fact> | <source> | read <date from date -u>`); every first-attempt harness fault; every command that wrote outside your lane (expected none; name the shared npm cache if touched).
`STATUS.md`: one line, `VERDICT WRITTEN ` followed by your verdict's line 1. Then end your turn; the idle-pane wake brings the coordinator. Return a 10-line summary.

The drafter read the files below; not the live PR, body, test file or any row; ran nothing. The coordinator read this commission whole, gate 449's verdict lines 1, 18 to 28 and 65, the READY and wrap mails and the PR object; not the test file, the diff or gate 449's commission.

PROVENANCE:
- PR state, head, commits, files, +550 -2, develop tip, body, check rows | the coordinator's GitHub read as kksecura | read 2026-12-08T03:14:57Z
- Gate 449 head, G449-2317-1, G2m treatment, reds | gate 449's verdict.md | read 2026-12-08
- Mutant texts | gate 449's _work/g449_mutants.py lines 18 to 21 | read 2026-12-08
- Builder's claims, NOT RUN, hooksPath | both mails above | read 2026-12-08
- Counts, cells, mutant run | the record's evidence/r2_counts_after.txt, r2_cells.diff, r2_mutants.txt | read 2026-12-08
- Form mirrored | gate 449's COMMISSION.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:19
