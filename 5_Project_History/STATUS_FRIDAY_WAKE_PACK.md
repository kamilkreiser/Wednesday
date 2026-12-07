READY — Friday's pack MEASURED UNDER budget today (143,039 B, ~35,760 of 60,000 tokens, rc 0); edit committed on branch friday-wake-pack-1207, no push; ADDENDUM-1 applied (conditions 7, 8, 9 met; section "## ADDENDUM-1").
# STATUS — FRIDAY-WAKE-PACK (brief R2 + ADDENDUM-1), 2026-12-07

Clocks from `date`. Started Mon 7 Dec 2026 17:46:47 AEDT; this file written 17:56:11 AEDT.
Claim marks: RUN = command run, output shown or in SCR; READ (path:line) = read in the file; REASONED = inference.
SCR = `/private/tmp/claude-501/s/552104817990/scratchpad` (every harness, stub and output named below is there).
WT = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/worktrees/friday-wake-pack/FRIDAY`.

## For Friday's mails (Proof F)
- BASE (WT HEAD at step 0): `c5667fbc5ee09c40670b03bf512839e621aa2544`
- HEAD (branch friday-wake-pack-1207): **`7fc0974e2202532794030b5ecb30a6325a7d88b8`**
- Diff bytes: `git -C WT diff BASE HEAD -- Launch_Wednesday.command | wc -c` → **3406** (RUN)
- Revert line: `git -C '/Volumes/Laptop-DEV/FRIDAY' show 7fc0974e2202532794030b5ecb30a6325a7d88b8 -- Launch_Wednesday.command | patch -R -p1 -d '/Volumes/Laptop-DEV/FRIDAY'`
- Proved (RUN), on an SCR copy of AFTER (`SCR/F/`): `--dry-run` rc 0 "patching file Launch_Wednesday.command"; real rc 0; `cmp SCR/F/Launch_Wednesday.command SCR/F/BASE.command` rc 0. That is, the result equals BASE's launcher byte for byte.
- Backup beside the launcher (in the commit): `Launch_Wednesday.command.pre-1207-fridaywake`, made with `cp -p` before any edit; `cmp` against the original rc 0 (RUN); and `cmp SCR/h/BEFORE.command WT/...pre-1207-fridaywake` rc 0 (RUN).
- Commit: 2 files, the launcher (+12 −5) and its backup (new). Nothing reached main. No push, no mail, no merge.

## pgrep record (before every tool-running step)
The same two processes every time, 17:46:47 → 17:55:24 (RUN): `58352 zsh -c SEAT_ROTATION=--self bash ".../Launch_Friday.command" ...` and `58355 bash /Volumes/Laptop-DEV/FRIDAY/Launch_Wednesday.command`. These are the live Friday seat that launched me, not mine. No `wake_pack.py` or `handover_core.py` process was ever listed outside my own runs.

## Step 0 (RUN)
Worktree added on new branch `friday-wake-pack-1207` from HEAD. `2_Project_Files/worktrees/` is gitignored (`.gitignore:67`). BASE as above.

## Step 1: reads (READ). WT's numbers match the brief.
- Guards: `Launch_Wednesday.command:294` and `:913` (BASE). Blocks close at `:313` and `:984`. Comment `:284-292`. AGENT_NAME is set at `:66-68`. Prompt read list `:703-743`; "Become Wednesday" (legacy) `:705`; pack-path "Become Wednesday" `:935`; stale comment `:901`; `nothing is added to ${PICKUP_FILE}` `:958`. Model/launch tail `:1110-1125`.
- ADDENDUM-1 claims confirmed in WT (READ): line 9 is `set -u`; line 293 sets `WAKE_FAIL=""` for every seat (before any seat test); line 975 prints `${WAKE_FAIL:-no reason was recorded}`. **No difference from the Wednesday seat's read.**
- `wake_pack.py`: default budget 60,000 tokens (bytes/4). Over budget gives rc 3 and writes nothing (`:521-535`). With no STATE it falls back to the legacy pickup's FIRST `## ` block (`:256-273`). With STATE it runs `handover_core.check_faults`, the same check `handover.sh check` runs (`:238-255`).
- `handover.sh` seat from the tree via `tools/seat_note.sh`; cap 10000 (`:23`, `:112`); `--where` and dry `seed --from-legacy` write nothing (`:12-14`).
- `run_tests.py:811-960`: the P group patches the PROPOSED hunks into a harness. Only the seat-files block and the prompt region come from the live launcher (`:831-839`, `LAUNCHER` = `REAL_ROOT/Launch_Wednesday.command` = WT's launcher, `:29`).

## Step 2: MEASURE FIRST (condition 6)
**(a) (RUN), 17:48:16:** `python3 TREE/2_Project_Files/wake/wake_pack.py --seat friday --out SCR/WAKE-friday.now.md` → **rc 0**; last line `.../WAKE-friday.now.md  bytes: 143039  ~tokens: 35760 of 60000  state: legacy pickup, first block only  grants: the whole register, 90 rows  ledger rows: 18`; `wc -c` 143039. **Under budget; 4(d) does not apply.**
Per part (manifest): a identity 9,944 B · b rules 10,498 · c state (pickup first block) 1,821 · **d grants 111,007 (27,752 tok, 78% of the pack)** · e ledger 7,390 · f pointers 642 · headings 1,737.

**(b) Which figure holds, and why the two differ:**
- **142,356 B (the draft run on TREE) holds in kind.** Today's rerun gives 143,039 B. The +683 B is source growth between the two runs: the pickup is committed through the day (13,779 B at 17:47, 15,024 B at 17:50, `git log`, RUN), and the grants register grew (107,119 B at 05:32 → 110,363 B at 16:43, `git show`, RUN). REASONED for the exact split; the direction is RUN.
- **242,006 B is the pre-cut pickup. Hypothesis CONFIRMED (RUN).** I copied TREE's pack sources to `SCR/root/FRIDAY/` with `NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock` (110,215 B) as the pickup, then ran `wake_pack.py --root SCR/root/FRIDAY --out SCR/WAKE-friday.precut.md` → **rc 3, nothing written**: "would be 247843 bytes, ~61961 tokens; the budget is 60000 tokens (over by ~1961)". Part c (the pickup's FIRST block) was **106,620 B** there, against 1,821 B today. The old file was one giant first block, and the cut at 13:58 is what brought the pack under budget.
- Control for the copy (RUN): the same SCR copy with today's pickup (`SCR/rootctl/FRIDAY`) gives 143,039 B, rc 0. `diff` against (a) differs ONLY on line 4, the `generated:` timestamp.
- 247,843 − 242,006 = 5,837 B. This residual is source growth since the earlier mail (grants +3,244 B since 05:32 alone). REASONED; not re-run, because the earlier mail's moment is unknown to me.
- **Margin today:** ~24,240 tokens (~97 KB) of headroom, and 78% of the pack is the grants register, which grows. A Friday pack goes over budget again if the register passes about 208 KB, or if a STATE block plus register outgrow it. Condition 6 covers that case (Proof E2).

