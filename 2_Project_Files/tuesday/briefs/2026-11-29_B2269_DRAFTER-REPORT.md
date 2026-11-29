STARTABLE: YES, once pull request 271 is merged and Tuesday stamps `<<NEW-MAIN>>` and `<<STAMP-CLOCK>>` (every slot is open; the kit's REFUSE 4(a) stops a seat if main is still e98b6fd9).

# B2269 DRAFTER REPORT - seat N194, the counts merge of lane L4 (kit `2026-11-29_B2269_SEAT-N194_nexusai-l4-counts-merge.md`)

Drafted by an in-session READ-ONLY drafter (Sonnet) under the commission `2026-11-29_B2269_NEXUSAI-N193-COUNTS-MERGE-KIT_COMMISSION.md`, `DRAFTER_RULES.md`, kit B2257 (whole), the two landing texts (whole) and kit B2181 (whole; the precedent for this exact job). First `date` 23:49:51 AEDT, last `date` before this file 23:59:30 AEDT.

## BLUF
- **The kit:** merge the new main into `b2257/l4-rd1046-rd249` (K `741b24b4`) in `worktrees/b2269-merge` (slot 18, band 31520 to 32159), resolve the counts conflict only by the project's own `--update-counts` (scaffold: main's own file written by git so the command can parse it; named a limit), ONE merge commit, a plain verify at it, ONE fast-forward push. Two lock acquisitions (`b2269-linux-update` mid-merge, `b2269-verify-plain`). PREDICTED pair 6668 / 424 (6659 / 422 + 9 / 2); a different pair is a STOP naming both.
- **Dry-run on a stand-in for the new main** (pull request 271 is still open; main still e98b6fd9): the merge conflicts in the counts file ONLY; the frozen checker printed `conflicts PASS`, `counts` FAIL on main's file alone then PASS, `post` 24 OK / 0 FAIL / `PASS`, each with a control that fires. The merge commit's own diff (`git diff-tree --cc`) is the counts file only; against the new main the five L4 paths with B2265's numstat; against K the six L3 paths.
- **Delta-reader instructions** are in the kit (WHAT THE GATE READS): G2 (line 109), read `git show --cc`, then the two path sets (they restate B2265's and B2268's graded diffs), blobs equal to K's, counts `3 3` against both parents, the two verifies.
- **Not run by the drafter:** jest, npm, the project's `--update-counts`, the lock, a real PR 271 merge commit, CodeQL. The pair is arithmetic. The frozen tools ran only on a stand-in merge with a hand-set pair.
- Kit 55881 bytes, sidecar 17631 bytes (`wc -c` at 23:59:30); `stamp_check.py <kit>` exits 0 (159 claims, 159 measured or classified). Frozen folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s343/d2269/frozen/` (7 files).

## FACTS RE-MEASURED (instrument; control)
1. Main `e98b6fd984bf7eaaf55fa0302dac222b5e6ee5f3` (`gh api -X GET .../git/ref/heads/main`, 23:49:51 and 23:57:57). Pull request 271 open, `merged` false (`pulls/271 --jq`). Open PRs `[[271,"b2256/l3-rd1038"]]`. `matching-refs/heads/b2257` one ref at `741b24b4` (control `records` 58).
2. Counts at `e98b6fd9` 6655/421, `2a4f284a` 6659/422, K 6664/423 (`gh api -X GET contents/...json?ref=<sha>` raw); `_why` identical. K~1 `8215765b`, K~2 `f5771f91`, K~3 `e98b6fd9`.
3. Simulated merge (scratch clone `proto/`; stand-in = `git commit-tree` of `2a4f284a`'s tree with parents e98b6fd9, 2a4f284a): rc 1, one unmerged path; stages 1/2/3 blobs `1fca3963` / `257dddf0` / `b5e2fdfc`; `diff-tree --cc` counts only; numstat vs stand-in 9/2, 156/0, 167/0, 85/3, 3/3; vs K 82/0, 3/3, 7/0, 3/0, 1/1, 0/1; `rev-list --count <stand-in>..HEAD` 4.
4. `verify-suite.sh` blob `eb9731f5...` at K and e98b6fd9 (`rev-parse`); expectation read lines 233 to 258 and `--update-counts` write 320 to 335 read from the file at e98b6fd9 (`gh api` raw into scratch).
5. Live lock sha256 `46ee8841...f9b3`, 572 lines, HELD by `b2251-measure3` (owner file) with three verify children at 23:50; the kit waits in the FIFO (it names the holder and never touches it).
6. Slot 18 (31520 to 32159) by the helper's rule; control `b2257-nodot/lane` 10 and `b2252-nodot/run` 3. The band appears only in B2181's kit (a finished seat); `lsof` printed nothing (control 24 listeners). Live pane `Datasec/NexusAI-N190` only. N194 free (1 file, the commission; control N193 11).
7. Model rows: C2 line 92 and G2 line 109 (phrases `grep -c -F` 1 each); `claude-sonnet-5-5` at `models_latest.json` line 23; NexusAI `CLAUDE.md` model words 0 (control 5); CLARIFICATIONS line 2067 "Never squash, never rebase" count 1.
8. gitleaks 8.30.1 over the simulated `git diff K HEAD`: `no leaks found`; planted pair: `leaks found: 2`.
9. N193's real logs (read-only): update run line 6 `tests=6655 suites=421`, 423 PASS lines, `EADDRINUSE` 0, 1391 s; plain 1407 s; wrappers `run-b2257-*.sh` read; my two frozen wrappers differ from them in 8 lines each, `bash -n` rc 0.

## D-DECISIONS (the drafter's, in the kit)
- D-1 One merge commit that carries the regenerated counts (as B2181), not a merge commit plus a separate counts commit: the landing texts say "a MERGE commit ... regenerates ... commits"; one commit gives a delta reader one place to look and `diff-tree --cc` proves it is the counts file only.
- D-2 The counts file is made parseable by `git show <new main>:scripts/verify-expected-counts.json` (as B2181 did and READY'd), because the command parses the file before it writes. Named a LIMIT in the kit; `merge2269.py counts` proves the file differs from main's in `_updated`, `tests`, `suites` only.
- D-3 The merge tree is also the jest tree: `worktrees/b2269-merge` (dot-free; slot 18). The update run is mid-merge (as B2181's, which READY'd); the plain verify runs at the committed head in the same tree.
- D-4 Frozen: `merge2269.py` (conflicts, counts, post), `fill2269.py`, `msg-M.txt`, two wrappers (N193's with 8 substituted lines), `v2133.sh` and `names2252.py` byte for byte. Wrappers frozen too so a Sonnet seat does not retype lock lines.
- D-5 No local CodeQL and no second tree (Q-5): the merge adds no product byte neither parent had; both heads' CodeQL was read by the earlier gates; hosted CodeQL runs on the PR.
- D-6 Exactly two acquisitions (update, plain). The lock is the LIVE one (46ee8841...), waited for in its FIFO; the kit reads its sha256 at Step 0, Step 1 and before each acquisition and STOPs on a change before an acquisition.

## Q-QUESTIONS FOR TUESDAY (each with a default; none is STOP-class for the drafter; Q-2 is STOP-class FOR THE SEAT)
- **Q-1** Sonnet builder (row C2, line 92) and a G2 delta gate (line 109), round 1 of 2. Default: yes.
- **Q-2 (STOP-class for the seat)** A pair other than 6668 / 424 stops before the commit naming both. Default: yes. (If PR 271's merge commit carries a pair other than 6659 / 422, REFUSE 5 stops the seat at Step 1b for the same reason.)
- **Q-3** The counts scaffold: main's own file written by git, numbers by the project command, proven by `merge2269.py counts`. Default: yes (precedent B2181). Alternative: none without hand editing, which the commission forbids.
- **Q-4** A main that moved after the new main but not in the property's paths (HOLD 20) does not stop the push; a move of the counts file, the L4 five paths or the other listed paths stops it. Default: yes.
- **Q-5** No local CodeQL at the merged head. Default: yes (see D-5). Alternative: one `pr_codeql_check.sh` run (a few minutes, seat-local lock) if Tuesday wants a third reading; it would add a step and a 4-line edit.
- **Q-6** Hard stop: about 70 minutes of work plus any wait for N190's holder (until about 00:30 by its own wrapper). Default: 02:30 AEDT 2026-11-30 if stamped near 00:10; Tuesday sets the clock.
- **Q-7 (for the landing, not the seat)** `compare` and the pin: after the push the head is a NEW pin; the gate and PR use M2. Landing order stays: pull request 271 first, then this branch.

## UNMEASURED
Pull request 271's merge commit (its parents and tree: PREDICTED e98b6fd9 + 2a4f284a, tree = 2a4f284a's); the project's `--update-counts` on the merge tree (and so the pair 6668 / 424); jest on the combined tree (rd1038 with the L4 cells never ran together); the live lock under a real wait with N190's replacement; real Linux; the seat's clone, `npm ci` and push; the hosted build and CodeQL of the PR.

## Chain inputs (each from an EARLIER step or existing at drafting)
Step 0 read: kit, frozen folder, drafter report, landing texts, N193 STATUS (exist). Step 1 clone and BASE: project checkout, origin (exist). Step 1b checks: the clone at K and NM; frozen files (Step 0). Tree: clone and `npm ci` (Step 1). Step 2 merge: tree, clone's NM and K. Step 3 mainfile: step 2. Step 4 wrappers: frozen copies (Step 0), N193's wrappers (exist). Step 5 update run: steps 3 and 4. Step 6 commit: step 5. Step 7 static: step 6. Step 9 plain: step 6. Step 11 last look: Step 1. Push: 6 to 11.

## Outside-the-fences disclosure
- I wrote one stray file outside my scratch: `/tmp/dummy_unused` (189 bytes, output of a `git merge` in my scratch clone redirected there by mistake at 23:50). It holds only the merge's own output text. I did not delete it (never delete); Tuesday may remove it.
- I ran `git clone --no-hardlinks --no-checkout` FROM `.tools/b2257/clone` INTO my scratch (a read of that repo) and `git fetch` of one sha from `.tools/b2256/clone` INTO my scratch clone; both are read-only to the source repos; no write verb touched any project folder. `git config` lengths were read from `.tools/b2257/clone` and `.tools/b2139/clone`.
- A leftover `.measured.new` scratch file was moved from `briefs/` into my scratch (`measured.new.moved`), not deleted.
- No jest, npm, lock, gh write, PR, card, mail or Jira. `gh` was `-X GET` only under the NexusAI `GH_CONFIG_DIR`.
