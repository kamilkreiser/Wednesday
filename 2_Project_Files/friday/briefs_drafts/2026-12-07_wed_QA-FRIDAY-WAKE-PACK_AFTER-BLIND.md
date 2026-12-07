AFTER-BLIND FILE for the QA-FRIDAY-WAKE-PACK check. Do NOT read before your BLIND LIST is in STATUS. Write in STATUS the `date` when you first opened this file.

HEAD `7fc0974e2202532794030b5ecb30a6325a7d88b8`, BASE `c5667fbc5ee09c40670b03bf512839e621aa2544`. L = `Launch_Wednesday.command`. Everything below is the drafter's: readings and questions, none a finding until your runs show it. READ = seen at the cited path:line (HEAD's L in WT, which `cmp` equal to `git show HEAD:L`, RUN by the drafter); REASONED = inferred. The drafter ran read verbs only: `git log/rev-parse/diff/show/merge-base/branch`, `cmp`, `awk` prints, `ls`, `pgrep`. Nothing built, run or patched.

## 1. The earlier read of the lane brief: things to attack
That read found five blockers in the draft before R2 (`BD/2026-12-07_wed_FRIDAY-WAKE-PACK_brief_second-read_findings.md`). R2 says it fixed each; attack whether HEAD shows the fix.
- **B1, the Q3 test as a new line Wednesday runs.** The only shape that keeps her path is a friday-only block after the WAKE_FAIL reset plus `{ friday && -z WAKE_FAIL; }` in the guard. Attack: is the block after the reset (L:296 then L:297, READ)? Does a wednesday run evaluate anything inside it? Move it above L:296 in a mutant: the reset then wipes the reason and a no-STATE friday enters the build (condition 7).
- **B2, "Become Wednesday" on the pack path.** L:942 now `Become ${AGENT_NAME}:` (READ); AGENT_NAME from L:66-68 (READ). Attack: AGENT_NAME must come from each version's own seat case in your harness; `run_tests.py:817` sets only AGENT_UPPER (READ), so a harness built on it alone trips `set -u` or proves nothing.
- **B3, condition 6.** Friday over budget must fall to legacy. L:307 accepts a pack only on rc 0 AND `-s` (READ). Attack: stub exit 3 with a good pack LEFT ON DISK from an earlier run: the prompt must still be legacy.
- **B4, a proof blind to the build block.** A prompt-only harness starts at `SEAT_HOST=` (L:610, READ) and cannot see L:297-301. Your P2 must cut from L:296.
- **B5, the merge path.** Not yours beyond facts: HEAD is not an ancestor of TREE's main (drafter RUN: `merge-base --is-ancestor` rc 1; `branch -a --contains` lists only `friday-wake-pack-1207`).
- Fixes still worth a look: F4 (the tests suite patches PROPOSED hunks, `run_tests.py:849-850`, so it cannot fail for this lane); F9 (the revert line, your P8).

## 2. The drafter's reading of the diff (four hunks, +12 −5; diff 3406 bytes, RUN)
- **Hunk 1, comment, L:284-295.** BASE :285-286 replaced by L:285-288 and a dated line L:289. READ. L:289 is the dated note AND the old text "The pack is ONE generated" on one line (112 characters, `awk length`, RUN): not a separate dated line as the lane brief's 4(e) worded it. Cosmetic.
- **Hunk 2, L:297-301.** L:297 `if [ "$AGENT" = "friday" ] && [ ! -f "$BRAIN_DIR/tasks/STATE-friday.md" ]; then`; L:298 sets WAKE_FAIL; L:299 echoes `⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — legacy read list this boot`; L:300 `fi`; L:301 the widened guard as the brief's 4(b). READ. For wednesday: L:297's first test false, `&&` stops; L:301's first test true, `||` stops. For tuesday: both false. REASONED.
- **Hunk 3, L:920** `if [ "$AGENT" = "wednesday" ] || [ "$AGENT" = "friday" ]; then`. READ.
- **Hunk 4, L:942** `Become ${AGENT_NAME}:` with the rest of the line unchanged. READ. For wednesday the expansion is "Wednesday" (L:66), so the bytes match BASE. REASONED.
- **Backup** `L.pre-1207-fridaywake` in HEAD, `cmp` equal to `BASE:L` (RUN, rc 0).
- **set -u** (L:9, READ): the changed lines read AGENT, BRAIN_DIR, WAKE_FAIL (set L:296), AGENT_NAME (set for all three seats, else exit at L:69). REASONED: no unbound path.
- **What Friday newly runs** (REASONED): with STATE, `wake_pack.py --seat friday` at every launch (L:305), then the pack prompt including L:958-960 (the "NO STATE FILE YET" sentence, now unreachable for friday, since no-STATE never builds) and L:965 ("nothing is added to ${PICKUP_FILE} any more", which names NEXT-PICKUP-FRIDAY.md); without STATE or on failure, the notice L:981-985.
- **The notice's last sentence (L:984)** tells a no-STATE friday that `wake_pack.py --seat friday` "prints the fault and writes nothing while it fails". REASONED from the lane STATUS :27 and :97: with no STATE the builder falls back to the pickup and builds, so the sentence is false for that case. Pre-existing text Wednesday also runs; not this lane's to change. Note at most.
- **L:908 comment** ("WEDNESDAY SEAT ONLY") is now stale for Friday. READ. Out of scope (section 5).