**(c) (RUN), 17:48:52, once:** `bash TREE/2_Project_Files/wake/wake_census.sh --seat friday --pack SCR/WAKE-friday.now.md` → rc 0. BEFORE (legacy boot) 1,262,510 B / ~315,628 tok without conflict copies (1,386,701 with them). The largest items are INDEX.md 231,912, entries/ 391,930, today's daily note 320,150, the rules card 117,651 and grants 110,363. AFTER: pack 143,039 B; pack + rules files + week instruction + two daily notes 620,127 B (~155,032 tok); with earlier notes on demand 163,731 B (~40,933 tok). Headline: **50.8% less** against the lower BEFORE. The census wrote nothing (`git status` afterwards showed only this STATUS file, RUN).

**(d)** Not triggered: (a) was under budget.

## Step 3: BASELINE (RUN), 17:48:59 → 17:50:13
`WAKE_TEST_SCRATCH=SCR/tscratch_before bash WT/2_Project_Files/wake/tests/run.sh > SCR/tests.before 2>&1` → rc 1, **checks: 192 passed, 7 failed, 199 total**. I set WAKE_TEST_SCRATCH so the scratch stays in SCR; nothing else changed.
The 7 pre-existing reds, recorded and not fixed: P05, P07, P10, P11, P13, P14, P14b. Each is a "the proposal is not yet applied" check, and the proposals HAVE been applied to the live files since (for example, P07 says "Reversed (or previously applied) patch detected!"). REASONED from their messages.

## Step 4: THE EDIT (RUN; diff in full at `SCR/edit.diff`)
- (a) After the line that resets WAKE_FAIL (BASE `:293`, AFTER `:296`), new AFTER `:297-300`:
  ```
  if [ "$AGENT" = "friday" ] && [ ! -f "$BRAIN_DIR/tasks/STATE-friday.md" ]; then
    WAKE_FAIL="no pack built: $BRAIN_DIR/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)"
    echo "⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — legacy read list this boot"
  fi
  ```
