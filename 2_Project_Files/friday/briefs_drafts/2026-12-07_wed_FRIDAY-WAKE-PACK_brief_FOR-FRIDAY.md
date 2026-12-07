# FOR FRIDAY: notes on the FRIDAY-WAKE-PACK brief draft (2026-12-07)

Drafter's instruments: Read, `grep`, `sed -n`, `ls`, `wc`, `git log/show/rev-parse/hash-object/check-ignore/for-each-ref`, and ONE tool run (wake_pack.py, below). Nothing in TREE was written except the two files in briefs_drafts. Base when drafted: TREE HEAD `c2f533bcf3691d12d5bf874c562ba41795dbce8c`; launcher blob `82201b596d9b4ecfaa281da1901b1027eda6006e`, 1125 lines.

## QUESTIONS, each with my default
- **Q1 (for the Wednesday seat, a scope question):** a pack boot for Friday needs either widening the two guard lines `Launch_Wednesday.command:294` and `:913` (`if [ "$AGENT" = "wednesday" ]; then`) to wednesday-or-friday, or copying about 90 lines of the pack-prompt block (hunk B) into a separate friday block. Widening edits two lines that the Wednesday path also runs, though Wednesday's behaviour cannot change [REASONED]; copying keeps those lines untouched but adds a second copy of that text, the drift the launcher's own comments warn about (`Launch_Tuesday.command` header). Is widening "the friday branch"? Default: widen, with proof A. The seat may build in its worktree while this is asked; the merge waits for the answer.
- **Q2:** who writes the first `STATE-friday.md` block? Default: you, at a checkpoint, with `handover.sh write --stdin`. The seat only prepares the mapping. Reason: your pickup changed size three times while I worked (15056, then 10082, then 10786 bytes, by `wc -c`/`ls -l`), so a block written by another seat would be stale or raced.
- **Q3:** what happens when the pack is built but `STATE-friday.md` is missing? Default: no pack; loud fallback. Today the pack would then carry only the pickup's first `##` section (`FIRST ACTS`), and the prompt's pointer ("read its STANDING and OWED sections in the file", `Launch_Wednesday.command:952-953`) finds no such heading in your pickup (its headings: FIRST ACTS, FLOOR, WED, CARDS, GRANTS IN PLAY, METHOD NOTES, NOT READ).
- **Q4:** worktree or in place? Default: worktree at `2_Project_Files/worktrees/friday-wake-pack/FRIDAY`, branch `friday-wake-pack-1207` (the reasons are in the brief).
- **Q5:** doctor: default no edit, because `doctor.sh:713-733` already covers any seat once its STATE file exists. Edit only for a gap the seat shows red.
- **Q6 (for the Wednesday seat, FYI):** `CLAUDE.md:96` and `0_Brain/CLAUDE.md:23` say "(the Wednesday seat, from WED-170 step 1...)". Out of this release. Default: leave them; the pack prompt says "THIS prompt is the read list" (`Launch_Wednesday.command:934`). `2_Project_Files/brain-db/braindb_index.py:37` will index a frozen `NEXT-PICKUP-FRIDAY.md`: report it, do not change it.
- **Q7:** the STATUS file at `TREE/5_Project_History/STATUS_FRIDAY_WAKE_PACK.md` is untracked in your tree. `wednesday_rotate.sh:154-157` refuses `--self` on any `??` line except conflict copies. Default: keep the place you named; commit it with your next handover.

## NOT ESTABLISHED
- Whether the wake suite is green today: UNRUN. [REASONED] P05 (the stored diff vs "the two hunk files against today's launcher", `tests/run_tests.py:961`) may already be red, because the hunks are now inside the live launcher, so the diff context lines changed. Hence the baseline in step 2.
- The before/after token census for friday: UNRUN (wake_census.sh not run).
- Whether the pack reaches "half the window": not measured. Legacy whole reads include `INDEX.md` 231912 B, the rules card 117651 B, grants 110363 B, ledger 30161 B (`ls -l`), and the pack replaces all of them with one 142 KB file. That points to a large cut [REASONED], but the census measures it.
- That a `git merge` or checkout replacing the launcher is safe for a bash already running it (new inode, old fd kept): [REASONED], not tested.
- `handover.sh --where` and `seed` in TREE: UNRUN.

