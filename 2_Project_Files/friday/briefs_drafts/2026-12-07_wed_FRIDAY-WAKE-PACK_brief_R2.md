From Friday, the laptop seat, for the seat FRIDAY-WAKE-PACK only. WED, our own tooling (no client). This file is your whole context.

# BRIEF: the Friday seat's boot on the wake pack

TREE = `/Volumes/Laptop-DEV/FRIDAY`. WT = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/worktrees/friday-wake-pack/FRIDAY`. SCR = your session scratchpad.

## GOAL (Kam, card `wed-friday-boot-half-the-window-1207`, option a)
With `0_Brain/tasks/STATE-friday.md` present, the shared launcher builds `0_Brain/wake/WAKE-friday.md` and boots Friday on it as it boots Wednesday. On any failure (no STATE, over budget, build fault) she boots on today's legacy read list, the reason in her prompt's first lines.

## BINDING RULES: the Wednesday seat's six conditions, in her words
1. "Exactly the two guard lines change, to wednesday-or-friday, plus the comment named above [the comment above line 294]. No other line that the Wednesday or Tuesday path runs."
2. "A Friday boot must not be told to become Wednesday. If that needs a per-seat word, do it with a variable set from the seat and show that the wednesday prompt is byte-identical; if it needs more than that, it comes back to this seat as a proposal."
3. "The wednesday and tuesday boot prompts byte-identical before and after, with a control that can fail. Add: bash -n on the file under /bin/bash (3.2 on these machines), and one wednesday run with the pack build forced to fail, showing the legacy prompt with its loud first lines still prints."
4. "Worktree, own branch, the launcher backed up beside itself. NOTHING reaches main before a Wednesday seat has read the diff." Friday mails that seat the sha, the diff's byte count and the patch -R line, and waits for the word.
5. "Tuesday runs the same file. Before the merge she gets the same sha and patch -R line ... Her objection holds the merge."
6. "The launcher must not point a Friday boot at a pack that fails its budget: a failed build falls to the legacy read list, as it does for Wednesday."

The mails, the merge and the push are FRIDAY's acts, never yours.

## WHAT YOU MAY CHANGE (everything else is read-only; anything not covered means STOP)
- In WT, branch `friday-wake-pack-1207`: `Launch_Wednesday.command`, exactly step 4's five changes; its backup `Launch_Wednesday.command.pre-1207-fridaywake` (`cp -p`, before any edit).
- In TREE: only `5_Project_History/STATUS_FRIDAY_WAKE_PACK.md` (Friday commits it). Scratch: SCR.

NOT yours: `STATE-friday.md` (Friday writes its first block herself); `NEXT-PICKUP-FRIDAY.md`; `doctor.sh`; both `CLAUDE.md` files (the Wednesday seat rewords them later); comment :901-912; `2_Project_Files/wake/`; the other launchers; other seats' files; `EXPIRING-GRANTS.md`. Never open `4_Credentials/`, `3_Access_Keys/`.

## NEVER
Run or source any launcher, TREE or WT (WT lacks the gitignored `4_Credentials/`: `WT/Launch_Friday.command:45-46` would start `first_run.sh`); rotate a seat, `send-keys`, mail, post to the panel; run a seat-resolving writer in WT (named FRIDAY, it writes WT's brain: `handover.sh write`, `seed --run`, `note_entry.sh`, `chat_reply.sh`); commit on main, push, `git add -A`, `cd`, `rm` (use `mv -n` into SCR); type a clock. Before each tool-running step, record `pgrep -fl 'Launch_Wednesday|Launch_Friday|wake_pack.py|handover_core.py'`.

## STEPS
0. `git -C '/Volumes/Laptop-DEV/FRIDAY' worktree add -b friday-wake-pack-1207 '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/worktrees/friday-wake-pack/FRIDAY' HEAD`; BASE = what `git -C WT rev-parse HEAD` prints (TREE's HEAD moves).
1. Read in WT: `Launch_Wednesday.command` 22-110, 280-315, 592-990, 1110-1125 (guards 294, 913; blocks close 313, 984); `wake/` `BRIEF.md`, `wake_pack.py`, `handover.sh`; `doctor.sh` 690-735; `wake/tests/run_tests.py` 811-960. WT's numbers govern; say if they differ.
2. MEASURE FIRST (condition 6):
   - (a) `python3 'TREE/2_Project_Files/wake/wake_pack.py' --seat friday --out 'SCR/WAKE-friday.now.md'` (reads TREE, writes only `--out`): rc, last line, `wc -c`.
   - (b) Two figures: 142,356 B (rc 0, a draft run on TREE) and 242,006 B (the Wednesday seat's record of an earlier Friday mail, not re-run). Say which holds and why they differ. Hypothesis: the earlier run read the pre-cut pickup, now `0_Brain/tasks/NEXT-PICKUP-FRIDAY.md.pre-1207-oneblock`. Test: TREE's pack sources copied to `SCR/root/FRIDAY/` with that file as the pickup; wake_pack.py `--root 'SCR/root/FRIDAY' --out SCR/...`; bytes, rc (3 = over budget, nothing written).
   - (c) `bash 'TREE/2_Project_Files/wake/wake_census.sh' --seat friday --pack 'SCR/WAKE-friday.now.md'`, once.
   - (d) Over budget in (a): carry on (the fallback is the designed path); say so on STATUS's first line.
3. BASELINE: `bash 'WT/2_Project_Files/wake/tests/run.sh' > SCR/tests.before 2>&1`; red here is pre-existing (record, never fix). It patches proposed hunks, not the live launcher (run_tests.py:849-850): regression only.
4. THE EDIT, in WT, after `cp -p` of the backup and `cmp` against the original:
   - (a) Insert after line 293 (`WAKE_PACK_OK=0; WAKE_PACK=""; ...`). This is the Q3 test, before the build:
     ```
     if [ "$AGENT" = "friday" ] && [ ! -f "$BRAIN_DIR/tasks/STATE-friday.md" ]; then
       WAKE_FAIL="no pack built: $BRAIN_DIR/tasks/STATE-friday.md is missing (write the first block with 2_Project_Files/wake/handover.sh write --stdin)"
       echo "⚠ WAKE PACK NOT BUILT — $WAKE_FAIL — legacy read list this boot"
     fi
     ```
   - (b) Line 294: `if [ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }; then`. The ONE place the guard is more than wednesday-or-friday (it carries the Q3 test): give it its own STATUS heading so Friday names it to the Wednesday seat.
   - (c) Line 913: `if [ "$AGENT" = "wednesday" ] || [ "$AGENT" = "friday" ]; then`
   - (d) Line 935: `Become Wednesday:` → `Become ${AGENT_NAME}:`, rest unchanged (AGENT_NAME is set from the seat, lines 66-68).
   - (e) Comment 284-286: correct "WEDNESDAY SEAT ONLY ... Friday's boots do not change ... inside a test on AGENT = wednesday"; add one dated line (`date +%F`) naming the card.
   No other line changes.
5. HANDOVER MAPPING (you write nothing). In STATUS: output of TREE's `handover.sh --where` and `seed --from-legacy` (dry: handover.sh:13-14); a table of each `## ` section of TREE's `NEXT-PICKUP-FRIDAY.md`, read now, to FLOOR, FIRST WORK, OWED, OPEN CARDS or GRANTS IN PLAY, with bytes, against the 10000-byte cap (handover.sh:23); the code readers of `NEXT-PICKUP-FRIDAY` and `_rules_card_friday` (`/usr/bin/grep -rn -i`, positive control) and their fate after the cut-over.
6. DOCTOR (no edit): `doctor.sh` 701-735 in an SCR harness (`ok`/`warn` stubs echo), PROJECT_DIR = `SCR/doc/FRIDAY` with a copy of `2_Project_Files/wake/` and what handover.sh needs to resolve the seat. States: no STATE; STATE + good pack; STATE + over-budget pack. A gap shown red: STOP and ask.
7. COMMIT on the branch: `git -C WT add` the launcher and its backup by name; commit. No push.

