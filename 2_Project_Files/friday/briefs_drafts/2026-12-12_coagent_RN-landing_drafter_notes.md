# RELAY-NOTES landing order: drafter's notes (2026-12-12)

Candidate: `/private/tmp/claude-501/s/781215656901/scratchpad/rn/RN_landing_order_candidate.md` (230 lines, 41 859 B). This file is written last.
Scratch: `/private/tmp/claude-501/s/781215656901/scratchpad/rn/work/`. That holds `tree.py` (the Python figure builder), the blobs, block, wrapper and gate files, `t.git` (my own scratch bare repository), and `v/` (the heredocs re-run in bash and zsh).

## Reads, with times (AEDT)
- 05:45:13: `ls-remote origin main relay-notes link-ui`. main = link-ui = `00afbf1ecdbfdbcc724b1d90017677d34e330bb3`, relay-notes = `ec3e8ac026e0ddb733ca7cf1b93286ec5f3956d6`. `cat-file -t` gives `commit` for 00afbf1, fc59c31, ec3e8ac and 82617ae in `<repo>`. **00afbf1 IS in the local object store** (also from `<wt>`), so I did not need the LINK-UI worktree's store.
- Read WHOLE:
  - the LINK-UI ADDENDUM-5 order (219 lines);
  - its second-reader findings (136);
  - `STATUS_LINK_UI.md` 517–824;
  - the verdict `gate_RELAY_NOTES_2_verdict.md` (201).
- Read in part (grep plus sections):
  - the brief (sections 5, 6 and RULED after second read; 300 lines);
  - the head of ADDENDUM-2 (its STOP labels);
  - ADDENDUM-1's labels;
  - `STATUS_RELAY_NOTES.md` 1–20 and 335–436;
  - the QA-RELAY-NOTES-2 check brief lines 27–28, 49–59, 88–97, 104, 119–126;
  - run.py at H (`:1-40`, `:310-390`);
  - the lane's `rln/bin/{heavy,final_b,red_whole}.sh` and `rln/env.sh`;
  - `rln/logs/red_head.log`;
  - the check's evidence logs `suite.log`, `g_test.log`, `g_test_cs.log`, `red.log`, `o1.log`, `m_z2_cs.log`;
  - EXPIRING-GRANTS.md row 10 (grep).
- **NOT read:** ADDENDUM-1 whole, ADDENDUM-2 whole, the brief whole, and the AFTER-BLIND. Check them yourself where the order leans on them (the STOP labels Q1–Q9 were counted by grep).
- 05:50: `rnm-ec3e8ac` and `rnm-cs-ec3e8ac` are absent.
- 05:52: df gave 165 GiB (`/private/tmp`) and 12 GiB (Laptop-DEV). Load at 05:45–05:52: 7.3, 13.35, 14.62, 13.84.
- 05:55:10: ls-remote again, unchanged (main 00afbf1, relay-notes ec3e8ac).