- (c) BASE `:913` → AFTER `:920`: `if [ "$AGENT" = "wednesday" ] || [ "$AGENT" = "friday" ]; then`
- (d) BASE `:935` → AFTER `:942`: `2. Become ${AGENT_NAME}: read ${WAKE_PACK} WHOLE. ...` (rest unchanged).
- (e) Comment BASE `:285-286` corrected to "WEDNESDAY AND FRIDAY SEATS: Tuesday's boot does not change, and every command added here sits inside a test on AGENT = wednesday or AGENT = friday. Friday builds a pack only when 0_Brain/tasks/STATE-friday.md exists; without it she boots on the legacy read list, the reason in her prompt's first lines." Plus one dated line: `# 2026-12-07: Friday added (Kam, card wed-friday-boot-half-the-window-1207, option a).` The date comes from `date +%F`.
- No other line changed: `git diff --stat` shows 12 insertions, 5 deletions, all in the four hunks above (RUN).

### THE FIRST GUARD LINE: the one place the guard is more than wednesday-or-friday (4b)
BASE `:294` `if [ "$AGENT" = "wednesday" ]; then` → AFTER `:301`:
`if [ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }; then`
It carries the Q3 test: friday enters the build ONLY when 4(a) left WAKE_FAIL empty, which means STATE exists. For wednesday the first test is true and `||` short-circuits, so the brace group is never evaluated. Her path through the block is the BASE path. For tuesday both tests are false, so the block is skipped as before. REASONED, then shown by Proof A2: wednesday and tuesday BEFORE = AFTER, with and without STATE, build ok and rc 3. The Wednesday seat has accepted this shape (ADDENDUM-1).

## ADDENDUM-1 (the Wednesday seat's conditions 7, 8, 9)
- **7: met (READ, AFTER `:296-301`).** The new block is ONE `if` whose first test is `[ "$AGENT" = "friday" ]`. Everything inside (`:298-299`) runs only when that test and the STATE test both pass. It sits at `:297`, AFTER `:296` (`WAKE_PACK_OK=0; WAKE_PACK=""; WAKE_SUMMARY=""; WAKE_FAIL=""`), so the reset cannot wipe the reason. A wednesday boot evaluates `[ "$AGENT" = "friday" ]` (false), and `&&` short-circuits, so the STATE test and the body are not run. Proof A2: wednesday stdout, WAKE_* values and prompt are BEFORE = AFTER in all four modes.
- **9: met (READ AFTER `:301-320`, RUN in A2).** The pre-existing warning (BASE `:312`, AFTER `:319`) sits inside the guarded build block, which a friday boot without STATE skips. My line `:299` is then the only warning that boot prints, and it says **"legacy read list this boot"**. It is kept as the brief worded it. A2 output, friday with no STATE: exactly one stdout line (below).
- **8: met.** See the next section; it is in the shape Friday can paste into the pre-merge mail. The wednesday byte-identity half is Proof A.

