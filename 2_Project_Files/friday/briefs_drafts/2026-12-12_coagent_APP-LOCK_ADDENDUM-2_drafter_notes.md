STATE: DONE 18:15:39 AEDT

# Drafter notes: APP-LOCK ADDENDUM-2 (the landing step)

Order: `2026-12-12_coagent_APP-LOCK_ADDENDUM-2_landing-step_DRAFT.md` (46 lines, 7362 bytes at 18:14:54). Drafter opened 18:12:55 AEDT. I wrote nothing but these two files and made the empty scratch folder `/private/tmp/claude-501/s/963423168416/scratchpad/al2/` (unused).

## 0. Facts that differ from Friday's brief to me (first, as asked)
- None of the git facts differ. Friday's 18:12 reads hold at 18:13:10, 18:14:01 and 18:14:57 (section 2).
- One output differs in FORM from what the model shows: `ls-remote` prints `app-lock` BEFORE `main` (git prints the refs by name). The model's 1c listed `main` first because `main` < `scanner-wire`. The order's 1c and 3 give the lines in the order git printed them, and 1c says so.
- The verdict's line count: Friday's brief says 131 lines. `wc -l` prints 130 (13834 bytes; last byte `0a`; 130 newlines, 0 CR, no odd line separator, by python). My Read tool numbered 131. Every verdict line I cite (1, 54, 75, 100) was re-made by grep -n and matches. Nothing in the order depends on the count.

## 1. Reads (whole, with times)
- 18:12:55 the model `2026-12-12_coagent_SCANNER-WIRE_ADDENDUM-4_landing-step.md`, whole (wc 18:13:04: 46 lines, 6980 bytes).
- 18:12:55 the verdict `gate_APP_LOCK_verdict.md`, whole (130 lines by wc, 13834 bytes).
- 18:13:04 the brief `2026-12-12_coagent_APP-LOCK_brief.md`, whole (167 lines, 30337 bytes).
- 18:13:04 ADDENDUM-1 `2026-12-12_coagent_APP-LOCK_ADDENDUM-1_seat-ended-at-1644.md`, whole (73 lines, 13464 bytes).
- 18:13:05 STATUS_APP_LOCK.md, whole (208 lines, 20029 bytes). Last two lines (grep -n at 18:13:29): `207:4e6673a3e92e539b97cfbb142682ef680f11bb2f`, `208:READY FOR QA APP-LOCK`.
- 18:13:29 STATUS_SCANNER_WIRE.md, last 3 lines: blank, `7034b233cfd781eec5802c97550e67fd95d0bacb`, `MERGED SCANNER-WIRE`.
- 18:13:36 `0_Brain/tasks/EXPIRING-GRANTS.md` line 12 holds the row "FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list …" (grep -n -F). Its NOT-covered list names deploy, publication, history rewrite: a fast-forward push of a checked head to `main` is none of these, and the row's own reading names "Friday's merge check".

## 2. Commands I ran, literal, with output
1. 18:13:10 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/main refs/heads/app-lock`
   `4e6673a3e92e539b97cfbb142682ef680f11bb2f	refs/heads/app-lock` / `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main`
2. 18:13:14 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' log -1 --format='%H %P %T' 4e6673a3e92e539b97cfbb142682ef680f11bb2f`
   `4e6673a3e92e539b97cfbb142682ef680f11bb2f 7034b233cfd781eec5802c97550e67fd95d0bacb 5ad40fa53d6ee698d3cc67c7465591d89b70afa5`
   The same against R printed the same line. `git -C R rev-parse refs/heads/app-lock` and `git -C '<wt>' rev-parse HEAD` both printed `4e6673a3e92e539b97cfbb142682ef680f11bb2f`. The order's 1a is the WORKTREE form (the seat runs it there), and that is the one I quote.
3. 18:13:15 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' merge-base --is-ancestor 7034b233cfd781eec5802c97550e67fd95d0bacb 4e6673a3e92e539b97cfbb142682ef680f11bb2f; echo "rc=$?"` printed `rc=0` (`;` not a pipe). Control, reversed SHAs: `control rc=1`.
4. 18:13:21 `git -C '<wt>' ls-remote origin main app-lock` (short patterns, the model's form): the same two lines as 1. The order uses the full refs (the brief's form at its line 41 and ADDENDUM-1 line 21), since a short pattern `main` matches any ref ending in `/main`.
5. 18:14:01 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' ls-remote origin refs/heads/main refs/heads/app-lock`: the same two lines, app-lock first (the order's 1c "read so at 18:14").
6. 18:14:01 `rev-parse --disambiguate=7034b23` printed one SHA, `7034b233cfd781eec5802c97550e67fd95d0bacb`; `--disambiguate=4e6673a` printed one, `4e6673a3e92e539b97cfbb142682ef680f11bb2f`. So 7 characters are unique in R today and git's push line should use them; `cat-file -t` of the head: `commit`.
7. 18:13:36 `grep -n -F -e '-> main' STATUS_SCANNER_WIRE.md`: line 491, the push that landed printed `"   1d4f136..7034b23  7034b233cfd781eec5802c97550e67fd95d0bacb -> main", rc=0`. The APP-LOCK expected line `   7034b23..4e6673a  4e6673a3e92e539b97cfbb142682ef680f11bb2f -> main` is that form with these SHAs: expected form, copied from the model, NOT RUN.
8. 18:14:57 final `ls-remote` as in 1: unchanged.
9. STOP lines in STATUS_APP_LOCK.md: `grep -i -c 'stop q'` 0, control `grep -i -c 'in progress'` 18 (18:13:36). No STOP was ever written by the lane.