## MEASURED (RUN-BY-ME)
`python3 '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/wake/wake_pack.py' --seat friday --out /private/tmp/friday-wakepack-draft-20261207171307/WAKE-friday.md` returned rc 0 with this line: `bytes: 142356  ~tokens: 35589 of 60000  state: legacy pickup, first block only  grants: the whole register, 90 rows  ledger rows: 16`. Manifest: grants 111007 B in pack (~27752 tok, 78% of the pack); card "Most reinforced" 6774 B; ledger 6568 B; pickup first block 1960 B of 10082. Read-only check: `git status --porcelain` saved before and after, then `cmp`: identical. Read-only by source: `--out` is the only write target (`wake_pack.py:456`, `:540-546`). Budget headroom: grants were 87458 B on 2026-11-27 (`wake/BRIEF.md:62`) and are 110363 B now [REASONED: about 2.3 KB a day; at that rate the 60000-token budget is reached in about six weeks, then the build refuses (rc 3) and Friday falls back loud].

## COMMANDS IN THE BRIEF
RUN-BY-ME: `wake_pack.py --seat friday --out <scratch>`. UNRUN: `git worktree add`, `tests/run.sh`, `wake_census.sh`, `handover.sh --where`, `handover.sh seed --from-legacy`, the proof-A harness, `bash -n`, `doctor.sh`, `safe_push.sh`, `pgrep`. (One `pgrep -fl 'Launch_|claude --dangerously'` was run by me: it showed two live claude sessions, one a WIZARD build seat.)

## FILE:LINE RELIED ON (as seen)
- `Launch_Wednesday.command:44-47` `case "$(basename "$PROJECT_DIR")" in` ... `FRIDAY|Friday|friday)          AGENT="friday" ;;`
- `:101-102` `elif [ "$AGENT" = "friday" ]; then` / `PICKUP_FILE="$BRAIN_DIR/tasks/NEXT-PICKUP-FRIDAY.md"`
- `:243` `... git -C "$PROJECT_DIR" rebase origin/main; } 2>&1; then  # 2026-09-19 FETCH_HEAD race: never \`pull\``
- `:272` `RULES_CARD="$PROJECT_DIR/0_Brain/learnings/_rules_card_${AGENT}.md"`
- `:285` `# order"). WEDNESDAY SEAT ONLY in this round: Tuesday's and Friday's boots do not change, and`
- `:294` and `:913` `if [ "$AGENT" = "wednesday" ]; then`
- `:298` `WAKE_OUT="$(python3 "$WAKE_PY" --seat "$AGENT" 2>&1)"; WAKE_RC=$?`
- `:603` `SEAT_HOST="$(hostname -s 2>/dev/null || hostname 2>/dev/null)"`; `:611` `friday)  SEAT_LEDGER="_ledger_friday.md"; ...`
- `:729` `4. 🔴 READ YOUR SEAT'S PICKUP FILE — ${PICKUP_FILE} — WHOLE, and`
- `:899` `  session-end ritual in ./CLAUDE.md."`; `:917` `WAKE_NOTES="whole"`; `:974` `WAKE_NOTICE="🔴🔴 THE WAKE PACK FAILED AT THIS LAUNCH. ...`; `:986` `clear`
- `:1117` `claude --dangerously-skip-permissions "${SEAT_MODEL_ARGS[@]}" "$INITIAL_PROMPT"`
- `Launch_Friday.command:42` `export WED_AGENT="friday"`; `:68` `exec bash "$SHARED"`
- `wednesday_rotate.sh:60` `friday)    SEAT_LAUNCHER="$PROJECT_DIR/Launch_Friday.command" ;;`; `:72` `LAUNCH_CMD="${ROTATE_LAUNCH_CMD:-SEAT_ROTATION=$MODE bash \"$SEAT_LAUNCHER\"}"`; `:142` `if git -C "$GIT_CHECK_DIR" push origin main >>"$LOG" 2>&1; then`; `:154` `DIRTY=$(git ... status --porcelain ... | grep -v '0_Brain/dashboard/data/' | grep -v '^?? .*conflict_on_' || true)`
- `wake_pack.py:65` `"friday": {"ledger": "_ledger_friday.md", "pickup": "NEXT-PICKUP-FRIDAY.md"},`; `:269` `b.stats["state"] = "legacy pickup, first block only"`; `:456` `out = ... os.path.join(root, "0_Brain", "wake", "WAKE-%s.md" % a.seat)`
- `handover_core.py:54` `LEGACY_PICKUP = {... "friday": "NEXT-PICKUP-FRIDAY.md"}`; `handover.sh:23` `# REFUSED (rc 3, nothing written): an empty block; a block over HANDOVER_CAP_BYTES (default 10000);`
- `doctor.sh:713` `WK_OUT="$(bash "$HO" --where 2>&1)"; WK_RC=$?`; `:725-726` `elif [ -f "$WK_STATE" ]; then` / `warn "NO wake pack for the ${WK_SEAT} seat" ...`; `:1169` `if [ -z "${WED_PICKUP_FILE:-}" ] && [ -f "$PROJECT_DIR/0_Brain/tasks/STATE-wednesday.md" ]; then`
- `tests/run_tests.py:29` `LAUNCHER = os.path.join(REAL_ROOT, "Launch_Wednesday.command")`; `:866` `for n, seat in (("P01", "tuesday"), ("P02", "friday")):` (P01/P02 use the proposed hunk files, not the live hunks, so they stay green but no longer test the live friday path [REASONED])
- `.gitignore:67` `2_Project_Files/worktrees/`; `:392` `0_Brain/wake/`
- `0_Brain/tasks/NEXT-PICKUP.md:11` `**FROZEN since Sun 29 Nov 2026 (WED-170 wake cut-over): this file is HISTORY. ...`