## PROOF FOR CONDITION 8
Harness (my SCR script, under `/bin/bash`; no launcher is run or sourced): `SCR/h/harnessC_after.sh`. It concatenates, from the AFTER launcher, the seat case `:65-70`, the seat-files block `:95-109`, the build block `:296-320` and the prompt region `:610-992` (`SEAT_HOST=` up to the line before `clear`), with the stubs of `run_tests.py:812-818`, and then writes `INITIAL_PROMPT` to a file. The project tree is an SCR folder named FRIDAY with NO `0_Brain/tasks/STATE-friday.md`, and a stub `wake_pack.py` that logs every call.
Command (RUN, 17:51:52):
```
STUB_MODE=ok /bin/bash SCR/h/harnessC_after.sh friday SCR/a2/after.friday.nostate.ok/FRIDAY x SCR/h/outC/after.friday.nostate.ok
```
(i) stdout, whole: one line:
```
⚠ WAKE PACK NOT BUILT — no pack built: /private/tmp/claude-501/s/552104817990/scratchpad/a2/after.friday.nostate.ok/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin) — legacy read list this boot
```
WAKE_* values after the build block: `WAKE_PACK_OK=0`, `WAKE_PACK=` (empty), `WAKE_SUMMARY=` (empty), `WAKE_FAIL=no pack built: …STATE-friday.md is missing (…)`. Stub calls: **0**, so no build was attempted.
(ii) the first lines of the prompt Friday would read:
```
ultrathink

🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. READ THIS BEFORE ANYTHING ELSE.
The wake pack was NOT built or could not be used. Why: no pack built: /private/tmp/claude-501/s/552104817990/scratchpad/a2/after.friday.nostate.ok/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)
THIS BOOT IS ON THE LEGACY READ LIST below (the whole reads). That list is unchanged and complete; nothing below refers to a pack.
YOUR FIRST ACT, before the read list: tell Kam on the panel (2_Project_Files/tools/chat_reply.sh) in one short message that the wake pack failed at this launch and why; write the same line in the boot note; then fix it or raise a ticket for it. 'python3 2_Project_Files/wake/wake_pack.py --seat friday' prints the fault and writes nothing while it fails.

You are FRIDAY, launched at '/private/tmp/claude-501/s/552104817990/scratchpad/a2/after.friday.nostate.ok/FRIDAY'. DevMASTER workspace is mounted.
```
After the notice comes the legacy prompt WHOLE (RUN, `SCR/h/loud.py`, the same test as `run_tests.py:894-905`): "legacy prompt whole after the notice: True | notice lines: 4". The reference is the BEFORE friday prompt from the same tree.
The same run with the real `wake_pack.py` and real sources (Proof E4) gives the same line and notice, with no `0_Brain/wake/` created.
*Note for the mail:* the notice's last sentence, "'python3 …wake_pack.py --seat friday' prints the fault", is not accurate for the no-STATE case. wake_pack.py would fall back to the pickup's first block and build. The Why line before it states the real fix (write the first STATE block). This is pre-existing text at AFTER `:984`, a line Wednesday's path also runs, so I left it as it is. REASONED.

## PROOFS
### A. Prompt byte-identical (RUN, `SCR/h/harnessA_{before,after}.sh`)
The harness takes each version's own seat case, seat-files block and region (extracted by anchor with `SCR/h/extract.py`: BEFORE `:65-70`, `:95-109`, `:603-985`; AFTER `:65-70`, `:95-109`, `:610-992`; case and seat-files text identical). It sets the stubs plus the four WAKE_* values (OK=1: `WAKE_PACK=$BRAIN_DIR/wake/WAKE-<seat>.md`, `WAKE_SUMMARY=STUB-SUMMARY bytes: 1`, `WAKE_FAIL=""`; OK=0: `WAKE_FAIL=STUB-FORCED-FAILURE`), runs with `set -u`, then `printf '%s' "$INITIAL_PROMPT"`.
```
cmp wednesday OK=0 rc=0   (stdout cmp rc=0)      19000 B
cmp wednesday OK=1 rc=0   (stdout cmp rc=0)      17641 B
cmp tuesday   OK=0 rc=0   (stdout cmp rc=0)      19347 B
cmp tuesday   OK=1 rc=0   (stdout cmp rc=0)      19347 B
controls that must DIFFER:
friday OK=0 BEFORE vs AFTER cmp rc=1   (20422 → 21062 B: the notice now prepended)
friday OK=1 BEFORE vs AFTER cmp rc=1   (20422 → 19697 B: the pack read list)
one-byte-flipped copy of after.wednesday.1: "differ: char 101, line 3", cmp rc=1
```
All 12 runs rc 0, and every prompt file is non-empty with exactly one `^You are <SEAT>` line (`/usr/bin/grep -o -i -c`, count 1 each).
Friday AFTER OK=1 line 44: `2. Become Friday: read …/WAKE-friday.md WHOLE.` "Become Wednesday: read" appears 0 times. Positive control: wednesday AFTER OK=1 line 26 has `2. Become Wednesday: read …/WAKE-wednesday.md WHOLE.`