## 3. Line numbers cited in the order (re-made by grep -n, 18:14:18)
- Brief line 7: "Its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA APP-LOCK`".
- Brief line 28: "An independent check follows your READY, then the coordinator lands it. You never land anything."
- Brief line 103: "`git -C '<wt>' push origin app-lock` (never `-u`, never main, never force)".
- Brief line 140: "No network but `ls-remote` and the one push of `app-lock`."
- Brief line 145: "**Never:** a push to main or to any branch but `app-lock`, a force push, …".
- ADDENDUM-1 line 17: "Nothing else is replaced. The slot rule, …, the Never list, the outcome rows of 4.9 and F1 stand as written."
- ADDENDUM-1 line 73: "The last line of STATUS keeps the brief's three forms."
- Verdict line 1 (VERDICT GO WITH NOTES, head 4e6673a3…), line 54 (Point 5), line 100 (coordinator finding 1).
- `BACKLOG.md` line 2476 at the head (`git show 4e6673a3…:BACKLOG.md | grep -n -i 'has no CI'`): the Symptom line ending "and the repository has no CI".
- Not overtaken, deliberately: brief line 126 "never force" and line 134 "On any STOP: no push": both agree with the order.
- STOP labels: brief line 134 names Q1 to Q6 and Q-DISK; ADDENDUM-1 line 70 adds Q7. Next free: Q8.

## 4. Friday's rulings laid against the text
1. Issued only after the clean-clone check: APPLIED. Authority carries the one placeholder `Friday's clean-clone check: <FILLED AT ISSUE: the head.txt line and time>.`; the header carries the one `<HH:MM>`. Count by grep: 1 and 1. Authority otherwise as the model, behind "the first independent check" (the model says "second").
2. Byte for byte, no new commit; the CI wording not made: APPLIED, one clause in "What is NOT in this order".
3. Main not 7034b233 at the read before the push: STOP, no push, no merge-in: APPLIED (1c and the table's second row).
4. The table: APPLIED. 10 rows, each with 2 non-empty cells (checked by program). Walked: every 1a/1b failure hits row 1; 1c with main moved hits row 2 even when app-lock also differs (first applies); 1c other failures row 3; step 2 failures split into non-fast-forward (row 4), hook or host (row 5), network (row 6), rc 0 without the line (row 7); a clean push followed by a bad read back hits row 8 before row 9; the success row 9 needs rc 0, the line, and both Z; row 10 catches the rest. No result reaches two rows before the first match, and none reaches none.
5. Parked or second seat: APPLIED in the first paragraph (re-read this file, brief lines 7, 28, 103, 140, 145, ADDENDUM-1 lines 17 and 73, the last 30 lines of STATUS). DIFFERS slightly: I added "the last 30 lines of STATUS" so a second seat sees the READY lines; drop it if unwanted.
6. Stop after `MERGED APP-LOCK`, only ref touched is main: APPLIED (step 4 and the last sentence of "What is NOT in this order").
- Not numbered RULED in the order: the model has no RULED section, so the rulings are folded into the sections.

## 5. Questions for Friday
1. The order says `MERGED APP-LOCK` is "a fourth last-line form, added by this order" to brief line 7 and ADDENDUM-1 line 73. The model did not say this for SCANNER-WIRE. It is outside "What this order overtakes" on purpose (that list names only the push sentences, per your ruling). Keep it in step 4, or drop it?
2. Should the expected push line allow a longer abbreviation of the same two SHAs? Today 7 characters are unique (section 2 item 6), so I left the line exact, as the model does.
3. The file is named `_DRAFT`; ADDENDUM-1 line 14 tells the seat that `_DRAFT` files are working copies, and brief line 148 wants a name holding `_coagent_APP-LOCK_ADDENDUM-2` ending `.md`. Issue it as `2026-12-12_coagent_APP-LOCK_ADDENDUM-2_landing-step.md` (no forbidden word)?
4. The order says the worktree's scratch folder `/private/tmp/apl-259b05` stays (the model named its own scratch folder). Right folder? It is the one ADDENDUM-1 line 7 and STATUS line 3 name.

## 6. Wrong or odd things found
- Verdict: Friday's brief counts 131 lines; `wc -l` says 130 (section 0). The verdict's coordinator finding 1 quotes "has no CI" at BACKLOG.md:2476: confirmed at the head. Its source is the brief's own line 24 "There is no CI" and line 94 (the entry template): the wording fault is the coordinator's brief, as the verdict says.
- Brief: none that touches this order. Line 103's read back `ls-remote origin app-lock main` uses short patterns; harmless today.
- Model: its 1c lists the two lines in name order, which only matched by chance of the names; carried as "in the order git printed them".
- Rulings: none wrong. Ruling 1's Authority keeps "the owner's standing go of 2026-12-11": the grants row says the go was given "Fri 2026-12-11 about 14:00": consistent.