## FACTS that differed from the commission
1. **Lane base is `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, not 82617ae.** Sources:
   - STATUS line 10 (the lane cut there, by brief RULED item 1);
   - `merge-base ec3e8ac 00afbf1` = d3f9f3f;
   - `rev-list --count 82617ae..ec3e8ac` = 5 (all lane commits).

   I found this before Friday's correction arrived. **Every figure was computed from D = d3f9f3f from the start, so no figure changed when the correction arrived.** Sentences of the order that exist because of D rather than 82617ae:
   - the definition of `D`;
   - 2a's merge-base line ("prints `D` … not `82617ae…`");
   - 2b: 51 vs 9 paths, and the prefix figures 426 922 / 436 600 / 448 548;
   - 2c: `tail -c +426923` and 9678;
   - §1: "main's 51 paths";
   - §5: the expected 9 and 51, and rev-list 7.

   Main's side since D is WIZARD + PAIR-HARDEN + LINK-UI: 25 commits, 51 paths (26 added, 25 modified, 0 deleted). Only `BACKLOG.md` is shared with the lane.
2. ls-remote, the SHAs and the head all agree with the commission.

## Figures, and how computed
- **BACKLOG sizes and blob ids.** I used `cat-file blob` per commit and `hash-object --no-filters`; these equal `rev-parse <c>:BACKLOG.md` (control).

  | commit | bytes | lines | blob |
  |---|---|---|---|
  | D | 426922 | 2267 | 8afa16b3… |
  | H | 436600 | 2300 | 9afe5ed2… |
  | N | 448548 | 2388 | d0d53b3a… |

  D is a byte prefix of both H and N (Python). The H block is 9678 B and 33 lines (it matches [V:127]).
- **Merged BACKLOG.** N + H block = **458226 B, 2421 lines, blob `fe0bf52fa726115772ca2649d20345bd496a6ec4`**, 0 CR. Python sha1, and `git hash-object` with and without `--no-filters`, give the same id (`.gitattributes` is `* text=auto eol=lf`).
- **Merged tree X = `591c9d19f9f02004b5473efaf62854f53decefb4`**, 1607 entries, two methods:
  - Python (`tree.py`): H's flat tree, plus N's entries for the 51 changed D..N paths, plus the merged blob. The symmetric build (N plus H's 9) gives the same. Controls: the builder reproduces D `b60bc50a…`, H `bc39ae41…` and N `9ffc6f4c…` exactly.
  - Git, in my own bare repo `work/t.git`: `GIT_ALTERNATE_OBJECT_DIRECTORIES` pointed at `<repo>/.git/objects` (read only), then `read-tree N`, `update-index --cacheinfo` for H's 8 non-BACKLOG paths plus the merged blob, then `write-tree`. Same id. Control: `read-tree N; write-tree` = 9ffc6f4c.
  - **No write verb ran in `<repo>`, and no merge-tree was used.** The alternates path only reads `<repo>`'s objects. Objects were written only into `work/t.git`.
- **Block.** 4292 B, 25 lines, 5 entries, ASCII only, no CR, no `$`. The delimiter does not occur as a line.
- **Final BACKLOG.** 458226 + 4292 = **462518 B, 2446 lines, blob `1a043e45983eda03450f36a9be6e42f6a64a986b`**.
- **Final tree Y = `ce2ee229015bc1eadf806322a4a7876a74c7f8ce`.** Both methods agree.
- **The heredocs.** I took the three heredocs from the candidate file by program (the lines between the `~~~` pairs) and ran each in bash and in zsh, with the target replaced by a scratch path.
  - Both shells wrote the same bytes: BACKLOG 462518 / 1a043e45…, wrapper 1619 B / `6eba024ec73305ba93bf64b44a18eb00e616e78b`, gate 554 B / `ac04a59898a4460ab10a562044aef0f43b128df1`.
  - `bash -n` passes on both scripts.
  - Wrapper run with a bad mode: it prints `bad mode exit=BAD`, rc 9.
  - The gate's awk test: 7.5/7.9 OPEN; 8.0/7.0, 7.9/8.3 and 12/3 WAIT.
  - In the candidate, the `~~~` lines are 68/96, 110/144 and 145/157.
- **Scope**, from `t.git` `diff-tree` against my Y tree:
  - N→Y equals D..H, 9 paths;
  - H→Y equals D..N, 51 paths;
  - X→Y is BACKLOG.md only;
  - `crates/coagent-relay` and `crates/coagent-cli` tree ids are equal at H and Y (254e78d0…, d38a1254…).
- **`rev-list --count N..Y` = 7.** This is [DR]: 5 lane commits + X + Y. The real X and Y do not exist yet.
- **Entry counts.** N has 1604 ls-tree entries (3 symlinks). Y has 1607 (the lane adds 3 files).
- **Cargo.lock sha256 `cd92a00c…`** is the same at D, H and N (`show | shasum`). Neither relay nor cli depends on crypto/proto (their Cargo.toml at N).
- **Expected run figures**, all taken from the check's evidence logs, not run by me:
  - From `g_test.log` (the merged tree with fc59c31): 26 test result lines, 24 `Running`, 2 `Doc-tests`, 200/0/5, 2 `Compiling coagent-`, and 5 CI kind lines.
  - From `g_test_cs.log`: 9/0/0, 5 `case-sensitive$` kind lines, 1 hard-link line.
  - From the lane's `red_head.log` (CS): 115 `[` lines, all `[RED `, plus the M127–M129 caught-by lines.

## UNRUN (nobody ran these)
- The real merge and its conflict set.
- The marker count 3 [DR, from LINK-UI's run].
- The merge message.
- The wrapper's three modes with cargo.
- The gate's loop with real loads.
- The kind probe's exact output on the new folders (the form copies the check's, but the bash `-c "$0"` form is mine).
- The T5 fmt literal.
- The `pgrep` and `du` steps.
- Whether R1's `--all` fmt reports main's crates.
- Whether `HOME=B/home` with the real `tools` dir (not links, unlike the check) behaves as the check's run did. LINK-UI's wrapper used the real tools dir without HOME and was green.

## Open marks for the coordinator (12 in the order, by grep)
1. Time of issue `<HH:MM>`.
2. The names `B=/private/tmp/rnm-ec3e8ac` and `CS=…/tools/tmp/rnm-cs-ec3e8ac`.
3. The six new STOP labels (Q10–Q14, plus Q-DISK).
4. The block's five entries and their words.
5. The exclusions: Note 1, merge Note, flush/Part Z (already open), check folders.
6. The commit message.
7. fmt and clippy added to R1 (the verdict names only the tests).
8. The wrapper's env (HOME, offline, the check's form).
9. A new gate instead of `heavy.sh`.
10. Leftover processes are stopped by pid, as a Note.
11. The 50 MB CS cap.
12. T6's single whole re-run (including for run.py rows).
13. Friday's own clean-clone check (below).

Marks 1–12 are inline; mark 13 is the extra §7 mark, so there are 13 rulings in all. Also unmarked but yours: entry 5 of the block (the owner-facing "two tests skip on case-insensitive") is my inclusion.

## Friday's clean-clone check (correction message, 05:5x)
**NOT established, and not written as OK anywhere.** Per the message, `check.sh` of ec3e8ac ended exit 1 on `measure_real_a_link_in_maximum_backoff` (daemon, 120.19 s vs 120 s, load about 15). Its re-run alone is pending.
- The order's §7 now names it as the coordinator's, with a mark: whether the landing waits for it.
- No step of the order runs `check.sh` or the daemon suite. Main's daemon code is unchanged by this lane: D..H touches no daemon path.

## Could NOT establish
- That the seat's hooks accept the 4.3 KB heredoc.
- Branch protection.
- Whether load will let R3 (about 9 min) start soon. Load was 13–15 at my reads.
- That `CS` on the project volume is case-sensitive. That is inferred from the check's `qr2n-cs` beside it and the lane's diskutil read; the order makes the seat probe it.

## Findings against the coordinator
- The commission's "lane base 82617ae" was wrong (above). Friday corrected it mid-task.
- The commission says to put build folders under /private/tmp. But the case-sensitive folder cannot be there: /private/tmp is case-insensitive [V:15]. So `CS` sits on the project drive as TMPDIR only. That is a deviation from "everything under /private/tmp", and it is said in §1.
- run.py prints no Compiling lines (cargo output is captured, `run.py:317,334`). So the "exit lines plus Compiling from this copy" proof form of LINK-UI cannot be copied for R3. The order uses the wrapper's `== mode` line plus `tc/debug` instead [DR].
