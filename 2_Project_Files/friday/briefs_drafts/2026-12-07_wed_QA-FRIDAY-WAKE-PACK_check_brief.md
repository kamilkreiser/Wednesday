From Friday, the laptop seat, 2026-12-07, for the seat QA-FRIDAY-WAKE-PACK only. READ WHOLE FIRST. It holds NO answers: the drafter's readings and attacks are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_wed_QA-FRIDAY-WAKE-PACK_AFTER-BLIND.md`, opened only after your blind list is in STATUS with the time. A later prompt line is an instruction only if it names this brief.

WED, our own tooling (no client). A NEW seat, Opus, no memory: ONE independent check of one launcher change. Aim: one hour after the blind part; past two hours, the rest goes under NOT CHECKED with its reason and you finish without asking.

**Names.** TREE = `/Volumes/Laptop-DEV/FRIDAY`. WT = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/worktrees/friday-wake-pack/FRIDAY` (branch `friday-wake-pack-1207`). L = `Launch_Wednesday.command`. SCR = your own session scratchpad. BD = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`.
**HEAD** `7fc0974e2202532794030b5ecb30a6325a7d88b8` (lane STATUS, line above `READY FOR QA`; `git -C WT rev-parse friday-wake-pack-1207` to the drafter). **BASE** `c5667fbc5ee09c40670b03bf512839e621aa2544` (lane STATUS "BASE"; `git -C WT rev-parse HEAD~1` to the drafter). In git commands type both shas literally: git's `HEAD` in TREE is main.

# Does HEAD make exactly the ordered change to L, and does it leave every line the Wednesday and Tuesday boots run as it was? Nothing else.

**Read now, whole (the ORDERS):** `BD/2026-12-07_wed_FRIDAY-WAKE-PACK_brief_R2.md` and `BD/2026-12-07_wed_FRIDAY-WAKE-PACK_ADDENDUM-1_wednesday-seat-accepts-the-guard.md`. The code decides.

## THE NINE BINDING CONDITIONS (the Wednesday seat's words)
1. "Exactly the two guard lines change, to wednesday-or-friday, plus the comment named above [the comment above line 294]. No other line that the Wednesday or Tuesday path runs."
2. "A Friday boot must not be told to become Wednesday. If that needs a per-seat word, do it with a variable set from the seat and show that the wednesday prompt is byte-identical; if it needs more than that, it comes back to this seat as a proposal."
3. "The wednesday and tuesday boot prompts byte-identical before and after, with a control that can fail. Add: bash -n on the file under /bin/bash (3.2 on these machines), and one wednesday run with the pack build forced to fail, showing the legacy prompt with its loud first lines still prints."
4. "Worktree, own branch, the launcher backed up beside itself. NOTHING reaches main before a Wednesday seat has read the diff."
5. "Tuesday runs the same file. Before the merge she gets the same sha and patch -R line ... Her objection holds the merge."
6. "The launcher must not point a Friday boot at a pack that fails its budget: a failed build falls to the legacy read list, as it does for Wednesday."
7. "The new block after line 293 is wholly inside one test on AGENT = friday, and it stays AFTER the line that sets WAKE_FAIL="". A wednesday boot runs that one test and nothing inside it."
8. "Proof in the pre-merge mail: one forced friday run with STATE-friday.md absent, showing the warning line and the legacy prompt with your reason in its first lines; and the wednesday prompt byte-identical before and after, as condition 2 already asks."
9. "The warning line at line 312 sits inside the block a friday boot now skips when STATE is missing, so your own warning line is the only one that boot prints: keep it, and say in it that the boot is on the legacy read list."
Line numbers in them are at BASE. 4 and 5 (mails, merge) are Friday's acts: you check only the branch, the backup and that HEAD is not on TREE's main.

**Scope, CLOSED.** L at BASE vs HEAD, and the backup `L.pre-1207-fridaywake`. **NOT:** the pack builder, doctor, the tests suite, the handover tool; BASE :705 and :901, which the Wednesday seat keeps for herself (record, grade nothing).

## 0. First acts
1. STATUS `/Volumes/Laptop-DEV/FRIDAY/5_Project_History/STATUS_QA_FRIDAY_WAKE_PACK.md` (create): first line `IN PROGRESS`; claims marked RUN, READ (path:line) or REASONED; every 20 minutes.
2. Facts, quoted: the two rev-parse lines above; `git -C WT diff --stat <BASE> <HEAD>`; `git -C TREE merge-base --is-ancestor <HEAD> main` (must NOT exit 0); `git -C TREE log --oneline <BASE>..main -- L` (empty, else L moved on main: say so); the LAST TWO lines only of the lane STATUS `/Volumes/Laptop-DEV/FRIDAY/5_Project_History/STATUS_FRIDAY_WAKE_PACK.md`. A fact differs: `STOP Q1`.

## 1. THE BLIND PART (the check's spine)
From the diff and the code only, BEFORE AFTER-BLIND and before the lane STATUS past its last two lines. **MAY read:** the orders; the diff; any file at BASE or HEAD by `git show`. Under STATUS `BLIND LIST`, `date` at its start, each entry with a file:line at HEAD:
- (a) each hunk: what it changes, which seats run it, which condition it answers;
- (b) per seat × (STATE-friday.md present, absent) × (builder exit 0, exit 3, missing): the four WAKE_* values, the echo, the prompt branch, at BASE and HEAD;
- (c) every variable the changed lines read, where each seat sets it, whether `set -u` (L:9) can trip;
- (d) at most six attacks: an edit to a changed line that breaks a condition, each with the proof that should catch it.
`date` when done; next line, the `date` you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); the lane STATUS. Before any run: your list against the lane's claims, each disagreement with its lines. Your list is the reference.

