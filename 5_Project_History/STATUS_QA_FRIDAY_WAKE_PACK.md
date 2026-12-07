GO WITH NOTES — verdict at 5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md
# STATUS — QA-FRIDAY-WAKE-PACK (independent check of one launcher change)
Brief: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_wed_QA-FRIDAY-WAKE-PACK_check_brief.md (read whole).
Claims marked RUN, READ (path:line) or REASONED.

## Log
- Mon  7 Dec 2026 18:05:05 AEDT — started. pgrep (RUN): 58352 `zsh -c SEAT_ROTATION=--self bash .../Launch_Friday.command ...`, 58355 `bash .../Launch_Wednesday.command` — NOT started by me (the Friday seat's own boot); left alone.

## FACTS (RUN, quoted) — all match the brief; no STOP Q1
- `git -C WT rev-parse friday-wake-pack-1207` → `7fc0974e2202532794030b5ecb30a6325a7d88b8` (= HEAD; also WT's checked-out HEAD, branch `friday-wake-pack-1207`, worktree clean)
- `git -C WT rev-parse friday-wake-pack-1207~1` → `c5667fbc5ee09c40670b03bf512839e621aa2544` (= BASE)
- `git -C WT diff --stat BASE HEAD` → `Launch_Wednesday.command | 17 +-` ; `Launch_Wednesday.command.pre-1207-fridaywake | 1125 ++++` ; `2 files changed, 1137 insertions(+), 5 deletions(-)`
- `git -C TREE merge-base --is-ancestor HEAD main` → rc=1 (HEAD NOT on main — as required)
- `git -C TREE log --oneline BASE..main -- Launch_Wednesday.command` → empty (L has not moved on main since BASE)
- lane STATUS last two lines: `7fc0974e2202532794030b5ecb30a6325a7d88b8` / `READY FOR QA FRIDAY-WAKE-PACK`

## BLIND LIST
Start (date): Mon  7 Dec 2026 18:07:20 AEDT  — sources: the orders (R2 + ADDENDUM-1), `git diff BASE HEAD -- L`, `git show BASE:L / HEAD:L / HEAD:Launch_Friday.command / HEAD:Launch_Tuesday.command`, run_tests.py:812-818 (stub shape only). AFTER-BLIND and lane STATUS (past its last two lines) NOT opened.
Line numbers are HEAD unless marked BASE. (READ unless marked.)

Addendum's read of her tree, confirmed at BASE (READ): L:9 `set -u`; BASE:293 sets `WAKE_FAIL=""` for every seat; BASE:975 prints `${WAKE_FAIL:-no reason was recorded}` (HEAD:982). BASE:312 = HEAD:319 (the old warning line).

### (a) Hunks
- H1 L:285-289 (BASE 285-286), COMMENT. "WEDNESDAY SEAT ONLY ..." → "WEDNESDAY AND FRIDAY SEATS ... Friday builds a pack only when STATE-friday.md exists ..." + dated line 289 naming card `wed-friday-boot-half-the-window-1207`. No seat runs it. Condition 1 ("plus the comment"), R2 step 4(e). Note: the dated line 289 also carries the old tail "The pack is ONE generated" (124 cols) — cosmetic.
- H2 L:297-300, NEW block `if [ "$AGENT" = "friday" ] && [ ! -f "$BRAIN_DIR/tasks/STATE-friday.md" ]; then WAKE_FAIL=...; echo "⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — legacy read list this boot"; fi`. Runs: the TEST `[ "$AGENT" = "friday" ]` on every seat (wednesday/tuesday: false, `&&` short-circuits, -f not evaluated, body not run); body only friday w/o STATE. Sits after L:296 (`WAKE_FAIL=""`). Conditions 7, 9, 8; R2 4(a).
- H3 L:301 (BASE 294) guard → `[ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }`. Runs on every seat. wednesday: first clause true, group not evaluated → same branch as BASE. tuesday: false/false → same as BASE (skip). friday: enters only if H2 did not fire. Condition 1 (guard → wednesday-or-friday, carrying the Q3 test, shape accepted in ADDENDUM-1), 6, 7.
- H4 L:920 (BASE 913) prompt guard → `wednesday || friday`. Runs every seat; wednesday true as BASE, tuesday false as BASE. Condition 1.
- H5 L:942 (BASE 935) `Become Wednesday:` → `Become ${AGENT_NAME}:`; inside the OK=1 pack-path assignment (L:939-972); runs for wednesday & friday on pack path only. wednesday: AGENT_NAME="Wednesday" (L:66) → same bytes. Condition 2.
- Backup file `Launch_Wednesday.command.pre-1207-fridaywake` (new, 1125 lines = BASE's 1125). Condition 4 (to cmp in P7).

### (b) Values (WAKE_PACK_OK / WAKE_PACK / WAKE_SUMMARY / WAKE_FAIL; echo; prompt) — REASONED from code
Builder exit0 = writes $BRAIN_DIR/wake/WAKE-<seat>.md non-empty; exit3 = writes nothing; missing = no wake_pack.py. B=$BRAIN_DIR.
- wednesday, BASE = HEAD, STATE-friday irrelevant (launcher never tests it for wednesday):
  - exit0: 1 / B/wake/WAKE-wednesday.md / last line after first "  " / "" ; echo `wake pack: <summary>` then L:973 `boot prompt: wake pack read list ...`; prompt = pack path ("Become Wednesday: read ...WAKE-wednesday.md").
  - exit3: 0 / B/wake/WAKE-wednesday.md / "" / `wake_pack.py rc=3: <last line ≤400>`; echo L:319 `⚠ WAKE PACK NOT BUILT — ... — this boot uses the legacy read list, ...`; prompt = 🔴 notice + legacy whole (notice after "ultrathink\n\n").
  - missing: 0 / B/wake/WAKE-wednesday.md / "" / `wake_pack.py is missing at <path>`; echo L:319; notice + legacy.
- tuesday, BASE = HEAD, all six cells: 0 / "" / "" / ""; no echo; builder never called; prompt = legacy, no notice (L:920 block skipped).
- friday BASE, all six cells: as tuesday (0/""/""/""; no echo; no call; legacy, no notice) — BASE's legacy step 2 "Become Wednesday" (BASE:705) applies to friday too (pre-existing, the Wednesday seat's; recorded, not graded).
- friday HEAD, STATE absent (exit0 / exit3 / missing all alike): 0 / "" / "" / `no pack built: B/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)`; echo ONE line L:299 `⚠ WAKE PACK NOT BUILT — <that> — legacy read list this boot` (L:319 not reached); builder NOT called; prompt = notice ("Why: no pack built: ...STATE-friday.md is missing ...") + legacy whole. A stale WAKE-friday.md on disk is NOT pointed at (WAKE_PACK="").
- friday HEAD, STATE present: exit0 → 1 / B/wake/WAKE-friday.md / summary / ""; echo `wake pack: ...` + L:973; prompt = pack path "Become Friday: read B/wake/WAKE-friday.md". exit3 → 0 / B/wake/WAKE-friday.md / "" / `wake_pack.py rc=3: ...`; echo L:319; notice + legacy (cond 6: over budget = rc 3 → legacy). missing → 0 / path / "" / `wake_pack.py is missing at ...`; echo L:319; notice + legacy.
- Extra edge (not in grid): exit0 but no/empty pack → FAIL `wake_pack.py exited 0 but there is no pack ...` → legacy. Slice markers missing → L:975-977 → legacy (same as wednesday).

### (c) Variables read by changed running lines; set -u (L:9)
- AGENT (H2,H3,H4): L:29 `${WED_AGENT:-}` then L:44-63 tree/host case or exit 2; L:65-70 exits on any other value. Tuesday: Launch_Tuesday.command:39 `export WED_AGENT="tuesday"`; Friday: Launch_Friday.command:42 `export WED_AGENT="friday"`; Wednesday: tree name (L:46) or unset WED_AGENT. Always set before L:297.
- BRAIN_DIR (H2): L:19, all seats.
- WAKE_FAIL (H3 `-z`, notice L:982): L:296 `""` all seats, before H2. 
- AGENT_NAME (H5): L:66-68, every surviving seat (L:69 exits otherwise).
- WAKE_PACK, WAKE_SUMMARY (H5 line region): L:296, all seats.
=> no read before assignment on any path; `set -u` cannot trip on the changed lines (REASONED; P10 to RUN).

### (d) Attacks (≤6), each with the proof that should catch it
1. L:301 drop `&& [ -z "$WAKE_FAIL" ]` → friday w/o STATE calls the builder; exit0 → pack path; exit3 → reason overwritten. Catch: P2 (call count 0 with STATE absent), P3 (reason in first lines), A-4.
2. L:297 `! -f` → `-f` → friday WITH STATE gets the warning + legacy; w/o STATE builds. Catch: P2, P3, P5.
3. L:297 `friday` → `wednesday` → wednesday boots (STATE-friday absent) print the extra warning; exit3 reason overwritten → stdout/WAKE_FAIL differ only for exit0? (exit0: FAIL stays set ≠ ""). Catch: P2 wednesday BEFORE≠AFTER (stdout + WAKE_FAIL), A-1.
4. L:920 drop `|| friday` → friday never gets pack path nor the notice. Catch: P5 (friday OK=1 prompt must have pack path), P3 (reason in first lines).
5. L:942 `${AGENT_NAME}` → `${AGENT}` ("Become wednesday") or back to literal "Wednesday". Catch: P1 wednesday OK=1 cmp (first); P5 (second).
6. L:299 echo text loses "legacy read list" / L:298 loses the STATE reason. Catch: P3 grep on stdout and prompt head (condition 8/9).
Equivalent mutant to expect: L:301 braces removed (`a || b && c` = `(a||b)&&c`; WAKE_FAIL is always "" for wednesday at L:301) — behaviour identical on every path → survivor by equivalence, not a hole.

### Blind findings so far (REASONED, to confirm by run)
- F-blind-1 (Minor/Note): the notice a no-STATE friday boot reads (L:981-984) says "THE WAKE PACK FAILED AT THIS LAUNCH ... YOUR FIRST ACT ... tell Kam on the panel ... then fix it or raise a ticket" — for the designed no-STATE path. The reason line itself names the fix (write the first block). Wording is fixed text shared with wednesday (cond 1 forbids changing it); record only.
- F-blind-2 (record, not graded): friday's legacy fallback step 2 still says "Become Wednesday" (HEAD:712 = BASE:705) — the Wednesday seat keeps it.
Blind list done (date): Mon  7 Dec 2026 18:07:20 AEDT
AFTER-BLIND first opened (date): Mon  7 Dec 2026 18:07:24 AEDT

## 2. AFTER-BLIND + lane STATUS read whole (Mon  7 Dec 2026 18:07:44 AEDT) — comparison before any run
AFTER-BLIND's "RULED BY THE COORDINATOR ON SUBSTANCE" section is EMPTY: its four "for Friday to rule" items are drafter proposals, not rulings; I treat them as such (READ AFTER-BLIND, last lines).
Agreements (my list = reference): hunks H1-H5 and the backup match lane STATUS :50-66 and AFTER-BLIND §2; (b) values match lane :79-83, :116-124; (c) matches lane :26 and AFTER-BLIND §2 "set -u"; F-blind-1 matches lane :97 / AFTER-BLIND §2 (L:984 notice text); F-blind-2 matches lane :166, AFTER-BLIND §5; L:289 merged dated line matches AFTER-BLIND §2 (drafter says 112 chars; my "124 cols" was an eyeball — to measure).
Disagreements:
- D1 (AFTER-BLIND §3 M1): drafter says L:297 friday→wednesday makes "a wednesday tree without STATE-friday.md get WAKE_FAIL and skip its build". My reading (blind attack 3): L:301's FIRST operand `[ "$AGENT" = "wednesday" ]` is true regardless of WAKE_FAIL, so wednesday STILL builds; what changes is the extra L:299 echo and, on exit 0, a WAKE_FAIL left non-empty alongside OK=1 (on exit 3 / missing it is overwritten). To settle by mutant run (P9).
- D2: lane A2 (:116-121) grid is seat × STATE × {ok, over}; no "builder missing" cell for wednesday/tuesday BEFORE vs AFTER (E3 is friday AFTER only). My P2 adds it.
- D3: lane A (:101) used fixed WAKE_* values (OK=0 FAIL="STUB-FORCED-FAILURE"); fine for P1. No disagreement in substance.
- Lane :146 `handover.sh write` with HANDOVER_TREE seam into SCR: recorded; TREE STATE-friday* absence to check (RUN below).

## 3. Harness (my own, from scratch, in SCR; no launcher run or sourced)
SCR = /private/tmp/claude-501/s/564370586937/scratchpad. Text: `git -C WT show <sha>:Launch_Wednesday.command` → SCR/src/L.base, SCR/src/L.head (and the backup → SCR/src/L.backup.head).
Cutter SCR/h/cut.py, by anchor (RUN; ranges printed): seat case `case "$AGENT" in` + next line `wednesday) AGENT_NAME=` → `esac` (BASE 65-70, HEAD 65-70; identical); seat files `if [ "$AGENT" = "tuesday" ]; then` + next line `PICKUP_FILE=` → `fi` (95-109 both; identical); build `WAKE_PACK_OK=0; WAKE_PACK=""` → `fi` followed by a blank line (BASE 293-313, HEAD 296-320); region `SEAT_HOST="$(hostname` → line before `clear` (BASE 603-985, HEAD 610-992).
Command substitutions / backticks / externals in the cuts (RUN grep): build: `$(python3 "$WAKE_PY" ...)`, `$(printf ... | tail -1)`; region: `$(hostname -s ... || hostname ...)`; the only backtick pair (HEAD:752) is escaped `\`` inside a double-quoted string, so it is literal. Stubs: `hostname()` → STUBHOST; `tail()` → pure-bash last-line; `bash()` → logs UNEXPECTED to stderr (never fired: every stderr 0 B); python3 is left real but can only execute my stub `SCR/h/stub_wake_pack.py`, copied to `<tree>/2_Project_Files/wake/wake_pack.py` (WAKE_PY resolves inside the SCR tree). Stub: logs each call to `<tree>/stub_calls.log`; STUB_MODE ok = writes `<tree>/0_Brain/wake/WAKE-<seat>.md` + prints `<path>  bytes: 10  ~tokens: 3 of 60000  state: STUB`, exit 0; over = prints `wake_pack: FAILED — over budget: ~61961 tokens of 60000 (stub)`, writes nothing, exit 3; ok_empty = exit 0, no pack.
Generator SCR/h/gen.sh (own version's cuts + `set -u` + stubs + PROJECT_DIR/BRAIN_DIR in SCR); runner SCR/h/run.sh builds a FRESH tree at the fixed path SCR/run/FRIDAY per run (so BEFORE/AFTER paths are equal, no normalising), runs `/bin/bash <harness>`, captures stdout/stderr/rc/WAKE_* /call count, then `mv -n` the tree to SCR/attic/<label> (no rm).

## P2. Build block per seat (RUN 18:09, 36 + 8 runs, all rc 0, every stderr 0 B)
wednesday and tuesday, STATE-friday present/absent × builder ok/over(exit 3)/missing, BEFORE vs AFTER: `cmp` of stdout, WAKE_* values, stderr and call count → rc 0 in all 12×4 comparisons. Extra cells wednesday (stale pack on disk + exit 3; exit 0 with no pack): cmp rc 0 for all four.
Values (paths: SCR/run/FRIDAY = T):
- wednesday (BASE=AFTER, STATE irrelevant): ok → calls 1, OK=1, PACK=T/0_Brain/wake/WAKE-wednesday.md, SUMMARY=`bytes: 10  ~tokens: 3 of 60000  state: STUB`, FAIL="", stdout `wake pack: bytes: 10  ~tokens: 3 of 60000  state: STUB`; over → calls 1, OK=0, FAIL=`wake_pack.py rc=3: wake_pack: FAILED — over budget: ~61961 tokens of 60000 (stub)`, stdout `⚠ WAKE PACK NOT BUILT — <FAIL> — this boot uses the legacy read list, and the prompt says so in its first lines`; missing → calls 0, FAIL=`wake_pack.py is missing at T/2_Project_Files/wake/wake_pack.py`, same echo form.
- tuesday (BASE=AFTER, all 6): calls 0, OK=0, PACK="", SUMMARY="", FAIL="", stdout empty.
- friday BASE (all 6 + extras): calls 0, OK=0, all empty, stdout empty.
- friday AFTER, STATE present: ok → calls 1, OK=1, PACK=T/0_Brain/wake/WAKE-friday.md, SUMMARY as above, FAIL="", stdout `wake pack: …`; over → calls 1, OK=0, PACK=path, FAIL=`wake_pack.py rc=3: …`, stdout the L:319 line; missing → calls 0, OK=0, FAIL=`wake_pack.py is missing at …`, L:319 line; stale pack + exit 3 → OK=0, FAIL rc=3 (stale pack NOT accepted); exit 0 no pack → OK=0, FAIL `wake_pack.py exited 0 but there is no pack …`.
- friday AFTER, STATE absent (ok/over/missing alike): calls **0**, OK=0, PACK="", SUMMARY="", FAIL=`no pack built: T/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)`, stdout exactly ONE line `⚠ WAKE PACK NOT BUILT — <FAIL> — legacy read list this boot`.
All = my blind (b). Lane A2 (:116-124) agrees; no contradiction.
- Mon  7 Dec 2026 18:09:38 AEDT — P2 recorded; next P1.

## P1. Prompt byte-identity (RUN 18:09:46; harness H.<ver>.prompt.sh = own seat case + own seat files + preset WAKE_* + own region; set -u; `printf '%s' "$INITIAL_PROMPT"`)
Preset: OK=1 → WAKE_PACK=$BRAIN_DIR/wake/WAKE-<seat>.md, WAKE_SUMMARY=`bytes: 10  STUB-SUMMARY`, WAKE_FAIL=""; OK=0 → WAKE_PACK="", WAKE_SUMMARY="", WAKE_FAIL=`STUB-FORCED-FAILURE`.
```
wednesday OK=0 cmp rc=0 | sizes 18981 / 18981 | "You are WEDNESDAY" base=1 head=1 | rc 0/0 stderr 0B/0B | stdout cmp rc=0
wednesday OK=1 cmp rc=0 | sizes 17630 / 17630 | "You are WEDNESDAY" base=1 head=1 | rc 0/0 stderr 0B/0B | stdout cmp rc=0
tuesday   OK=0 cmp rc=0 | sizes 19326 / 19326 | "You are TUESDAY"   base=1 head=1 | rc 0/0 stderr 0B/0B | stdout cmp rc=0
tuesday   OK=1 cmp rc=0 | sizes 19326 / 19326 | "You are TUESDAY"   base=1 head=1 | rc 0/0 stderr 0B/0B | stdout cmp rc=0
CONTROLS (must differ):
friday    OK=0 cmp rc=1 | sizes 20403 / 21043 (notice now prepended)
friday    OK=1 cmp rc=1 | sizes 20403 / 19686 (pack read list); stdout cmp rc=1
one-byte-flipped copy of head.wednesday.OK1: "differ: char 201, line 5", cmp rc=1
```
(Lane sizes differ by a constant path length: their tree path is longer; not a contradiction.)

## P3. PROOF FOR CONDITION 8 (RUN 18:10; H.head.chain.sh = build block chained into the region; tree with NO STATE-friday.md; stub mode ok, i.e. a build WOULD succeed if called)
`/bin/bash SCR/h/run.sh SCR/h/H.head.chain.sh friday no ok P3.head.friday.nostate.ok` → rc 0, stub calls 0, stderr 0 B.
(i) stdout, whole (one line):
```
⚠ WAKE PACK NOT BUILT — no pack built: SCR/run/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin) — legacy read list this boot
```
(ii) prompt lines 1-8:
```
ultrathink

🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. READ THIS BEFORE ANYTHING ELSE.
The wake pack was NOT built or could not be used. Why: no pack built: SCR/run/FRIDAY/0_Brain/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)
THIS BOOT IS ON THE LEGACY READ LIST below (the whole reads). That list is unchanged and complete; nothing below refers to a pack.
YOUR FIRST ACT, before the read list: tell Kam on the panel (2_Project_Files/tools/chat_reply.sh) in one short message that the wake pack failed at this launch and why; write the same line in the boot note; then fix it or raise a ticket for it. 'python3 2_Project_Files/wake/wake_pack.py --seat friday' prints the fault and writes nothing while it fails.

You are FRIDAY, launched at 'SCR/run/FRIDAY'. DevMASTER workspace is mounted.
```
(iii) legacy list whole: SCR/h/whole.py (AFTER prompt == "ultrathink\n\n" + one inserted block + the BEFORE friday prompt's remainder, same tree) → `legacy whole after the notice: True | inserted lines: 5`. Positive control: `EXPIRING-GRANTS.md whole` count 1 in this file; `FIRST ACTIONS (WAKE PACK boot` 0, `WAKE-friday.md` 0 (same pattern = 1 in the pack-path file).
(SCR is /private/tmp/claude-501/s/564370586937/scratchpad; paths shortened in the paste.)

## P4. Condition 3, wednesday with the build forced to fail (RUN; stub exit 3, chained)
stdout: `⚠ WAKE PACK NOT BUILT — wake_pack.py rc=3: wake_pack: FAILED — over budget: ~61961 tokens of 60000 (stub) — this boot uses the legacy read list, and the prompt says so in its first lines`. Prompt lines 1-8: `ultrathink`, blank, `🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. …`, `… Why: wake_pack.py rc=3: wake_pack: FAILED — over budget …`, `THIS BOOT IS ON THE LEGACY READ LIST below …`, `YOUR FIRST ACT …`, blank, `You are WEDNESDAY, …`. Legacy body after the notice equals that of the preset-fail run (True); `FIRST ACTIONS (token cost is accepted` present, `FIRST ACTIONS (WAKE PACK boot` absent. BEFORE vs AFTER: prompt, stdout, WAKE_* after build, WAKE_* after region all `cmp` rc 0.

## P5. Friday's pack path (RUN; STATE present, stub exit 0, chained): stdout `wake pack: bytes: 10 …` + `boot prompt: wake pack read list (steps 1 to 4 replaced; the rest is the legacy text)`
```
pattern                                friday wednesday-control
Become Wednesday                            0        1
Become Wednesday: read                      0        1
Become Friday:                              1        0
FIRST ACTIONS (WAKE PACK boot               1        1
WAKE-friday.md                              1        0
THE WAKE PACK FAILED                        0        0
friday:44:   2. Become Friday: read SCR/run/FRIDAY/0_Brain/wake/WAKE-friday.md WHOLE. …
wednesday:26: 2. Become Wednesday: read SCR/run/FRIDAY/0_Brain/wake/WAKE-wednesday.md WHOLE. …
wednesday chained pack path BEFORE/AFTER cmp=0
```
(/usr/bin/grep -c -i -F; zero for friday paired with the wednesday positive control.)
A-4 (RUN): failed friday builds with STATE, chained — over / missing / stale pack + exit 3 / exit 0 no pack: each `FIRST ACTIONS (WAKE PACK boot` 0, notice 1, legacy whole True. `WAKE-friday.md` 0 except exit-0-no-pack = 1, where it is inside the Why line (`wake_pack.py exited 0 but there is no pack … at …/WAKE-friday.md`) — the reason, not a read pointer; same text Wednesday gets.

## P6 (RUN 18:10:40)
`/bin/bash -n` HEAD:L (SCR copy, cmp-equal to WT's file rc 0) rc 0, no output; BASE:L rc 0; WT/Launch_Wednesday.command rc 0. `/bin/bash --version | head -1` → `GNU bash, version 3.2.57(1)-release (arm64-apple-darwin26)`.

## P7. Hunk inventory (RUN `git -C WT diff BASE HEAD -- L`, 3406 bytes; backup)
| diff line | text | runs for | allowed by |
|---|---|---|---|
| -9,-10 / +11..+15 | comment BASE:285-286 → HEAD:285-289 | nobody | cond 1 ("plus the comment") |
| +24 (L:297) | `if [ "$AGENT" = "friday" ] && [ ! -f …STATE-friday.md ]; then` | test: all seats (wed/tue: first `[ ]` false, stop) | cond 7 (the one test a wednesday boot runs) |
| +25,+26 (L:298-299) | WAKE_FAIL=…; echo … legacy read list this boot | friday w/o STATE only | cond 7, 9, 8 |
| +27 (L:300) | `fi` | — | cond 7 |
| -23/+28 (L:301) | build guard widened with `{ friday && -z WAKE_FAIL; }` | all seats; wed true on 1st operand, tue false | cond 1 (guard, shape accepted by ADDENDUM-1), 6, 7 |
| -36/+37 (L:920) | prompt guard wednesday-or-friday | all seats; wed true, tue false | cond 1 |
| -45/+46 (L:942) | `Become ${AGENT_NAME}:` | wed + fri on pack path only | cond 2 (variable set from the seat, L:66-68) |
Backup: `cmp HEAD:Launch_Wednesday.command.pre-1207-fridaywake BASE:Launch_Wednesday.command` rc 0; blob 82201b596d… = BASE's L blob (diff header `index 82201b596d..ca2f961dd8`); not present at BASE; mode 100755.

## P8. Revert line (RUN, SCR copy only)
SCR/p8/Launch_Wednesday.command = `cp -p` of HEAD:L. `git -C TREE show 7fc0974e… -- Launch_Wednesday.command | patch -R -p1 -d SCR/p8 --dry-run` → `patching file Launch_Wednesday.command`, rc 0 (file unchanged after dry run, cmp vs HEAD rc 0); real → same, rc 0; `cmp SCR/p8/Launch_Wednesday.command BASE:L` rc 0. (The line reverts L only; the backup file stays in the tree after a revert — by the line's `-- Launch_Wednesday.command` scope.)
- Mon  7 Dec 2026 18:11:17 AEDT — P1,P3-P8 recorded; next P9 mutants, P10.

## P9. Mutants (RUN 18:12:15 → 18:12:42; SCR/h/mk_mutants.py makes one exact-string edit each on HEAD:L, asserting the old text occurs once; SCR/h/proofs.sh runs my P1-P6+P10 on each and prints PASS/RED. Sanity: HEAD itself all PASS; BASE as a control is RED on P1 (friday controls), P2 (friday), P3, P5.)
Comment lines L:285-289 are NOT mutated: they are not executed, so no behavioural proof can see them (their content is checked by reading, H1).
```
M01_297_friday_to_wednesday P1=PASS P2=RED( wednesday.no.ok.stdout wednesday.no.ok.wake wednesday.no.over.stdout wednesday.no.missing.stdout fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=PASS P6=PASS P10=PASS
M02_297_drop_not P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing fri.STATE.ok fri.STATE.over fri.STATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=RED( BecomeWednesday no-pack-path ) P6=PASS P10=PASS
M03_298_deleted P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=PASS P6=PASS P10=PASS
M04_298_reason_reworded P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( stdout prompt-head ) P4=PASS P5=PASS P6=PASS P10=PASS
M05_299_deleted P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( stdout ) P4=PASS P5=PASS P6=PASS P10=PASS
M06_299_drop_legacy_words P1=PASS P2=PASS P3=RED( stdout ) P4=PASS P5=PASS P6=PASS P10=PASS
M07_300_fi_deleted P1=n/a P2=n/a P3=n/a P4=n/a P5=n/a P6=RED P10=n/a (cut/harness fails: build: SCR/mut/M07_300_fi_deleted.command:296-319)
M08_301_z_to_n P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing fri.STATE.ok fri.STATE.over fri.STATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=RED( BecomeWednesday no-pack-path ) P6=PASS P10=PASS
M09_301_drop_waivefail_test P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=PASS P6=PASS P10=PASS
M10_301_braces_removed P1=PASS P2=PASS P3=PASS P4=PASS P5=PASS P6=PASS P10=PASS
M11_301_back_to_wednesday P1=PASS P2=RED( fri.STATE.ok fri.STATE.over fri.STATE.missing ) P3=PASS P4=PASS P5=RED( BecomeWednesday no-pack-path ) P6=PASS P10=PASS
M12_920_back_to_wednesday P1=RED( friday0=base friday1=base ) P2=PASS P3=RED( prompt-head ) P4=PASS P5=RED( BecomeWednesday no-pack-path ) P6=PASS P10=PASS
M13_942_AGENT_UPPER P1=RED( wednesday1 ) P2=PASS P3=PASS P4=PASS P5=RED( no-pack-path ) P6=PASS P10=PASS
M14_942_literal_Wednesday P1=PASS P2=PASS P3=PASS P4=PASS P5=RED( BecomeWednesday no-pack-path ) P6=PASS P10=PASS
M15_942_AGENT P1=RED( wednesday1 ) P2=PASS P3=PASS P4=PASS P5=RED( no-pack-path ) P6=PASS P10=PASS
M16_block_above_reset P1=PASS P2=RED( fri.noSTATE.ok fri.noSTATE.over fri.noSTATE.missing ) P3=RED( calls stdout prompt-head legacy-whole ) P4=PASS P5=PASS P6=PASS P10=PASS
```
16 mutants, 15 killed. **M10 (L:301 braces removed) survives every proof: an EQUIVALENT mutant**, REASONED: `W || (F && Z)` vs `(W || F) && Z` differ only when W (AGENT=wednesday) and NOT Z (WAKE_FAIL non-empty) at L:301; WAKE_FAIL is reset at L:296 and only L:298 sets it, under AGENT=friday, so that state is unreachable. No input distinguishes it; it is not a hole in the proofs or the code. Named survivor.
Settles D1 (RUN): M01 (L:297 friday→wednesday), wednesday tree without STATE-friday.md, stub ok → calls=1, WAKE_PACK_OK=1, WAKE_FAIL=`no pack built: …STATE-friday.md is missing …` (stray), stdout 2 lines (the Q3 warning, then `wake pack: …`). Wednesday does NOT skip its build — the drafter's AFTER-BLIND §3 M1 wording is wrong; my blind attack 3 holds. With STATE-friday present M01's wednesday output = BASE. Killed by P2 (wednesday no-STATE stdout/WAKE_* ≠ BASE) and P3. Note: P1 alone (preset WAKE_*) cannot see build-block mutants M01-M11/M16 — P2/P3 carry them (AFTER-BLIND B4 confirmed).

## P10. set -u (RUN)
Every harness runs `set -u` (line 1). 72 stderr files from the P1-P5 runs, BASE and HEAD: 0 non-empty; `unbound variable` count 0 (positive control: `/bin/bash -c 'set -u; echo $NOPE_UNSET_X'` → count 1). All 72 rc 0. Mutant runs: P10=PASS on every mutant that cuts.
- Mon  7 Dec 2026 18:13:11 AEDT — P9, P10 recorded; next: conditions, findings, verdict.

## Conditions, findings, verdict
Final facts re-checked (RUN, Mon  7 Dec 2026 18:13:32 AEDT): branch still 7fc0974e…; `merge-base --is-ancestor HEAD main` rc 1; `branch -a --contains HEAD` = only friday-wake-pack-1207; no L commits on main since BASE; TREE has no STATE-friday*; WT clean.
Conditions 1,2,3,6,7,8,9 MET; 4 met as far as branch/backup/not-on-main; 5 Friday's act (not checked). No NO GO item (A-1…A-10) hit; M10 is an equivalent survivor (flagged to Friday for an A-9 reading).
Findings: N1 Note L:289 merged dated line; N2 Note pre-existing notice text L:981-984 alarming/inaccurate on the designed no-STATE path; N3 record L:712/L:908 (Wednesday seat's); N4 Note WAKE_PACK set on failure (harmless, A-4). Against the coordinator: AFTER-BLIND §3 M1 prediction wrong (D1).
Verdict written: /Volumes/Laptop-DEV/FRIDAY/5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md (line 1 `GO WITH NOTES`).
- Mon  7 Dec 2026 18:14:47 AEDT — done.
VERDICT GO FRIDAY-WAKE-PACK