READERS (grep, code files; the md/daily/history trees excluded): of `NEXT-PICKUP-FRIDAY`: launcher `:102`, `wake_pack.py:65`, `handover_core.py:54`, `wake_census.sh:40`, `brain-db/braindb_index.py:37`, `Launch_Friday.command:14` (comment), fixtures in `wake/tests/run_tests.py:270` and `qa-checks/`. Of `_rules_card_friday`: the launcher builds the path at `:272` (still needed: pack part b reads the card, `wake_pack.py:160`), plus fixtures in `tools/tests/test_rules_card.sh`. Of `STATE-`: `doctor.sh` 694-733 and 1169, the wake tools, tests and qa-checks. Not searched: dashboard JS outside `2_Project_Files`, and md instructions outside `CLAUDE.md`, `0_Brain/CLAUDE.md`, `0_Brain/skills`, `2_Project_Files/friday` (in those, `NEXT-PICKUP-FRIDAY` was found 0 times by grep, with no positive control).

## RISKS AND CONTAINMENT
1. **The launcher is shared by three seats through git.** A syntax fault stops all three at their next launch or rotation. Containment: the change lives only in the guards plus a friday-only test; the seat works in a worktree on a branch; `bash -n`; proof A (byte-identical prompts for wednesday and tuesday, with a control that can fail); no push; you merge after a check, at a moment when you are not about to rotate. Rollback: `git revert <merge>` or `cp -p` the `.pre-1207-fridaywake` backup back, then push.
2. **Friday cannot boot or rotate if her branch is broken.** The fallback is today's path, unchanged (the loud notice is prepended, the legacy prompt kept whole: `:973-983`). Merge only after `STATE-friday.md` exists and the FROZEN pointer is in the pickup.
3. **The grants register grows** until the build refuses. Safe (a loud fallback), but noisy; the tidy is Kam's.
4. **A 10000-byte STATE cap against a 10786-byte pickup.** METHOD NOTES and NOT READ must become bold lines inside a part, or go to the daily note.

## WHAT A CHECK MUST ATTACK
Proof A's harness: can it see a real difference (the friday control)? Does it extract the whole region up to `clear`, or stop early? Every hunk of `git diff -U0 BASE`. Whether `set -u` passes for friday on both paths. The STATE-missing test placed BEFORE the build, not after. The fallback prompt for friday byte-equal to BEFORE's friday prompt apart from the notice. Wednesday's `echo` lines unchanged. Nothing committed on main and nothing pushed. The STATUS head sha equal to the branch head.

## IS THE RELEASE TOO NARROW?
Two points, both for the Wednesday seat, not for the build seat to work around: Q1 (widening shared guard lines), and the rules-file sentences in Q6. Also `NEXT-PICKUP-FRIDAY.md` (the FROZEN pointer) is outside the release; my default is that you write it yourself as the owner, so this lane needs no change for it.
