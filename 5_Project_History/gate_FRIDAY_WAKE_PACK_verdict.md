GO WITH NOTES
head 7fc0974e2202532794030b5ecb30a6325a7d88b8

# Gate verdict — FRIDAY-WAKE-PACK (one independent check of one launcher change)
Checker: seat QA-FRIDAY-WAKE-PACK, 2026-12-07 (clocks from `date`). Brief: `2_Project_Files/friday/briefs_drafts/2026-12-07_wed_QA-FRIDAY-WAKE-PACK_check_brief.md`. Working record, with every command and output: `5_Project_History/STATUS_QA_FRIDAY_WAKE_PACK.md`.
SCR = `/private/tmp/claude-501/s/564370586937/scratchpad` (my harnesses, stubs, cuts and outputs; none of the lane's was run, copied or cited as proof).
L = `Launch_Wednesday.command`. BASE = `c5667fbc5ee09c40670b03bf512839e621aa2544`. Line numbers are HEAD's unless marked BASE.

## BLUF
1. **The Wednesday and Tuesday boots are unchanged.** I compared their prompts, stdout and the four WAKE_* values before and after the change. Every comparison was byte-identical (`cmp` rc 0): prompts with the pack built and not built, and the build block with STATE-friday.md present and absent and the builder at exit 0, at exit 3, missing, with a stale pack plus exit 3, and with exit 0 but no pack. The controls that must differ did differ (Friday before vs after, and a copy with one byte flipped).
2. **Friday behaves as ordered.** With no STATE-friday.md, Friday never calls the builder and prints exactly one warning line, which names the legacy read list. Her prompt opens with the notice and the reason, and the legacy read list follows it whole (condition 8 is proved below, ready to paste). With STATE and a good build she gets the pack path, which says `Become Friday:` and never "Become Wednesday". Any failed build (exit 3, a stale pack left on disk, builder missing, exit 0 with no pack) falls back to the legacy list and never points her at a pack.
3. **Every running changed line is guarded by a proof.** My proofs killed 15 of 16 one-edit mutants. The one that survived is an equivalent mutant: removing the braces at L:301 cannot change behaviour, because WAKE_FAIL is always empty for wednesday at that line. The other checks all passed: `/bin/bash -n` (3.2.57) rc 0; no "unbound variable" on any path; the backup and the revert line both `cmp`-equal to BASE's L; HEAD is not on TREE's main.
4. **Notes only. None of them blocks the change:** the dated comment line is merged into an existing line (L:289); the shared notice text (L:981-984) reads as an alarm on Friday's designed no-STATE path; lines L:712 and L:908 belong to the Wednesday seat and are recorded only; and one of the drafter's predictions was wrong (§ Against the coordinator).

## Facts (RUN; at 18:05 and re-checked at 18:13:32)
- `git -C WT rev-parse friday-wake-pack-1207` returned `7fc0974e2202532794030b5ecb30a6325a7d88b8`. `git -C WT rev-parse friday-wake-pack-1207~1` returned `c5667fbc5ee09c40670b03bf512839e621aa2544`. WT's HEAD is the same sha; the worktree is clean, on branch `friday-wake-pack-1207`.
- `git -C WT diff --stat BASE HEAD`: `Launch_Wednesday.command | 17 +-`, `Launch_Wednesday.command.pre-1207-fridaywake | 1125 +++`, 2 files, 1137 insertions, 5 deletions. The L diff is 3406 bytes.
- `git -C TREE merge-base --is-ancestor HEAD main` exits rc 1. `git branch -a --contains HEAD` lists only `friday-wake-pack-1207`.
- `git -C TREE log --oneline BASE..main -- L` is empty, so L has not moved on main.
- The last two lines of the lane STATUS are `7fc0974e2202532794030b5ecb30a6325a7d88b8` and `READY FOR QA FRIDAY-WAKE-PACK`.
- TREE `0_Brain/tasks/` holds only `STATE-wednesday.md` and `STATE-wednesday-archive.md`; there is no `STATE-friday*`.
- ADDENDUM-1's reading of the tree is confirmed at BASE: L:9 is `set -u`; BASE:293 sets `WAKE_FAIL=""` for every seat; BASE:975 prints `${WAKE_FAIL:-…}`.
- `pgrep` before every step listed only processes that are not mine: first 58352/58355, then 1158/1200 after a rotation (`Launch_Friday.command` with `--self`, and `Launch_Wednesday.command`). I left them alone.

## BLIND LIST
Started `Mon 7 Dec 2026 18:06:21 AEDT` and finished `18:07:20 AEDT`. I first opened AFTER-BLIND at `Mon 7 Dec 2026 18:07:24 AEDT` (STATUS line 64, from `date`). The full list is in STATUS § BLIND LIST, covering (a) the hunks, (b) the seat × STATE × builder values, (c) the variables and `set -u`, and (d) six attacks.
**Comparison with AFTER-BLIND and the lane STATUS.** They agree on the hunks, the values, the `set -u` reading and both notes on the notice text. They disagree in three places:
- **D1.** AFTER-BLIND §3 M1 says that changing L:297 from friday to wednesday makes Wednesday "skip its build". My blind attack 3 said she would still build. I settled it by running the mutant: wednesday got calls=1, WAKE_PACK_OK=1, a stray WAKE_FAIL and an extra warning line. My list holds; the mutant is still killed (P2, P3).
- **D2.** The lane's build-block grid (A2) had no "builder missing" cell for wednesday and tuesday; my P2 adds it, and it is equal before and after.
- **D3.** I estimated L:289 at "124 cols"; it measures 112 chars, as the drafter said.

There is no lane RUN claim that my runs contradict (A-10 does not apply).

## P1–P10 (each RUN; commands and full output are in STATUS)
- **P1. Prompt byte-identity.** wednesday OK=0 and OK=1, and tuesday OK=0 and OK=1: `cmp` rc 0 for the prompts (18981, 17630, 19326 and 19326 B) and for stdout. Each prompt holds exactly one `You are <SEAT>` line. Controls: friday OK=0 before vs after rc 1 (20403 → 21043 B); friday OK=1 rc 1 (20403 → 19686 B); the one-byte flip rc 1.
- **P2. Build block.** 36 runs over seat × STATE × {exit 0, exit 3, missing}, plus 8 extra cells. For wednesday and tuesday, stdout, WAKE_*, stderr and call count are all `cmp` rc 0 before vs after. Friday after the change: with no STATE, calls 0 and the Q3 WAKE_FAIL, with one stdout line; with STATE, exit 0 gives OK=1, exit 3 gives OK=0 with `wake_pack.py rc=3: …`, missing gives OK=0 with `… is missing at …`, a stale pack plus exit 3 gives OK=0, and exit 0 with no pack gives OK=0.
- **P3. Condition 8.** See PROOF FOR CONDITION 8 below. The legacy list follows the notice whole: the prompt after the change equals `ultrathink\n\n` + one inserted 5-line block + the remainder of the before prompt, from the same tree.
- **P4. Condition 3.** wednesday, stub at exit 3, chained. stdout is `⚠ WAKE PACK NOT BUILT — wake_pack.py rc=3: … — this boot uses the legacy read list, and the prompt says so in its first lines`. The prompt's lines 3-6 are the notice with the rc=3 reason, then `You are WEDNESDAY`, then the legacy `FIRST ACTIONS (token cost is accepted …`. Before vs after: prompt, stdout and WAKE_* all `cmp` rc 0.
- **P5. Friday's pack path** (STATE present, exit 0). `Become Wednesday` appears 0 times, against 1 in the wednesday positive control. `Become Friday:` appears once, at line 44: `2. Become Friday: read …/0_Brain/wake/WAKE-friday.md WHOLE.`. `FIRST ACTIONS (WAKE PACK boot` appears once. The wednesday pack-path prompt, chained, is `cmp` rc 0 before vs after.
- **P6.** `/bin/bash -n` returns rc 0 with no output on HEAD:L, BASE:L and WT's file (`cmp`-equal to HEAD:L). `/bin/bash --version` gives `GNU bash, version 3.2.57(1)-release (arm64-apple-darwin26)`.
- **P7. Hunk inventory** (the full table is in STATUS):

| Change | Runs for | Allowed by |
|---|---|---|
| Comment, L:285-289 | nobody | condition 1 |
| L:297 test | every seat; wednesday and tuesday evaluate only `[ "$AGENT" = "friday" ]`, which is false | condition 7 |
| L:298-299 | friday without STATE only | conditions 7, 8, 9 |
| L:301 guard | every seat; wednesday is true on the first operand, tuesday is false | condition 1, the shape ADDENDUM-1 accepted |
| L:920 guard | every seat | condition 1 |
| L:942 | wednesday and friday, on the pack path only | condition 2 |

The backup `HEAD:L.pre-1207-fridaywake` is `cmp` rc 0 against BASE:L (blob `82201b596d` = BASE's L blob).
- **P8. The revert line**, run on an SCR copy of the changed L only. `git -C TREE show HEAD -- L | patch -R -p1 -d SCR/p8 --dry-run` printed `patching file Launch_Wednesday.command` with rc 0. The real run gave rc 0. The result is `cmp` rc 0 against BASE:L.
- **P9. Mutants.** 16 one-edit mutants of the running changed lines (L:297, 298, 299, 300, 301, 920, 942, and the block moved above L:296). 15 were killed, each by at least one of P2, P3, P5, P1 or P6. M10 (L:301 braces removed) is an equivalent mutant and is named as a survivor. The comment lines were not mutated because they never execute.
- **P10.** Every harness runs under `set -u`. All 72 stderr files from P1-P5, before and after, are empty. The count of `unbound variable` is 0; the same grep on a deliberately unbound variable (positive control) counts 1.

## PROOF FOR CONDITION 8 (paste-ready; my own harness, no launcher run or sourced)
The harness is SCR/h/H.head.chain.sh. It runs HEAD's own seat case, seat-files block and build block (L:296-320), chained into the prompt region (L:610-992), under `/bin/bash` with `set -u`. The tree is `SCR/run/FRIDAY` with **no** `0_Brain/tasks/STATE-friday.md`. The stub wake_pack.py is set to exit 0, so a build would succeed if it were called.
`/bin/bash SCR/h/run.sh SCR/h/H.head.chain.sh friday no ok P3.head.friday.nostate.ok` gave rc 0, **stub calls 0**, stderr 0 B.
(i) stdout, whole:
```
⚠ WAKE PACK NOT BUILT — no pack built: SCR/run/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin) — legacy read list this boot
```
(ii) the prompt's first lines:
```
ultrathink

🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. READ THIS BEFORE ANYTHING ELSE.
The wake pack was NOT built or could not be used. Why: no pack built: SCR/run/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)
THIS BOOT IS ON THE LEGACY READ LIST below (the whole reads). That list is unchanged and complete; nothing below refers to a pack.
YOUR FIRST ACT, before the read list: tell Kam on the panel (2_Project_Files/tools/chat_reply.sh) in one short message that the wake pack failed at this launch and why; write the same line in the boot note; then fix it or raise a ticket for it. 'python3 2_Project_Files/wake/wake_pack.py --seat friday' prints the fault and writes nothing while it fails.

You are FRIDAY, launched at 'SCR/run/FRIDAY'. DevMASTER workspace is mounted.
```
(iii) The legacy list follows whole: `legacy whole after the notice: True | inserted lines: 5`.
The wednesday prompt is byte-identical before and after: see P1 (OK=0 and OK=1, `cmp` rc 0) and P4.

## The nine conditions
1. **Met.** The only lines that the Wednesday and Tuesday paths run and that changed are the L:297 test (allowed by condition 7), the L:301 guard (wednesday-or-friday plus the Q3 term ADDENDUM-1 accepted) and the L:920 guard. On the Wednesday pack path, L:942 also runs and is byte-identical (condition 2). The comment is L:285-289. Proofs: P7, P1, P2.
2. **Met.** L:942 uses `${AGENT_NAME}`, set from the seat at L:66-68. The wednesday OK=1 prompt is `cmp` rc 0 (P1) and Friday's pack path never says "Become Wednesday" (P5).
3. **Met.** wednesday and tuesday × OK 0/1 are `cmp` rc 0, and the controls that can fail did differ (P1). `bash -n` under 3.2.57 is rc 0 (P6). The wednesday forced-fail run prints the loud first lines, then the legacy prompt (P4).
4. **Met, as far as this check reaches.** HEAD is on its own branch `friday-wake-pack-1207` in WT. The backup sits beside L and is `cmp`-equal to BASE's L. HEAD is not on TREE's main. The mails and the merge are Friday's acts and are not checked here.
5. **Not checked here.** It is Friday's act. The patch -R line Friday will send is proved in P8.
6. **Met.** A failed Friday build (exit 3, a stale pack on disk plus exit 3, builder missing, exit 0 with no pack) gives WAKE_PACK_OK=0, the notice and the legacy list whole; the prompt never says `FIRST ACTIONS (WAKE PACK boot` (P2, A-4 runs in STATUS § P5).
7. **Met.** The new block L:297-300 is one `if` whose first test is `[ "$AGENT" = "friday" ]`. It sits after L:296 (`WAKE_FAIL=""`). Wednesday's output is identical before and after in every cell (P2). Mutant M16 (block moved above the reset) is killed by P2 and P3.
8. **Met.** See the proof above.
9. **Met.** A no-STATE Friday boot prints exactly one stdout line, L:299, which ends `legacy read list this boot`; L:319 is inside the skipped block and is not printed (P2, P3). Mutants M05 (line deleted) and M06 (words dropped) are killed by P3.

## Findings against the lane (none blocking)
- **N1 (Note), L:289.** R2 step 4(e) ordered "one dated line". The lane appended the old continuation "The pack is ONE generated" to that dated line, so it is 112 characters, against about 95 for its neighbours. Reproduce with `git -C WT show HEAD:L | sed -n 289p`. Fix, optional, at any later edit: move "The pack is ONE generated" to the start of L:290. This is wording only and nothing executes it.
- **N2 (Note, pre-existing text, not the lane's), L:981-984.** Friday's designed no-STATE path gets the shared notice "THE WAKE PACK FAILED … YOUR FIRST ACT … tell Kam on the panel … then fix it or raise a ticket". Its last sentence ("'python3 …wake_pack.py --seat friday' prints the fault and writes nothing while it fails") is, by the lane's reading of wake_pack.py:256-273, false for no-STATE: the builder would build from the pickup. I did not verify that by running it; the builder is out of scope. The Why line does name the real fix, so the boot is not misled about what to do, but every no-STATE Friday boot will page Kam. Condition 1 forbids changing this text in this lane. Fix: none here. See the coordinator section.
- **N3 (record, not graded).** BASE:705 (L:712) still says "2. Become Wednesday: read …persona.md" in the legacy list, which every Friday fallback boot reads. BASE:901 (L:908), "WEDNESDAY SEAT ONLY", is now stale for Friday. Both lines belong to the Wednesday seat.
- **N4 (Note).** When a Friday build fails with STATE present, WAKE_PACK still holds the pack path while WAKE_PACK_OK=0. This is the same as Wednesday's BASE behaviour, and the fallback prompt does not use it: `WAKE-friday.md` appears only inside the Why line for the exit-0-no-pack case (A-4 runs).

## Against the coordinator (apart)
- AFTER-BLIND §3 M1 predicted that Wednesday "skips its build" under the L:297 friday→wednesday mutant. In my run she does not skip it: she builds, and gets a stray WAKE_FAIL and an extra echo line (D1). The mutant is still killed. Only the stated reason was wrong.
- AFTER-BLIND's "RULED BY THE COORDINATOR ON SUBSTANCE" section is empty, as is the brief's own "RULED BY THE COORDINATOR". I treated the drafter's four "for Friday to rule" items as proposals. My ratings match them: N1 is a Note, N2 is a Note, the lane's scratch `handover.sh write` is recorded with no rating (TREE has no STATE-friday file), and I did not mutate comment lines.
- For Friday to decide, not this gate: until Friday writes her first STATE block, every Friday boot carries the 🔴 FAILED notice and an instruction to page Kam (N2). Write the first STATE block soon after the merge, or accept that noise. That depends on the lane STATUS finding that `seed --from-legacy` would drop sections, so the block is written by hand.
- A-9 reading: I counted M10 as a named equivalent survivor, not an A-9 failure, because no input can tell it from HEAD. If Friday reads A-9 strictly, that alone would turn this into a NO GO on a mutant that cannot be killed; I flag it here for that ruling.

## NOT CHECKED
- Condition 5 and the mails, the merge and the push: Friday's acts.
- The pack builder (`wake_pack.py`), doctor, the tests suite (including the lane's P07 false-PASS report, AFTER-BLIND §4) and the handover tool: all outside this gate's closed scope. N2's claim about the builder's no-STATE behaviour therefore rests on the lane's READ, not on my run.
- Rotation paths (`--self`/`--dead`): not part of P1-P10. By reading only, `Launch_Friday.command:42` exports `WED_AGENT="friday"`, and the change does not read SEAT_ROTATION.
- The real `hostname`, `python3` builder and `tail` are stubbed or redirected in my harnesses. That is by design: no launcher is ever run.

VERDICT GO FRIDAY-WAKE-PACK