### A2. Build block (RUN, 17:51:52, `SCR/h/harnessC_{before,after}.sh`, stub `SCR/h/stub_wake_pack.py`: it logs each call to `<tree>/stub_calls.log`, writes a pack and exits 0, or with `STUB_MODE=over` prints a FAILED line and exits 3)
3 seats × STATE present/absent × ok/over, BEFORE and AFTER, 24 runs, all rc 0. Stub calls:
```
wednesday: 1 call in all 8 runs (before and after)      tuesday: 0 calls in all 8 runs
friday BEFORE: 0 calls in all 4       friday AFTER: STATE → 1 call (ok, over); no STATE → 0 calls (ok, over)
```
wednesday and tuesday, with paths normalised (the tree path holds the word before/after): prompt, stdout and WAKE_* values BEFORE = AFTER in all 8 combinations. Control: friday BEFORE vs AFTER cmp rc 1 in each mode.
friday AFTER with STATE, ok: stdout `wake pack: bytes: 10  ~tokens: 3 of 60000  state: STUB` then `boot prompt: wake pack read list (steps 1 to 4 replaced; the rest is the legacy text)`; `WAKE_PACK_OK=1`, `WAKE_FAIL=` empty.
friday AFTER with STATE, over: `⚠ WAKE PACK NOT BUILT — wake_pack.py rc=3: wake_pack: FAILED — over budget: ~61961 tokens of 60000 (stub) — this boot uses the legacy read list, …`; `WAKE_PACK_OK=0`.
friday AFTER with no STATE: see PROOF FOR CONDITION 8 (Q3 WAKE_FAIL, no stub call).
**Condition 3, wednesday with the build forced to fail (rc 3 stub, chained into the prompt region):** stdout `⚠ WAKE PACK NOT BUILT — wake_pack.py rc=3: wake_pack: FAILED — over budget: ~61961 tokens of 60000 (stub) — this boot uses the legacy read list, and the prompt says so in its first lines`. Prompt lines 1-8: `ultrathink`, blank, `🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. READ THIS BEFORE ANYTHING ELSE.`, `… Why: wake_pack.py rc=3: wake_pack: FAILED — over budget …`, `THIS BOOT IS ON THE LEGACY READ LIST below …`, `YOUR FIRST ACT … --seat wednesday' …`, blank, `You are WEDNESDAY, …`. The legacy list follows at line 28: `FIRST ACTIONS (token cost is accepted — do the full reads, don't skim):`, `1. Read ./CLAUDE.md …`, `2. Become Wednesday: read …/identity/persona.md and …`. This output is identical BEFORE and AFTER (above).

### B. Friday's AFTER prompt (RUN, `/usr/bin/grep -o -i -c`, each pattern a positive control for the other column)
```
pattern                         pack-path  fallback(no STATE)
FIRST ACTIONS \(WAKE PACK boot      1          0
EXPIRING-GRANTS\.md whole           0          1
Become Friday:                      1          0
Become Wednesday: read              0          1   (legacy :705, now :712; pre-existing, see G)
```
Pack path, steps 1-4 (from `SCR/h/outC/after.friday.state.ok`): `FIRST ACTIONS (WAKE PACK boot, …)`; 1 the two CLAUDE.md files; **2 `Become Friday: read …/0_Brain/wake/WAKE-friday.md WHOLE`** naming `_ledger_friday.md`, `rules_card.py --at <trigger> --seat friday`, the other ledgers `_ledger.md + _ledger_laptop_datasec.md` as headlines, `handover.sh write --stdin`, and `nothing is added to …/NEXT-PICKUP-FRIDAY.md`; 3 `kam_rulings_today.sh`; 4 `…/WEEK-INSTRUCTION-FRIDAY.md` with Friday's WEEK_FIRST_ACT. Step 5 onward is the legacy text (`5. Read yesterday's and today's notes in THIS SEAT'S OWN note directory…`).
Fallback: the 4-line notice, then the legacy prompt whole (loud.py True, for both no-STATE and over-budget).

### C. Syntax (RUN)
`/bin/bash -n 'WT/Launch_Wednesday.command'` → rc 0, no output. `/bin/bash --version | head -1` → `GNU bash, version 3.2.57(1)-release (arm64-apple-darwin26)`.

### D. Tests again (RUN, 17:54:09 → 17:55:24, `SCR/tests.after`)
Before: **192 passed, 7 failed, 199 total**. After: **193 passed, 6 failed, 199 total**. Every check whose status changed: **P07 FAIL → PASS. That PASS is FALSE, and I report it (not fixed: the tests are not mine to edit).**
Why (RUN, `SCR/p07/`): P07 applies the stale proposal diff `proposed/01_launcher_boot_prompt.diff` to a copy of the launcher. Against BASE, `patch` says "Reversed (or previously applied) patch detected!" (the red). Against AFTER, my guard edits change the context lines, so `patch` no longer recognises the hunks as applied and applies them a second time: rc 0. The copy then holds the build-reset line 2× and the `WAKE_NOTICE="` block 2× (AFTER itself: 1×). P07 checks "applies cleanly, bash -n, holds both hunks", and a duplicated insertion satisfies that. **P05, P07, P10, P11, P13, P14, P14b are retired-proposal checks and need retiring or rebasing by the wake lane's owner.** The 6 still red are the same pre-existing six.

