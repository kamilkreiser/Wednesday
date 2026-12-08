# LAUNCH ADDENDUM-7 (landing): second reader's findings, 2026-12-08 12:08-12:15 AEDT

Draft read whole: `LAUNCH_A7_landing_order_DRAFT.md`, `wc -l -c` 54 10604 [RAN]. Drafter's notes read whole. Model read whole: `2026-12-07_coagent_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md` (57 lines). Placeholders {{APP_CHECK}} {{MAIN}} {{HEAD}} {{READ_TIME}} left untouched.

Totals: BLOCKER 0, FIX 10, NOTE 12. Replace blocks: 11 (the "drafter" FIX takes two).

## Findings

### Every SHA and figure (all hold)
- NOTE (all correct) [RAN] in the project repo (`git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`): `cat-file -t` + `rev-parse` on each: `3266ab971e28b7827e26e761f420d412b02b1a5c` commit; `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` commit; `e2ada19652c98a211c7d1cc2fc31ca589260fc99` commit; `b60bc50a97735ea932aeb46962ba3d86e3ef7b4c` tree; `68cd610` → commit `68cd610ac1a5d54547917e7d088d26eca4047061`; `8349839` → commit `83498396501c8cb09d027fe855815b6dd35b558b`; `2f27833b8dd41664eade264d394c16c65604819e` commit.
  - `log -1 --format='%H %P %T' H` → `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c e2ada19652c98a211c7d1cc2fc31ca589260fc99 b60bc50a97735ea932aeb46962ba3d86e3ef7b4c` (one line, three fields, one parent).
  - `merge-base --is-ancestor M H` → rc=0. `merge-base --is-ancestor 2f27833b… H` → rc=0.
  - `rev-list --count M..H` → `13`. `log --merges M..H` → `68cd610 50fb78d 3266ab9 Merge commit '3266ab97…' into launch` and `8349839 2358d33 3f800cd Merge commit '3f800cde…' into launch`; `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa` is an ancestor of `M` (rc=0), so both are merge-ins of main, as the order says.
  - `diff --name-only M H` → 30 lines; `grep -c '^apps/desktop/'` → 30 (control); `grep -vc '^apps/desktop/'` → 0.
  - `rev-parse M:<p>` / `H:<p>`: `crates` 60efc937… both; `Cargo.lock` bc4b0a86… both; `BACKLOG.md` 8afa16b3… both.
  - `show H:Cargo.toml | sed -n 18,22p` → line 20 is `exclude = ["spikes", "apps/desktop"]`.
  - Card-id scan of the 4907 added diff lines M..H (pattern word-…-MMDD): 0; control, same pattern on `BACKLOG.md` at M: 2 hits. Personal-name scan of the diff and the 13 commit messages: 0 and 0; control on STATUS_LAUNCH.md (the lane's planted control lines): 6.

### ls-remote [RAN]
- `date` 12:08:42 AEDT 2026-12-08, then `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch' ls-remote origin main launch`, then `date` 12:08:44:
  `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c	refs/heads/launch`
  `3266ab971e28b7827e26e761f420d412b02b1a5c	refs/heads/main`
  Main is `M`, launch is `H` at 12:08. Friday still owns {{MAIN}}/{{HEAD}}/{{READ_TIME}}; this read does not fill them.

### Section 3 commands, run read-only against the worktree today [RAN]
- NOTE: `git -C '<wt>' rev-parse HEAD` → `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`. `rev-parse --abbrev-ref HEAD` → `launch`. `log -1 --format='%H %P %T' d3f9f3f…` → the same one line as above. `git --no-optional-locks -C '<wt>' status --porcelain | wc -l` → 0. `merge-base --is-ancestor M H` → rc=0. Every expected value in step 1 holds today. `--no-optional-locks -C` order is right (both are global options before the subcommand).
- NOTE: remote and key: `remote -v` shows one remote `origin`, the project's GitHub SSH URL for fetch and push (not quoted here: it carries an account name). `config --get core.sshCommand` is SET in the worktree and in the main repo (value not printed). No upstream is configured for `launch`; `push.*` unset; `core.hooksPath` unset; `.git/hooks` holds no non-sample hook. So `push origin <sha>:refs/heads/main` uses the same remote and key as the ADDENDUM-6 push of `launch` (STATUS line 1094). A server-side refusal (a protected main) would print `rejected`/`declined`, which step 2's refusal arm covers.
- FIX: quoting. All commands are valid in zsh and bash: `!` and spaces sit inside single quotes, so no history expansion and no word split; `'%H %P %T'` is single-quoted. The one risk is `<wt>`: it is DEFINED with its quotes (`'…/launch'`) and USED inside quotes (`'<wt>'`); a literal substitution gives `''/Volumes/…/launch''`, which is the path UNquoted and splits at the spaces (git would fail on `-C /Volumes/Laptop-DEV/!CODING/Claude` and a stray `to`). Line 42 settles it and ADDENDUM-6 line 5 used the same form without trouble, so this fails safe (an error, then the catch-all STOP), never a wrong landing. Still, the one irreversible command should be written out whole: FIX, block 8.
- FIX: step 1's fourth bullet, "prints `H`, then `P`, then `T`": the output is ONE line with the three ids separated by single spaces [RAN, above]. Give the line verbatim for a literal compare (block 7).
- FIX: line 42 "touch no other branch": the order itself pushes origin's `main`, which a literal seat can read as "another branch". Say which branch the push touches (block 9).

### STOP conditions [READ draft lines 30-42]
- NOTE: covered: main moved (step 1 and step 2 re-read, "take in which?"); origin's launch moved; HEAD/branch/tree/dirty/ancestry; push refused or rejected (a hook or a protected branch prints `rejected`/`declined`: covered); a push or `ls-remote` erroring without a refusal (line 42 catch-all, no second push); read-back after a successful push showing other values, or failing to reach origin (step 3 and line 42). A single-ref push is atomic, so "partly applied" can only mean "applied, but the client lost the answer": the read-back or its failure then STOPs with no second push, which is the safe side. The seat's local `main` (`18005d63ae1311df9649893060caf1f98510a4c1` [RAN], stale) is not used: "not via a local `main`" (step 2). No contradiction found.
- NOTE: two edges, both fail safe, no change needed: (a) if main and origin's launch BOTH differ in step 1 there are two STOP lines and only one can be last (the coordinator reads the quoted output anyway); (b) if main already reads `H` (someone landed it), step 1 STOPs with "take in which?", which is the wrong question but the right act.
- NOTE: "last line `MERGED LAUNCH`" matches the earlier lanes [RAN `tail -n 2` of STATUS_PC_UNINSTALL_GUARD_2.md → `3266ab971e28b7827e26e761f420d412b02b1a5c` then `MERGED PC-UNINSTALL-GUARD-2`]; step 4 orders the same pair.
- NOTE: STOP numbering [RAN `grep -n -i -E 'STOP Q[0-9]'` STATUS_LAUNCH.md → 266 and 294 only, both Q6; `grep -n -i -E 'Q[7-9]\b'` → none; control: Q6 lines 3]. "From Q7" holds. STATUS is 1125 lines / 109955 bytes at 12:08 [RAN], last two lines `d3f9f3f…` and `READY FOR QA LAUNCH`.

### Cited line numbers [RAN sed -n on each]
- Brief (`2026-12-06_coagent_LAUNCH_brief.md`, 286 lines): 205 holds "No network." and "Push only `launch`; never main; if `origin/main` moves, do not merge it until an addendum says so." 222 holds `(e) … last lines: the head SHA, then exactly READY FOR QA LAUNCH`. 230 is the heading "At the landing, the coordinator tells the owner", 231 the owner message (not cited in the order; see NOTE below).
- ADDENDUM-2 290 "main is not pushed" ✓; 296 "No landing." ✓. ADDENDUM-3 104 ✓, 110 ✓. ADDENDUM-4 57 ✓, 63 ✓. ADDENDUM-5 55: a push of `launch` "(a fast-forward of `H4`; no force)", it does NOT say "main is not pushed", but the order cites it only as "the push of `launch` only" ✓; 61 quoted word for word ✓. ADDENDUM-6 23 quoted word for word ✓; 81 the push of `launch` ✓; 84 `READY FOR QA LAUNCH` ✓; 87 quoted word for word ✓ (the elision is honest). ADDENDUM-6 line 5 defines `H5` = `2f27833b…` [RAN].
- Verdict (152 lines ✓): 1 ✓ verbatim; 3 "no real launch made (RULED 2)" ✓; 6 point 0 ✓; 32-48 cell (G) ✓; 95 "57 … 86 passed, 0 failed" ✓; 125 "NO GO reasons: none" ✓; 126 "Major: none. Minor: none against the lane." ✓; 128 N4-1 ✓; 129 N4-2 ✓; 130 N3-3/N3-4/N3-5 carried, N3-4 widened ✓; 133 the Minor under "Findings against the coordinator" (heading line 132) ✓; 147 ✓; 150 lists root `cargo test --workspace` as not run ✓.
- STATUS_LAUNCH.md: 266, 294 ✓ (above). 1077-1098 = PART D items 1-3 [RAN grep -n: `### PART D` at 1076, `STEP root exit 0 …` at 1079, the push `2f27833..d3f9f3f` at 1094, the ls-remote block to 1098] ✓. 1113-1122 = "Carried (R5)" (1113) to the `second_render_is_already_current` item (1122) ✓.

### Overtaken BY NAME: incomplete
[RAN `grep -n -i -E` for never main / not pushed / no landing / network / lands / do not merge / READY FOR, over the brief and all six addenda; each hit then read with sed -n.]
- FIX: "No landing" lines the order does not name: ADDENDUM-3 line 8 (R1: "… No other product change. No landing."), ADDENDUM-3 line 28 ("this is that addendum, and it still lands nothing"), ADDENDUM-4 line 13 (R1: "No product change, no test change, no landing."). Each is round-scoped, but section 1 says "BY NAME" and line 18 says every other line stands (block 3).
- FIX: network lines not named: ADDENDUM-2 line 28, ADDENDUM-3 line 30, ADDENDUM-4 line 27 and ADDENDUM-5 line 17, each "no network but the `ls-remote` lines …" plus that round's own push or fetch (block 4).
- FIX: last-line rules not named: brief line 7 (holds `READY FOR QA LAUNCH`; ADDENDUM-2 line 27 and ADDENDUM-4 line 26 cite it: "Brief line 7 and section 6 (e): the last line stays `READY FOR QA LAUNCH`"), and the ready lines ADDENDUM-2 293, ADDENDUM-3 107, ADDENDUM-4 60, ADDENDUM-5 58 (block 5).
- FIX: "Looked, nothing overtaken" (the model's line 14 has this, the draft has none): brief line 281 "You land AFTER lane SERVICES" is a landing precondition the seat will hold. It is met: SERVICES landed as `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa` (`log --grep services` on M → `3f800cd Merge commit 'd0da59a…' into services`; the SERVICES landing order names 3f800cd as its GO), which the lane took in at `8349839` and which is in `M` [RAN]. ADDENDUM-4 line 25 ("Landing waits for its verdict") is met by section 2 (block 6).
- NOTE: the network lines A2:28 and A4:27 also allow "the one `fetch` PART A step 2 allows"; the order's "No fetch" overrides correctly.

### Words, names and facts
- FIX: "drafter" (lines 12 and 22): the seat knows no drafter; the word points it at a draft process, and the order already tells it to read no draft. The model says "By the coordinator's git reads". Both claims are now re-proven [RAN above] (blocks 1, 2).
- FIX: the seat knows the observed launch as `H5` (ADDENDUM-6 line 5) and the verdict calls it `H0` (verdict line 3); the order gives only the full SHA. Name both, so the seat can tie section 1 to ADDENDUM-6 line 87 and to verdict line 6 (block 10).
- FIX: line 23 "57 and 86 passed" reads as "57 passed and 86 passed"; STATUS line 1080 is "57 `test result: ok` lines … 86 passed, 0 failed" (block 11).
- NOTE: Friday's inserted words "By the coordinator's ruling," (line 14) [READ]: true and grammatical; ADDENDUM-6 line 87 did set the test ("Whether the one real launch observed at `H5` stands for your new head is that check's finding"), and verdict line 6 / cell (G) is that finding. Kept.
- NOTE: line 25 "No root workspace check on `H`, by the coordinator's ruling": the drafter's QUESTION 2 asks Friday to rule it; if Friday has not, the phrase states a ruling that was not made. Facts behind it hold [RAN]: 0 paths outside `apps/desktop/`, root `Cargo.toml:20` excludes it. The lane's own `STEP root exit 0` (STATUS 1079) is only a build of the root daemon and CLI bins (ADDENDUM-4 line 43), not the root test suite, so it does not change verdict line 150.
- NOTE: personal/account/machine names in the draft: `grep -o -i -c -E 'kreiser|kamil|\bkam\b|github|wednesday|tuesday|macbook|@|card'` → 0; control `coordinator` → 7 [RAN]. No card id. The only file names are the brief, ADDENDUM-6's sent name, STATUS, and the verdict; none is a `_DRAFT`, `_FOR-FRIDAY` or findings file (the folder holds such siblings for every addendum, and line 5 forbids them).
- NOTE: brief lines 230-231 (the owner message) are stale ("It writes nothing into your Claude Code settings or sign-in folder"; "No real window has been opened yet") [READ]; that is Friday's message, not the seat's; nothing to change in the order (drafter's Q3 agrees).

### Against the model
- Model has a "Looked, nothing overtaken" bullet: the draft lacks it (block 6).
- Model places "A moved main gets a merge-in order from the coordinator." after step 1; the draft has it in section 1's STAND bullet. Equivalent.
- Model writes "By the coordinator's git reads" (blocks 1, 2).
- Model's section 4 names "What changes for the owner"; this draft has none. Not needed by the seat (the owner text is Friday's, verdict lines 138-142).
- Model gives the app check output line by line; here {{APP_CHECK}}, whose fill should be in that form (drafter's notes say so).

## Replace blocks

### REPLACE 1 coordinator not drafter (line numbers)
<<<OLD
[READ] by the drafter at 12:06
OLD>>>
<<<NEW
[READ] by the coordinator at 12:06
NEW>>>

### REPLACE 2 coordinator not drafter (git reads)
<<<OLD
- By the drafter's git reads in the project repository
OLD>>>
<<<NEW
- By the coordinator's git reads in the project repository
NEW>>>

### REPLACE 3 the unnamed no-landing lines
<<<OLD
- "No landing". ADDENDUM-2 line 296, ADDENDUM-3 line 110, ADDENDUM-4 line 63, ADDENDUM-5 line 61
OLD>>>
<<<NEW
- "No landing". ADDENDUM-2 line 296, ADDENDUM-3 line 8 ("No landing."), line 28 ("it still lands nothing") and line 110, ADDENDUM-4 line 13 ("no landing") and line 63, ADDENDUM-5 line 61
NEW>>>

### REPLACE 4 the unnamed network lines
<<<OLD
- Network. Brief line 205 "No network"; ADDENDUM-6 line 23
OLD>>>
<<<NEW
- Network. Brief line 205 "No network"; ADDENDUM-2 line 28, ADDENDUM-3 line 30, ADDENDUM-4 line 27 and ADDENDUM-5 line 17 (each "no network but the `ls-remote` lines" and that round's push or fetch); ADDENDUM-6 line 23
NEW>>>

### REPLACE 5 the unnamed ready-line rules
<<<OLD
- Last lines. Brief line 222 and ADDENDUM-6 line 84
OLD>>>
<<<NEW
- Last lines. Brief lines 7 and 222, ADDENDUM-2 lines 27 and 293, ADDENDUM-3 line 107, ADDENDUM-4 lines 26 and 60, ADDENDUM-5 line 58 and ADDENDUM-6 line 84
NEW>>>

### REPLACE 6 looked, nothing overtaken
<<<OLD
Every other line of your brief and ADDENDUM-1 to ADDENDUM-6 stands,
OLD>>>
<<<NEW
- Looked, nothing overtaken: brief line 281 ("You land AFTER lane SERVICES"): SERVICES landed as `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa`, which you took in at `8349839` and which is in `M`. ADDENDUM-4 line 25 ("Landing waits for its verdict"): the verdict is section 2's.
Every other line of your brief and ADDENDUM-1 to ADDENDUM-6 stands,
NEW>>>

### REPLACE 7 the log line verbatim
<<<OLD
prints `H`, then `P`, then `T`. Other:
OLD>>>
<<<NEW
prints one line, the three ids in full with one space between them: `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c e2ada19652c98a211c7d1cc2fc31ca589260fc99 b60bc50a97735ea932aeb46962ba3d86e3ef7b4c`. Other:
NEW>>>

### REPLACE 8 the push written out in full
<<<OLD
Then `git -C '<wt>' push origin d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c:refs/heads/main`
OLD>>>
<<<NEW
Then `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch' push origin d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c:refs/heads/main`
NEW>>>

### REPLACE 9 the one branch the push touches
<<<OLD
Other lanes are live: touch no other branch and no other worktree.
OLD>>>
<<<NEW
Other lanes are live: the one push of step 2 to origin's `main` is the only branch you touch; touch no other worktree.
NEW>>>

### REPLACE 10 H5 and H0 named
<<<OLD
the launch observed at `2f27833b8dd41664eade264d394c16c65604819e` stands for `H` (section 2)
OLD>>>
<<<NEW
the launch observed at `2f27833b8dd41664eade264d394c16c65604819e` (`H5` in ADDENDUM-6, `H0` in the verdict) stands for `H` (section 2)
NEW>>>

### REPLACE 11 the suite figures
<<<OLD
every `STEP` exit 0, 57 and 86 passed, 0 failed,
OLD>>>
<<<NEW
every `STEP` exit 0, 57 `test result: ok` lines, 86 passed, 0 failed,
NEW>>>

## Exactly-once proof
[RAN] `/usr/bin/python3 -I -c …` at 12:16, parsing this file's blocks against the draft: `blocks 11`; each marker 11 times (no stray marker); blocks 1 to 11 each `count 1` in the draft; `overlaps []`; all 11 applied in order with each OLD still occurring once at its turn; after applying, each placeholder ({{APP_CHECK}}, {{MAIN}}, {{HEAD}}, {{READ_TIME}}) occurs exactly 1 time; the order grows by one line (block 6).

BLOCKS: 11

## NOT CHECKED BY THE SECOND READER
- The pushed result: no push was run; whether the deploy key behind `core.sshCommand` may write `main` (it wrote `launch` at ADDENDUM-6) and whether origin protects `main` are unread.
- The key value of `core.sshCommand` and the remote's account (deliberately not printed).
- {{APP_CHECK}}, and {{MAIN}}/{{HEAD}}/{{READ_TIME}}: Friday's; my 12:08 ls-remote is no substitute for the read Friday stamps.
- ADDENDUM-1 to ADDENDUM-5 and the brief were read by grep and cited lines only, not whole; a forbidding sentence worded outside my patterns (never main / not pushed / no landing / network / lands / do not merge / READY FOR) would be missed.
- The verdict's content beyond the cited lines (120-142 read), and the check's evidence folder.
- STATUS_LAUNCH.md lines 1-1069 except the grep hits; whether the seat's pane state matches its STATUS.
- That `/private/tmp/ln-be9202` holds the seat's own files (only `ls -d` existence was checked).
- The drafter's Model 2 (SERVICES ADDENDUM-17) beyond lines 26-30.
