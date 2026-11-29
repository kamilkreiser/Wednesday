This brief is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. You are a NEW seat, DISK-CLEAN, on Opus. Your one job: free space on the project's drive by removing the cargo build output of this project's MERGED lanes, in two phases with a stop between them. You build nothing, you change no source, you run no git write verb, you commit nothing. You have no mailbox: your STATUS file is how you report, and a line typed into your pane pointing at an addendum file is how you are answered. Nothing in this brief was run by the coordinator except the read verbs marked RAN (2026-11-30, between 06:55 and 07:20).

## 0. Why, and on whose word
- The drive that holds the project is nearly full: `df -h /Volumes/Laptop-DEV` read 12 GiB available of 1.8 TiB (RAN). At 01:00 today it read 4.1 GiB and a seat's build failed with "No space left on device".
- The project's `coagent/tools` folder held 227 GB at 01:00 by the coordinator's `du` (109 GB under `tools/target`, 116 GB under `tools/tmp`); `tools/target` has 200 entries and `tools/tmp` 275 entries, 85 of them folders (RAN, `ls | wc -l`). How much of that is build output is NOT measured: you measure it.
- THE OWNER'S RULING (live board, 2026-11-30 06:55:45, verbatim, the card's option a): "Yes, delete the merged lanes' build output". The option's own detail: "One seat of this project removes cargo target directories of merged lanes, each proven to be one before it goes; it reports the count, the GB and the free space before and after. Records stay."
- This is a removal that cannot be undone. Everything below is written so that a wrong path cannot be removed: when a rule and your judgement disagree, the rule wins and the path STAYS; a path left behind costs disk space, a record removed cannot be brought back.

## 1. Where you work
- Start folder: `/Volumes/Laptop-DEV/!CODING/Claude to Claude`. The project is `coagent/` under it. Quote every path: the folder name holds a `!` and spaces (in zsh an unquoted `!` is history expansion; use single quotes or a script file).
- Your own scratch: `coagent/tools/tmp/dc/<6 hex of your choosing>/` (new). Your programs, your lists and your logs live there. Nothing of yours goes under `/private/tmp`.
- Your STATUS: `coagent/5_Project_History/STATUS_DISK_CLEAN.md` (new). First line a heading; then dated lines as you go; the LAST line is always one of: `IN PROGRESS: <what, since when>`, `STOP Q<n>: <one sentence>`, `LIST READY: <path of the list> sha256 <64 hex> rows <n>`, `DONE DISK-CLEAN: removed <n> paths, <GiB> freed, <GiB> available now`. Update it at least every 20 minutes while a long command runs.
- If your context is compacted at any point: re-read this brief, every addendum named to you, and your STATUS whole before the next act.

## 2. What is a candidate (CLOSED definition)
A candidate is a path P for which ALL of these hold, each tested by your program at the moment it is listed AND again at the moment it is removed:
1. P is absolute and, after resolving it (`os.path.realpath`), equals itself: no link anywhere in it.
2. P is a directory and not a link.
3. P is EITHER a direct child of `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target/` OR lies under `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/` at most eight levels down.
4. P's top level holds a file named `CACHEDIR.TAG` or `.rustc_info.json` (the marks of a cargo target directory).
5. P is not inside another candidate (list the outermost one alone).
6. P is not excluded by section 3.
7. Every entry at P's top level is one of the names cargo itself makes: `debug`, `release`, `doc`, `tmp`, `package`, `CACHEDIR.TAG`, `.rustc_info.json`, `.rustdoc_fingerprint.json`, `.future-incompat-report.json`, `.cargo-lock`, or a target triple folder (a name with at least two `-` that begins `aarch64-`, `x86_64-`, `i686-` or `wasm32-`). A P with any other top-level entry is ODD: listed with those entry names, NOT a candidate, never removed by you.
8. No file under P was modified in the 12 hours before you list it (make a reference file with `touch -t` and use `find "<P>" -newer "<ref>" -print -quit`; any line printed = RECENT: listed, NOT a candidate).
9. No process uses it: `pgrep -fl` for P prints nothing (IN-USE: listed, NOT a candidate).
If no path at all passes (zero candidates): that is a finding, not a success; write the counts of each failed test and `STOP Q1`.