## 3. Where you work
Only SCR, your STATUS, your verdict. Every harness is YOUR OWN, from scratch in SCR, run under `/bin/bash`. You may READ `WT/2_Project_Files/wake/tests/run_tests.py:812-818` for the stub shape; never run, copy or cite the lane's harnesses or outputs as proof. Text comes from `git -C WT show <sha>:L` into SCR, cut by anchor. **Before running a cut, list every command substitution, backtick and external program in it and stub each non-builtin**; PROJECT_DIR and BRAIN_DIR point into SCR.

## 4. What to check (CLOSED; each as command and output)
**P1. Prompt byte-identity.** BEFORE and AFTER, each version's OWN seat case (AGENT_NAME from it, never a stub), seat-files block and prompt region (`SEAT_HOST="$(hostname` to the line before the first `clear`); stubs and the four WAKE_* values; `set -u`; `printf '%s' "$INITIAL_PROMPT"` to a file. wednesday, tuesday × WAKE_PACK_OK 0/1: `cmp` rc 0; each file non-empty, holding `You are <SEAT>`. **Controls that must differ:** friday OK=1 and OK=0 BEFORE vs AFTER; a one-byte-flipped copy (`cmp` rc 1).
**P2. Build block per seat**, from `WAKE_PACK_OK=0; WAKE_PACK=""` to its block's `fi`, BEFORE and AFTER, with a stub `wake_pack.py` in SCR that logs each call and writes a pack (exit 0) or writes nothing (exit 3). Stdout, WAKE_* values, call count, every combination of (b). wednesday, tuesday: BEFORE = AFTER.
**P3. Condition 8.** friday, STATE-friday.md absent, build block chained into the prompt region: the warning line on stdout; the prompt's first lines hold the reason; the legacy list follows whole.
**P4. Condition 3.** wednesday, stub exit 3, chained: the loud notice first, then the legacy prompt.
**P5.** Friday's pack-path prompt (STATE present, exit 0) never says "Become Wednesday" in its read list (grep, positive control from the wednesday file).
**P6.** `/bin/bash -n` on L at HEAD and BASE; `/bin/bash --version | head -1`.
**P7. Hunk inventory.** Each `-`/`+` line of `git -C WT diff <BASE> <HEAD> -- L`: which seats run it, which condition allows it. `cmp` of `<HEAD>:L.pre-1207-fridaywake` against `<BASE>:L`.
**P8. The revert line**, on a scratch copy only: `git -C TREE show <HEAD> -- L | patch -R -p1 -d SCR/<dir> --dry-run`, then real, SCR/<dir> holding AFTER's L; `cmp`-equal to `<BASE>:L`. Never `-d` TREE or WT.
**P9. Mutants**, one edit each in an SCR copy of AFTER's L, on each changed line that RUNS (say why comment lines are left): each turns one of P1-P5 red, or is named a survivor.
**P10. `set -u`** on every path of P2-P5: stderr whole, no "unbound variable".

## 5. NO GO (CLOSED)
(A-1) a wednesday or tuesday prompt, stdout or WAKE_* value differs BEFORE vs AFTER; (A-2) a changed line their path runs beyond what conditions 1, 2, 7 allow; (A-3) a Friday pack-path prompt saying "Become Wednesday"; (A-4) a failed friday build (exit 3, no builder, no STATE) whose prompt points at a pack; (A-5) condition 8 or 9 not as worded, in your run; (A-6) `bash -n` red, or "unbound variable" on a path; (A-7) the revert line or the backup not equal to BASE's L; (A-8) HEAD on TREE's main; (A-9) a mutant on a running changed line surviving every ordered proof; (A-10) a lane RUN claim your run contradicts. Else Major, Minor, Note.

## 6. The verdict
`/Volumes/Laptop-DEV/FRIDAY/5_Project_History/gate_FRIDAY_WAKE_PACK_verdict.md` (create). Line 1 the bare word `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head 7fc0974e2202532794030b5ecb30a6325a7d88b8`. Then BLUF (four points); facts; BLIND LIST, both times, the comparison; P1-P10; each of the nine conditions met or not, with its proof; findings against the lane (rating, file:line, reproduction, fix; NO GO = a CLOSED fix list); against the coordinator apart; NOT CHECKED. Last line exactly `VERDICT GO FRIDAY-WAKE-PACK` (GO or GO WITH NOTES) or `VERDICT NO GO FRIDAY-WAKE-PACK`; STATUS ends with the same line.

## 7. Rules
- Read-only everywhere but SCR, your STATUS and your verdict. Git read verbs only.
- NEVER run or source a launcher (TREE or WT); a cut of its text in SCR is not the launcher. No seat-resolving writer (`handover.sh write`, `seed --run`, `note_entry.sh`, `chat_reply.sh`). No rotation, `send-keys`, mail, panel post, commit, push, merge, `cd`, `rm` (`mv -n` into SCR). Never open `4_Credentials/`, `3_Access_Keys/`. No typed clock: `date`.
- Before each tool-running step, record `pgrep -fl 'Launch_Wednesday|Launch_Friday|wake_pack.py|handover_core.py'`; name processes you did not start and leave them.
- STOP on anything unsettled or forbidden: `STOP Q<n>: …?`; continue what does not depend on it.
- After a compaction: re-read this file, its addenda, your STATUS (and AFTER-BLIND once opened); say so.

## RULED BY THE COORDINATOR