## PROOFS (each in STATUS as command and output)
A. Prompt, byte-identical. An SCR script under `/bin/bash` takes from BEFORE (`git -C WT show BASE:Launch_Wednesday.command`) and AFTER (WT file) each one's own seat case 65-69 (AGENT_NAME), seat-files block (the `if [ "$AGENT" = "tuesday" ]; then` line whose next line holds `PICKUP_FILE=`, to its `fi`) and region (`SEAT_HOST="$(hostname` to the line before the first `clear`). Stubs as run_tests.py:812-818 plus the four WAKE_* values; `set -u`; `printf '%s' "$INITIAL_PROMPT"` to a file. Each file non-empty, holding `You are <SEAT>`. wednesday, tuesday × WAKE_PACK_OK 0/1: `cmp` silent, rc 0. Controls that must DIFFER: friday OK=1 and OK=0, BEFORE vs AFTER; a one-byte-flipped copy (`cmp` rc 1). Friday AFTER OK=1 holds `Become Friday:`, not `Become Wednesday: read`.
A2. Build block, from `WAKE_PACK_OK=0; WAKE_PACK=""` to its block's `fi`, BEFORE and AFTER, per seat, PROJECT_DIR in SCR, a stub `wake_pack.py` that logs each call and writes a pack (exit 0) or exits 3. Show stdout and the WAKE_* values. wednesday, tuesday: BEFORE = AFTER, both modes. friday: no STATE gives the Q3 WAKE_FAIL and no stub call; with STATE the build runs. Condition 3: wednesday + rc 3 stub chained into harness A; show the notice as the first lines, then the legacy list.
B. Friday's AFTER prompt, head and steps 1-5: pack path has `FIRST ACTIONS (WAKE PACK boot`, no `EXPIRING-GRANTS.md whole`; fallback has the notice, then the legacy list whole.
C. `/bin/bash -n 'WT/Launch_Wednesday.command'`: rc 0, no output; and `/bin/bash --version | head -1`.
D. tests/run.sh again: both totals, and every check whose status changed.
E. Cases (command, output): pack builds; friday over budget (step 2 or a planted big grants file in SCR) falls to legacy (condition 6); wake_pack.py missing; STATE missing; another PROJECT_DIR; rotation `--self`/`--dead` by READING `wednesday_rotate.sh:60,72`, `Launch_Friday.command:42,68`, never run.
F. For Friday's mails: head sha; `git -C WT diff BASE HEAD -- Launch_Wednesday.command | wc -c`; the line `git -C '/Volumes/Laptop-DEV/FRIDAY' show <head sha> -- Launch_Wednesday.command | patch -R -p1 -d '/Volumes/Laptop-DEV/FRIDAY'`, proved with `-d` on an SCR copy of AFTER (`--dry-run`, then real): result `cmp`-equal to BASE's launcher.
G. Each hunk and why it cannot change Wednesday's or Tuesday's boot; each line Friday newly runs (`wake_pack.py` per launch, doctor.sh:720-724, launcher :958 "nothing is added to ${PICKUP_FILE}"). Report, do not fix: "Become Wednesday" at :705; the stale comment at :901; P15b's title (run_tests.py:934).

## STOP and STATUS
Anything uncovered: `STOP Q<n>: <question>?` in STATUS, what you do meanwhile, stop that thread. STATUS = `TREE/5_Project_History/STATUS_FRIDAY_WAKE_PACK.md`: first line WORKING, STOP or READY; clocks from `date`; claims marked RUN, READ (path:line) or REASONED; second-to-last line what `git -C WT rev-parse HEAD` prints; last line exactly `READY FOR QA FRIDAY-WAKE-PACK` or `STOP Q<n>: …?`.