### E. Cases (RUN 17:52:40 unless marked; harness `SCR/h/harnessC_after.sh` with the REAL `wake_pack.py` + `handover_core.py` copied from TREE into SCR trees built from TREE's real pack sources)
STATE fixture: written into the SCR tree by TREE's `handover.sh write --stdin` with the `HANDOVER_TREE=SCR/e/good/FRIDAY` test seam (honoured only for temp trees, handover.sh:65). Result "written", then `check` → "OK — one block, 149 bytes of 10000". TREE has no `STATE-friday*` (RUN: glob "no matches found"). This was not a seat-resolving write in WT or TREE.
1. **Pack builds**: `wake pack: bytes: 141897  ~tokens: 35475 of 60000  state: STATE file  grants: the whole register, 90 rows  ledger rows: 18`; `WAKE_PACK_OK=1`; prompt 19,813 B, "WAKE PACK boot" 1, notice 0.
2. **Friday over budget falls to legacy (condition 6)**: the case-1 tree with 250 planted grant rows (register 220,613 B), and case 1's good pack **left on disk** (141,897 B) as a stale-pack trap. Result: `⚠ WAKE PACK NOT BUILT — wake_pack.py rc=3: wake_pack: FAILED — over budget: ~63037 tokens of 60000; the largest part is 'd. Grants register …' (221258 bytes) — this boot uses the legacy read list …`; `WAKE_PACK_OK=0`; prompt "WAKE PACK boot" 0, notice present. The exit code decides, and the stale pack is not used. Step 2(b) is the same fall with real sources (rc 3).
3. **wake_pack.py missing** (moved to `SCR/e/quarantine/` with `mv -n`): `⚠ WAKE PACK NOT BUILT — wake_pack.py is missing at …/FRIDAY/2_Project_Files/wake/wake_pack.py — …`; `WAKE_PACK_OK=0`; notice present.
4. **STATE missing**, real tool present: the Q3 line (as in condition 8); no `0_Brain/wake/` created; notice present.
5. **Another PROJECT_DIR** (`SCR/e/elsewhere/deeper/FRIDAY`): the pack builds at that tree's own `0_Brain/wake/WAKE-friday.md` (141,897 B); prompt paths are that tree's.
6. **Rotation `--self` / `--dead` (READ, never run):** `2_Project_Files/fleet/cockpit/wednesday_rotate.sh:60` maps seat friday → `Launch_Friday.command`, and `:72` launches it as `SEAT_ROTATION=$MODE bash "$SEAT_LAUNCHER"`. `Launch_Friday.command:42` `export WED_AGENT="friday"`, and `:68` `exec bash "$SHARED"` (the shared Launch_Wednesday.command). So a rotation runs the same edited path as a fresh launch. Nothing in the five changes reads SEAT_ROTATION. REASONED: a rotated Friday with STATE boots on the pack, and one without STATE boots on legacy with the notice.
- Pack location is gitignored: `.gitignore:392: 0_Brain/wake/` covers `WAKE-friday.md` (RUN, check-ignore), so a launch-built Friday pack never dirties the tree.

