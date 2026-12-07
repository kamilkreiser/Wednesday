FOR FRIDAY: SERVICES ADDENDUM-17 (landing of 3f800cde), drafter's note, 2026-12-07

Files: order DRAFT `briefs_drafts/2026-12-07_coagent_SERVICES_ADDENDUM-17_landing-d0da59a_DRAFT.md`; fill program `friday/sv17_fill.py`.

VERIFIED AT SOURCE (read verbs only; repo `git -C '<repo>'`)
- `ls-remote origin main services`: main d0da59ae…, services 3f800cde… (as you hold).
- `log -1 --format='%H %P %T' 3f800cde`: parents 42510164… then d0da59ae…; tree 28306e8e… (as you hold).
- `merge-base --is-ancestor d0da59ae 3f800cde`: rc 0, so the push is a fast-forward.
- `rev-parse <each>:crates`: both 650570d8…, equal. `diff --name-only M L`: 38 paths, 37 under apps/desktop + BACKLOG.md; outside apps/desktop only BACKLOG.md; 0 paths under crates/docs/scripts/root Cargo/deny. `diff --numstat M L -- BACKLOG.md`: 124 0.
- Worktree `rev-parse HEAD` = 3f800cde, branch `services`. Seat's STATUS (2030 lines) ends `3f800cde…` / `READY FOR LANDING CHECK SERVICES`; ADDENDUM-16 section at lines 1893-2030; highest STOP used is Q12, so the order starts at Q13.
- `/private/tmp/mc-pr4d0.out` tail: `MERGE CHECK OK pair-restart d0da59ae…` / `MERGE_CHECK_EXIT 0` (the root run on M; note its label is pair-restart).
- Every overtaken line in the order's section 1 was found by grep with its line number in the final files (brief, ADDENDUM-1…16); ADDENDUM-1, -2, -4, -7 hold none.
- Labels: C-1 (verdict L329), C-2 (L330), C-3 (L331), C-7 (L335), N4 (L323), ADDENDUM-10 item 2 (ADDENDUM-10 L9; ADDENDUM-16 L20; STATUS L2012/2026). "End's restart … adoptable one answers" is NOT in the verdict or BACKLOG: it is your own point 6 in `gate_SERVICES_R6_verdict_READ.md` L66 (verdict silent; it names End's restart only as race (ii)(b), L254/L265). The order points there.
- `/private/tmp/ac-sv16.out` (read with cat, folder not touched): at my read it had ALREADY ENDED, 12 lines, `APP CHECK OK services 3f800cde…`, `MERGE_CHECK_EXIT 0`, base d0da59ae, `scope OK`, `app tests exit 0; ok lines 43; failed lines 0`, four deny exit 0. I did NOT run the fill against it.

NOT VERIFIED (3)
1. Pane %36 is the SERVICES seat (no tmux read). The order names no pane.
2. "Friday decided no root check on 3f800cde": your ruling, taken as given; the order states it as yours with its reason.
3. The clock time of the fresh ls-remote: yours to give to the fill.

RULINGS YOU NEED
1. First line: you asked for "replies and wraps go to friday-laptop-agent@agentmail.to, as the model does it". The model (PAIR-RESTART ADDENDUM-5) names NO mail address, and the SERVICES brief line 5 says the seat has no mailbox. I wrote both: your address, and "report in STATUS as always". Keep, or drop the address?
2. Count mismatch: seat's run on L gave 44 `test result: ok` lines (STATUS L1988); your app check gave 43. The order lists it under WHAT DOES NOT STAND as "not accounted for" (filled from the app check by {{AC_OK_COUNT}}). Keep, explain, or drop?
3. Brief line 269 "(Friday runs it [check.sh] at landing)": I named it overtaken for Friday (root run on M, not L); the seat part stands. Agree?
4. I added one item you did not list: the owner's acts of brief section 8 (L274-282) as not done. Keep?
5. Brief L287-288 ("At the landing, the coordinator tells the owner") stands and is yours; its "A program it did not start is never stopped" should be weighed against C-1/C-3 before you say it. Not in the order.
6. N6 grade conflict (Minor at verdict L295, Note at L17/L325) and the 2b pointer (`mod.rs:869-870` vs `:874-875` at H, READ L79) are named in the carried notes. Keep?

POINTER LINE FOR THE SEAT (after you rename DRAFT to final and fill)
New file from Friday: /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_SERVICES_ADDENDUM-17_landing-d0da59a.md

HOW TO FILL
1. Copy the DRAFT to the final name (without `_DRAFT`), after your edits from the rulings.
2. Read `git -C '<repo>' ls-remote origin main services` fresh (main d0da59ae, services 3f800cde) and note HH:MM.
3. `python3 /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/sv17_fill.py '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_SERVICES_ADDENDUM-17_landing-d0da59a.md' HH:MM`
   It reads /private/tmp/ac-sv16.out, refuses (exit 1, `sv17_fill: REFUSED: …`) unless the file is exactly the 12 success lines (branch/head/want/base line with 3f800cde and d0da59ae, scope OK, build 0, tests 0 with failed 0, four deny 0, `APP CHECK OK services 3f800cde…`, `MERGE_CHECK_EXIT 0`), refuses a `_DRAFT` path, asserts each of {{AC_LINES}}, {{AC_EXIT_LINE}}, {{AC_OK_COUNT}}, {{LSREMOTE_TIME}} matched once and none is left, writes in place.
PROOF (scratch `/private/tmp/claude-501/s/996942386714/scratchpad/sv17/`): bad.out (7 lines, tests 101, MERGE_CHECK_EXIT 6) → REFUSED rc 1; good.out (12 synthetic lines) → filled rc 0, 0 `{{` left; second run on the filled copy → REFUSED rc 1 (placeholder found 0 times); DRAFT path → REFUSED rc 1.
