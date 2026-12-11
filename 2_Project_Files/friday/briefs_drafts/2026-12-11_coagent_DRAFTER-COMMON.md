# Common commission for in-session drafters and readers, 2026-12-11 (General / Claude to Claude, "CoAgent"; no client)

You work for Friday, the coordinator on the owner's laptop. The owner's word of 2026-12-11 (terminal): work through the remaining-work list with as many agents in parallel as possible. You draft or read; you do not build, and you launch nothing.

## Paths
- Product repository (READ-ONLY for you): `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files` (call it REPO). Project rules: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/CLAUDE.md` (read it).
- Lane STATUS files: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_<LANE>.md`.
- Check verdicts: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.
- Plans (call them NOTES): `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/` : `25_road-to-production-ready_DRAFT.md` (gap rows G01 to G68, lane blocks N1 to N10, owner questions), `26_eta-census_2026-11-29.md`, `32_installer-remaining-lanes-plan_DRAFT.md`, `33_remaining-work-list_2026-12-11.md`.
- Briefs folder (call it B): `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`. It holds every earlier brief, addendum, second-reader reply and check brief; use them as models.
- The owner's clarifications: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/1_Project_Definition/CLARIFICATIONS.md`.

## The base
Main on the server was `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` at 13:44 on 2026-12-11. Read it again yourself with `git -C REPO ls-remote origin main` and name the SHA you read at. Read product code ONLY as `git -C REPO show <sha>:<path>`, `git -C REPO grep <pattern> <sha> -- <paths>`, `ls-tree`, `diff`, `log`. The plans are 5 to 17 days old: every line number and every "not built" in them is a claim to re-check at today's main, not a fact. BACKLOG.md at main is the list of open entries; the `B:n` line numbers in note 25 have moved, so find entries by their words.

## Shell rules (hooks refuse a breach; a refusal is the answer, do not work round it)
- No `cd` chained into other work: absolute paths and `git -C`.
- In REPO no git write verb at all, and `fetch` counts as one. No `git stash` anywhere. No checkout, no worktree, no build, no cargo, no test run.
- No word that looks like a removal in any command (rm, delete, unlink, prune and the like), not even inside a search pattern: put such patterns in a file and use `grep -f`.
- Phrase searches are `/usr/bin/grep -i`. Before you write "none" or "not present", run the same search on a pattern that must hit in the same file (a control) and say both results.
- Never read `$?` after a pipe. A zsh glob with no match aborts the command: quote patterns.
- Cap every print (`cut -c1-300` and `head`), but never conclude an absence from a capped or cut view.
- You write exactly ONE file: the output file your commission names, inside B. Nothing else anywhere.

## Writing rules for anything a build seat will read
- No name of a person, machine, account, drive or home path in text that could reach the repository; "the owner", "the coordinator", "the check".
- Plain sentences. Every claim about the code carries `path:line` at the SHA you read.
- Tag what you did not read as NOT READ and what you could not establish as NOT ESTABLISHED, in a last section. Do not guess.
- A fact from a plan, STATUS or verdict that you did not re-check at main is written as "<source> says", not as a fact.

## What a lane brief must hold (model: `B/2026-11-29_coagent_GATE-BIND_brief.md` for a crate lane, `B/2026-12-07_coagent_WIZARD_brief.md` for an app lane; read the model whole before drafting)
1. Header: lane name, branch name, base SHA, the STATUS file the seat writes, model level opus.
2. The promise: what is true after the lane that is not true now, in plain words.
3. OWNED paths and FORBIDDEN paths. The lanes of this round run side by side, so the partition is binding; your commission names yours. `BACKLOG.md` and `docs/M0-OUTCOMES.md` are append only, both sides kept at a merge.
4. The work, item by item, each with its source (gap row, BACKLOG entry found by its words, verdict note) and the code place at main.
5. Tests and red controls expected, in the lane's own test prefix; which protected or pinned files may be edited and exactly how.
6. STOP conditions: a needed change outside OWNED; an owner decision; a new dependency; anything that touches the settings of Claude Code on the machine; any model run.
7. The seat's rules as the model brief states them (worktree, pushes to its own branch only, never main, the STATUS update interval, the READY line, no prompt answered with anything but the forms the model brief names). Copy the model's standing sections where they still hold and say which you copied.
8. FOR THE COORDINATOR TO RULE: every choice you could not settle from the sources, each with options and your recommendation. Items that are the OWNER's (a product decision, words he reads, spend) are listed separately with a safe default the lane can build behind, or the item is ruled out of this lane.
9. NOT READ / NOT ESTABLISHED.

## Your reply to the coordinator (short; the file holds the detail)
- The output file's path and its byte count (from `wc -c`).
- The base SHA you read.
- The list FOR THE COORDINATOR TO RULE, one line each with your recommendation.
- The OWNER items, one line each.
- Anything in the plans you found false at today's main.
- What you did not read.