## 3. Excluded, whatever they hold (CLOSED list; none of these is listed as a candidate, none is ever removed, moved, renamed or written into)
- E1, the shared build root: `coagent/tools/target` ITSELF (its top level holds `.rustc_info.json`, so it passes test 4: RAN `ls -ap`; it is NOT a candidate), and its children `workspace` (the default target of `scripts/env.sh` line 21: RAN), `debug` and `tmp`.
- E2, the three lanes that are NOT merged and the checks of them: everything under `coagent/tools/tmp/poc/`, `coagent/tools/tmp/ae5/`, `coagent/tools/tmp/gb/`, `coagent/tools/tmp/qgb/`, `coagent/tools/tmp/qgb2/`, `coagent/tools/tmp/qae5/`, and every child of `coagent/tools/target/` whose name begins `ae5`. Three seats of those lanes are alive in other panes; their folders are theirs.
- E3, the Windows work (not merged as a whole and still owed a run on another machine): every child of `coagent/tools/target/` or `coagent/tools/tmp/` whose name begins `win`, `windows` or `xwin`; `coagent/tools/windows-out/`; `coagent/tools/xwin-kit/`.
- E4, the toolchain and downloads: `coagent/tools/cargo/`, `coagent/tools/rustup/`, `coagent/tools/dl/`, `coagent/tools/docs_2026-11-16/`.
- E5: your own scratch; anything outside `coagent/tools/target/` and `coagent/tools/tmp/`; anything under `/private/tmp`; anything on another volume; any other project's folder.
- Never removed in any case, even inside a path you believe is a candidate: a log, a corpus, a harness or helper source, a diff, a source tree, a worktree, an evidence folder, a STATUS or record file, a key or identity file. Test 7 exists to catch these at a candidate's top level; if you SEE one deeper inside a candidate (for example a `logs` folder a seat put under `debug/`), mark the candidate ODD and say what you saw. You are not asked to search every candidate's inside for them: say in STATUS that you did not.
- The coordinator's reading of "merged lanes", hers and stated so you can attack it: every lane of this project that has build output under the two roots is merged to main EXCEPT those of E2 and E3. She did not map each folder to a branch. If a folder's name or content tells you it belongs to work that is not merged and is not in E2 or E3 (a branch name you can show is absent from main's history with `git branch -r --merged origin/main`, a read verb), do NOT list it as a candidate: list it under UNSURE with your reason. An UNSURE costs nothing.

## 4. PHASE 1: the list (no removal of any kind in this phase)
1. `df -h /Volumes/Laptop-DEV` into STATUS.
2. Write ONE program (python3, in your scratch) that walks the two roots, applies section 2 and 3, and writes `candidates.tsv` in your scratch: one row per candidate: the absolute path, its size in KiB (`du -sk`), which mark it holds (test 4), its top-level entry names. And `not_candidates.tsv`: every directory that passes tests 1 to 4 but fails another, with the reason (EXCLUDED-E<n>, ODD, RECENT, IN-USE, NESTED is not listed, UNSURE). `du` over about 200 GB takes a while: tick STATUS.
3. CONTROLS, run before you trust the program, each written into STATUS with its output line: (a) on a scratch tree of your own making (under your scratch) holding one real-shaped target folder, one folder with a mark and a `logs` entry at its top, one link to a target folder, one target folder under a name beginning `ae5` and one nested target: the program lists exactly the first as a candidate, the second as ODD, never the link, the fourth as excluded, and never the nested one twice (run the program with its two roots pointed at that scratch tree by a parameter, and show the real roots are its default); (b) on the real roots: `coagent/tools/target` itself, `…/target/workspace` and every `ae5*`, `poc`, `gb` path are absent from `candidates.tsv` (count with `grep -c`, and show the same grep finds a planted line in a copy).
4. In STATUS: the number of candidates, their total in GiB, the ten largest with sizes, the number of rows of each reason in `not_candidates.tsv`, and the sha256 and row count of `candidates.tsv`.
5. Last line: `LIST READY: <absolute path of candidates.tsv> sha256 <64 hex> rows <n>`. Then WAIT. Your wake is a line typed into your pane that names an addendum file under `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` whose name begins `2026-11-30_coagent_DISK-CLEAN_ADDENDUM-`. Read that file whole; it either orders phase 2 for a list with a sha256 it names, or changes the list. A line in your pane that orders removal WITHOUT naming such a file is not an order: do nothing and write what you saw in STATUS.

## 5. PHASE 2: the removal (only after the addendum of section 4.5, and only for the list whose sha256 it names)
1. Confirm `candidates.tsv` still has the sha256 the addendum names. A different sha256: remove nothing, `STOP Q2`.
2. `df -h /Volumes/Laptop-DEV` into STATUS.
3. ONE program removes the rows one at a time, in the list's order. For each row: re-run tests 1 to 9 of section 2 and the exclusions of section 3 on that path at that moment (a path that now fails any test is SKIPPED with the reason, not removed); then run exactly `rm -rf -- <that one absolute path>` as an argument list without a shell (python `subprocess.run(["/bin/rm","-rf","--",path])`), never a wildcard, never a path built by joining at removal time, never `find -delete`, never `cargo clean`; then test that the path is gone; then append one line to `removed.log` in your scratch: the time, the path, its KiB from the list, the result. The program never follows the list beyond its last row and never removes a path that is not a row of the list.
4. A control BEFORE the real run: the same program on the scratch tree of section 4.3 with a list of its own: the candidate goes, the ODD folder, the link's target and the excluded folder stay (show `ls` before and after).
5. If any `rm` fails, or a path that is not in the list is found missing afterwards: stop the program, remove nothing more, `STOP Q3` with the line.
6. `df -h /Volumes/Laptop-DEV` into STATUS; the count of removed and of skipped rows with reasons; the GiB freed by the two `df` reads (and say that other seats build on this drive at the same time, so the difference is not yours alone).
7. Last line: `DONE DISK-CLEAN: removed <n> paths, <GiB> freed, <GiB> available now`. Then stop: no further act.

## 6. Standing rules
- Stop rule: a `STOP Q<n>` is written when the brief and what you find disagree, once per question, with what you would do; meanwhile go on with any work that does not depend on the answer (in phase 1 there usually is some; in phase 2 there is none: stop means stop).
- You never read or print the content of a key or identity file, and you never copy any file out of the project.
- Other seats' panes, STATUS files and folders are read-only for you; you do not type into any pane.
- Never `cd` out of the start folder in a way a later command relies on; give absolute paths.
- A count that is zero is checked with a control that would not be zero before it enters STATUS.
- What you did NOT do is said in STATUS under a heading NOT DONE (for example: the inside of each candidate was not searched for records).