## 3. Attacks the drafter proposes (mutants, one edit each, on lines that run)
- M1 L:297 `"friday"` → `"wednesday"`: a wednesday tree without STATE-friday.md gets WAKE_FAIL and skips its build (P2 wednesday red).
- M2 L:297 drop the `!`: friday with STATE gets the fail, without STATE builds (P2, P3).
- M3 L:298 deleted: a no-STATE friday enters the build; with the exit-0 stub she boots on a pack without STATE (P3).
- M4 L:299 deleted: no warning line (condition 9, P3).
- M5 L:301 `-z` → `-n`: inverts the friday build (P2).
- M6 L:920 back to wednesday only: friday's notice and pack path vanish (P3, P5).
- M7 L:942 `${AGENT_NAME}` → `${AGENT_UPPER}`: wednesday OK=1 differs (P1). `Wednesday` literal: P5.
- M8 block L:297-300 moved above L:296 (condition 7).
If a proof stays green on M3 with the exit-0 stub, your P3 is not chained to the build block.

## 4. The lane STATUS read against the diff (`/Volumes/Laptop-DEV/FRIDAY/5_Project_History/STATUS_FRIDAY_WAKE_PACK.md`)
- :60 "Plus one dated line": the diff merges it into an existing comment line (section 2). Wording, not code.
- :146 the lane ran TREE's `handover.sh write --stdin` with the `HANDOVER_TREE` seam into its own scratch tree. The lane brief forbade a seat-resolving writer in WT; TREE's tool with a temp-only seam is not named either way. Record what the lane says; check that TREE has no `STATE-friday*` (drafter: `ls 0_Brain/tasks/` lists only `STATE-wednesday.md` and its archive, RUN).
- :143 claims tests P07 turned green FALSELY (a stale proposal diff applied twice to AFTER). Not a lane fault; if time allows, `patch --dry-run` the proposal named there onto an SCR copy of AFTER and of BASE and report.
- :19 two live processes ran L from TREE during the lane's work. At the drafter's read `pgrep -fl 'Launch_Wednesday|Launch_Friday'` printed nothing.
- Every other number the drafter compared (BASE, HEAD, 3406 bytes, +12 −5, backup equal, guard and prompt line numbers) matches what the drafter ran or read.

## 5. Out of scope: kept by the Wednesday seat
BASE :705 (HEAD L:712) "2. Become Wednesday: read …persona.md" in the LEGACY list, which a Friday fallback boot still reads; BASE :901 (HEAD L:908) "WEDNESDAY SEAT ONLY" comment. Record them if seen; grade neither.

## 6. The nine conditions, by the drafter's reading (REASONED unless marked)
1 met on the reading that 7 and 2 allow L:297 and L:942; the guard at L:301 is more than wednesday-or-friday, as ADDENDUM-1 accepted. 2 met (L:942). 3 open to your P1, P4, P6. 4 met as far as a read can see (branch, backup RUN equal, not on main RUN). 5 Friday's act. 6 met on L:307. 7 met (L:296-300). 8 open to your P3. 9 met on L:299 and L:319 inside the skipped block (READ).

## FOR FRIDAY TO RULE (substance)
1. L:289's merged dated line: Note, not a fault. Drafter: Note.
2. L:984's sentence false for the no-STATE case: Note against the launcher's pre-existing text, not the lane. Drafter: Note.
3. The lane's scratch `handover.sh write`: recorded, no rating, if TREE has no STATE-friday file. Drafter: yes.
4. A mutant on a comment line: not required. Drafter: yes.

## RULED BY THE COORDINATOR ON SUBSTANCE