### G. Each hunk, and why it cannot change Wednesday's or Tuesday's boot (REASONED; A and A2 are the RUN evidence)
1. Comment `:284-289`: comments only; not executed.
2. New block `:297-300`: its first test is AGENT = friday. Wednesday and Tuesday evaluate one `[ ]` and skip it, with no output and no variable set (A2: stdout and WAKE_* identical).
3. Build guard `:301`: wednesday is true on the first operand, so she runs the BASE path. Tuesday is false on both operands and skips, as in BASE.
4. Prompt guard `:920`: as 3, without the WAKE_FAIL term.
5. `:942` `Become ${AGENT_NAME}:`: reached only inside the `:920` block with WAKE_PACK_OK=1. For wednesday, AGENT_NAME = "Wednesday" (`:66`), so the expansion is the BASE text byte for byte (A: wednesday OK=1 cmp rc 0). Tuesday never reaches it.
**Lines Friday newly runs:**
- With STATE: `wake_pack.py --seat friday` at every launch (`:303-315`, about 0.1-0.2 s on these files; it writes `0_Brain/wake/WAKE-friday.md`, which is gitignored). Then the `:920-991` pack prompt, including `:965` "nothing is added to ${PICKUP_FILE} any more", which now names `NEXT-PICKUP-FRIDAY.md` (the pickup's own one-block rule continues until Friday stops writing it).
- Without STATE or on failure: the `:980-990` notice.
- `doctor.sh:720-724` (pack freshness, `--check`) runs for Friday once a pack exists, and `:725-727` (NO wake pack warning) once STATE exists. Before this change Friday's tree could reach neither, because no pack was ever built and doctor only reacts to STATE or a pack.
**Report, not fix (as the brief says):**
- "Become Wednesday" at BASE `:705` (AFTER `:712`): Friday's FALLBACK prompt (no STATE, or a failed build) still says `2. Become Wednesday: read …/identity/persona.md`. This is today's behaviour on every Friday boot and was not introduced here; the Wednesday seat holds that line.
- Stale comment BASE `:901` (AFTER `:908`): "WEDNESDAY SEAT ONLY, and only when this launch built a pack". This is now false for Friday; the Wednesday seat holds it.
- P15b title (`run_tests.py:934`): "(the loud fallback is the Wednesday seat's only)". The check runs on the proposed hunks and stays green, but the title no longer describes the live launcher.
- P07's false PASS (Proof D).

## Step 5: HANDOVER MAPPING (I wrote nothing)
`bash TREE/2_Project_Files/wake/handover.sh --where` (RUN, 17:52:52, rc 0):
```
seat:    friday
state:   /Volumes/Laptop-DEV/FRIDAY/0_Brain/tasks/STATE-friday.md  (absent)
archive: /Volumes/Laptop-DEV/FRIDAY/0_Brain/tasks/STATE-friday-archive.md  (absent)
lock:    /Volumes/Laptop-DEV/FRIDAY/0_Brain/tasks/STATE-friday.lock.d
cap:     10000 bytes (HANDOVER_CAP_BYTES)
parts:   ## FLOOR, ## FIRST WORK, ## OWED, ## OPEN CARDS, ## GRANTS IN PLAY
```
`bash TREE/2_Project_Files/wake/handover.sh seed --from-legacy` (RUN, dry, rc 0, output 2,579 B in `SCR/seed.out`): "DRY — nothing written. The block above (1678 bytes) is what `… --run` would write". It took ONLY the newest block, heading line 15 (`## FIRST ACTS …`), body lines 16-22, and put all of it into FLOOR. FIRST WORK, OWED, OPEN CARDS and GRANTS IN PLAY came out as "none stated". "every other '## ' block of the file (6) is history and is NOT carried."
**Finding (REASONED):** Friday's pickup is not stacked blocks. It is ONE block written as seven `## ` SECTIONS, and the seed treats six of them as history. **Seeding with `--run` would drop FLOOR, the WED work, the cards and the grants.** The first STATE block must be written by hand through `handover.sh write --stdin`, not seeded.

`NEXT-PICKUP-FRIDAY.md` as read at 17:52 (15,024 B; last commit a440220a25, 17:50:39). Its sections and where each goes:
| lines | section (`## ` heading, cut) | bytes | → STATE part |
|---|---|---|---|
| 1-14 | front matter + title + tree line | 1,261 | not carried (front matter; the tool writes its own header) |
| 15-23 | FIRST ACTS (no background job … survives a rotation) | 1,379 | FIRST WORK |
| 24-31 | FLOOR — General/Claude to Claude (main = …) | 6,517 | FLOOR |
| 32-38 | WED — our own tooling | 3,609 | FIRST WORK (work in hand) / OWED (owed items) |
| 39-40 | CARDS: none open on Friday's tab. Delivered marks still owed … | 196 | OPEN CARDS (the "owed" half → OWED) |
| 41-43 | GRANTS IN PLAY (grep these headings …) | 435 | GRANTS IN PLAY |
| 44-52 | METHOD NOTES | 1,311 | FLOOR, or out to a lesson/ledger row (method is not state) |
| 53-55 | NOT READ by the 17:29 seat | 317 | FLOOR |
Sections 15-55 total **13,764 B against the 10,000 B cap**, so a straight carry is refused (rc 3). About 3.8 KB must be cut before the first write. FLOOR (6,517 B) is the largest, and METHOD NOTES are the natural first cut. The pickup grew from 13,779 B to 15,024 B while I worked (two commits), so the figure moves.

**Code readers** (RUN: `/usr/bin/grep -rn -i -I` over TREE `2_Project_Files/` and `Launch_*.command`, excluding worktrees, .git, logs and briefs_drafts; 26 lines in `SCR/readers.txt`. Positive control: `Launch_Wednesday.command:102` found):
| reader | what | fate after the cut-over (REASONED) |
|---|---|---|
| `Launch_Wednesday.command:102` PICKUP_FILE | names the pickup in the legacy step 4 and in pack-path `:965` | stays: the legacy step 4 is Friday's fallback; `:965` tells her to stop adding to it |
| `Launch_Wednesday.command:272` RULES_CARD (`_rules_card_${AGENT}`) | regenerates the card at launch | stays: pack part b reads it |
| `2_Project_Files/doctor.sh:680` | rules-card check | stays |
| `2_Project_Files/wake/wake_pack.py:65` pickup | the no-STATE fallback | dead for Friday: without STATE the launcher no longer calls it for her; `--seat friday` by hand still uses it |
| `wake_pack.py:160,357` rules card | part b + pointer | stays |
| `2_Project_Files/wake/handover_core.py:54` | `seed --from-legacy` only | unused by design (see the seed finding) |
| `2_Project_Files/wake/wake_census.sh:40,74-75` | measurement only | stays; its BEFORE column stays meaningful |
| `2_Project_Files/brain-db/braindb_index.py:37` | indexes `NEXT-PICKUP-FRIDAY.md` + the week file per seat | **gap**: after the cut-over it indexes a frozen file and not `STATE-friday.md` (owner: the brain-db lane) |
| `2_Project_Files/qa-checks/braindb-r4b/scripts/closed_table.py:18`, `qa-checks/wake-r4/…/launcher_harness.py:110` | QA fixtures | unaffected |
| `tools/tests/test_rules_card.sh`, `wake/tests/run_tests.py:253,270` | test fixtures | unaffected |
| `Launch_Friday.command:14` | comment listing Friday's own files | wording only |
`doctor.sh:1161-1180` (the NEXT-PICKUP one-block check) reads `NEXT-PICKUP.md`, Wednesday's file, not Friday's (READ).

## Step 6: DOCTOR (no edit; RUN 17:53:59, harness `SCR/doc/doctor_part.sh` = `doctor.sh:701-735` with `ok`/`warn` echo stubs. Each PROJECT_DIR is an SCR tree named FRIDAY with `2_Project_Files/wake/*`, `tools/seat_note.sh`, `fleet/cockpit/seat_resolve.sh` and the real pack sources)
```
state 1  no STATE, no pack:           (no line; rc 0)        by design (doctor.sh:698-699 "A seat with no state file is untouched")
state 2  STATE + good pack:           OK: wake pack current (0_Brain/wake/WAKE-friday.md, 141897 bytes, ~35475 tokens of 60000, sha256 b55135f0aed0)
                                      OK: OK — one block, 149 bytes of 10000, written 2026-12-07 17:52:26 AEDT
state 3  STATE + older pack, sources  WARN: wake pack STALE, missing a source or over budget | FAULT: source newer than the pack: 0_Brain/tasks/EXPIRING-GRANTS.md FAULT: pack content differs from what would be built now (sha256 b55135f0aed0 on disk, 038bb3e62336 expected) — rebuild: …
         now over budget:             OK: OK — one block, 149 bytes …
extra    STATE + no pack:             WARN: NO wake pack for the friday seat | this seat is cut over (its state file exists) but …/WAKE-friday.md is not there: …
```
**No gap shown red, so no STOP.** Two observations (REASONED, no action asked): in state 1 doctor says nothing, but the launcher's own warning and the prompt notice cover that boot. In state 3 the `head -2` cut means the third FAULT line ("over budget") is not printed, though the warn title names "over budget" and the launcher's rc-3 notice carries the exact figure.

## What I did NOT do
No launcher was run or sourced (TREE or WT). No seat was rotated, nothing sent with send-keys, no mail, no panel post. No seat-resolving writer ran in WT or TREE (the one `handover.sh write` targeted an SCR tree through the temp-only seam). No commit on main, no push, no `git add -A`, no `cd`, no `rm` (moves went to `SCR/e/quarantine/` with `mv -n`). I did not touch `STATE-friday.md`, `NEXT-PICKUP-FRIDAY.md`, `doctor.sh`, either `CLAUDE.md`, `:901-912`, `wake/`, the other launchers or `EXPIRING-GRANTS.md`. I never opened `4_Credentials/` or `3_Access_Keys/`. One deviation: the first commit attempt used `git -C "$WT"` and the no-cd hook refused it (a variable path reads as another project). I re-ran it with the literal worktree path, as Friday's pickup advises.
7fc0974e2202532794030b5ecb30a6325a7d88b8
READY FOR QA FRIDAY-WAKE-PACK
