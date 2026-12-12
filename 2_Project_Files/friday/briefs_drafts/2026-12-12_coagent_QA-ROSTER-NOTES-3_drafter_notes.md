# QA-ROSTER-NOTES-3: drafter notes (second drafter; DONE 14:37)

Second drafter for Friday, 2026-12-12, 14:25-14:37 AEDT. Finished the cut drafter's work from its files. Wrote only the three files in B and rn3_ scratch files in /private/tmp/claude-501/s/594084319147/scratchpad/. Built, ran, sent nothing; no network command; in R only read verbs (show, diff, log, cat-file, merge-base, rev-parse, ls-tree, grep at a sha), through Python.

## 1. What the first drafter left
- Notes, 29 lines / 2 431 bytes: read list; early observations of the lane's record; its own deviation (one empty heredoc at 14:12, overwritten); "Still to write: the brief, the AFTER-BLIND, these notes' final form".
- Brief DRAFT, 226 lines / 64 354 bytes: WHOLE in outline. It ran from line 1 through section 7 and RULED 1-7 and ended on a whole sentence; nothing its own outline (section 4 order, section 6) promised was absent. Its literals re-made by me all held (section 3). But it broke five of Friday's terms, which I corrected:
  - (e) `Q` was `/private/tmp/q3rn-8424e22` (25 characters), tools `Q/tools` (31). Now `Q` = `/private/tmp/r3qa` (17), tools `Q/tl` = `/private/tmp/r3qa/tl` (20).
  - (c) the (M) bullet held the anchors, their line numbers, the five new-text counts and "after QM-1's edit the old text still counts 1" (QM-1's shape); Y-P's hunk and line. Moved to the AFTER-BLIND; the brief keeps only the hunk mechanics.
  - (b) RULED 2 and 6 graded by prose lists, with grades against today's standing grades: own-mutant survivors were Majors (now Notes: older code); NOT RUN / CONTRADICTED READY runs were NO GO N8 (now Majors; N8 marked "not used"); no row for a product defect on a case `<lb>` does not name (now a Major with BACKLOG and owner line). RULED 2, 4 and 6 are now tables, first-match, one sentence a cell; a verdict table and a grade rule added to section 6; outcome-table cells made single sentences.
  - (a) "expected, unmeasured" was not a mark; added, with "a difference is a correction in STATUS, not a STOP", and section 4 says so beside the six non-grade results; `rustc -V` made expected, unmeasured.
  - the owner part was not card-ready: section 6 now orders, on a NO GO, what is wrong / what it means for him / his choices with cost / one recommendation, in plain words.
  - Also: X-9 and Y-L not killed by `rn_k` moved from Major to NO GO (`<a3>`'s last section binds; question 2); the AFTER-BLIND's three named mutants added as never cut; (E) point 4 and the LOOSE mark now cover a compile made earlier in the same target from byte-equal sources (Closing (b)'s clippy); the (S) "build error elsewhere" row (was "a Major for the merge-in", but there is no merge-in at `N3`); the `pgrep` pattern now `'/private/tmp/r3q[a]/'` (closing slash: matches no other folder); the first drafter's ls-remote replaced by my read-verb facts (its audit-notes SHA kept, marked copied).
  - Kept: the frame, Names, Marks, sections 0 to 3, (D), (M) form, (S), (R), (W), (E) points, (G), (N), section 7, RULED 1, 3, 5, 7, nearly word for word.
- No AFTER-BLIND existed: written new.
- Its scratch `/private/tmp/qrn3-drafter/` (6 helpers, 4 outputs): not used; every literal re-made by my own programs.

## 2. Files written
- Brief DRAFT: 268 lines, 67 595 bytes. `<HH:MM>` 1 (line 1); `@@LSREMOTE-LINE@@` 1 (line 6).
- AFTER-BLIND DRAFT: 146 lines, 28 737 bytes. `<HH:MM>` 1 (line 1); `@@LSREMOTE-LINE@@` 0.
- These notes (counts in my reply).
- Leak check over the brief by `/usr/bin/grep -c -i -F`: `take(` 0, `clear()` 0, `Role::Guest` 0, `for k in removed` 0, `A-I` 0; positive controls in the AFTER-BLIND 7, 2, 2, 8, 7. `removed_keys` 7 in the brief, each inside a file name `rn_removed_keys` or the red name `removed_keys_not_carried` (printed with context).

## 3. Literals, re-made (program outputs in /private/tmp/claude-501/s/594084319147/scratchpad/rn3_lit.out, rn3_logs.out; times AEDT)
| literal | output | when |
|---|---|---|
| `cat-file -t` N3, T3, N, M, D, H, AN3 | commit ×7 | 14:28:37 |
| ancestry N N3 / T3 N3 / M N3; controls N3 N / N3 M | rc 0 / 0 / 0; 1 / 1 | 14:28:37 |
| merge-base N3 AN3 | `1d4f136d…` = M | 14:28:37 |
| log N..N3 | N3 (parent T3) 13:58:31; T3 (parent N) 13:42:03 | 14:28:37 |
| names N N3 / N T3 / T3 N3 | BACKLOG.md + test file / test file / BACKLOG.md | 14:28:37 |
| M N3 vs D H | 17, 17, equal; control one dropped: not equal | 14:28:37 |
| M AN3 shared with M N3 | 21 paths; shared BACKLOG.md only; control self 17 | 14:28:37 |
| numstat N N3 | 6/0 BACKLOG.md; 236/0 test file | 14:28:37 |
| prefixes | test 21 622 → 30 688, 573 → 809 lines, True, control False; BACKLOG 475 090 → 477 464, 2 513 → 2 519, True, control False | 14:28:37 |
| blobs | test N3 `c49a4417243e962cadc6bdafb95799918d3734ae`; BACKLOG N3 `3c0a5fc57946198b72caf46068b7313788c3ee96`; N `aa6d03293444…` | 14:28:37 |
| append tail | 2 374 bytes, 6 lines, `3956ceaaadc149d3730088bb303d3cf9f4705c21` | 14:28:37 |
| M BACKLOG prefix of AN3 | False | 14:28:37 |
| S2 | control D H 191 lines 7 files; N N3 0, 0 | 14:28:37 |
| ids N = N3 | roster src `8e6329f5c472`, build.rs `bd02eb2fa9d8`, roster Cargo.toml `8cb7a0bc6298`, Cargo.toml `874bdf746971`, Cargo.lock `bc4b0a864edb`, red script `e6665a590ae9`, common `e6167d20d87d`, deputy_common `a0e72b7b88d3`, prop_common `d2a7e4cd2045`, proto `17f95b5f8baf`, crypto `c7d539fd35e4`: equal; control test file `8c83a801c935` → `c49a4417243e` | 14:28:37 |
| lib.rs N3 | 1 217 lines, 52 883 bytes, blob `0d61a6cfb55b`; loop line 1 at 1000 (control 2); find line 1 at 1007 (control 2); line 999 `if let Applied::Advanced { removed, .. } = &change {`; five new texts 0 each (control 1) | 14:28:37 |
| proposal.rs yp old | 1 at 357 (control 2) | 14:28:37 |
| links mode 120000 | 3 | 14:28:37 |
| api_stability head 218 sha256 | `c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` | 14:28:37 |
| protected sha256 (`<lb>`:112-141) | 30 lines, 30 equal; control lib.rs vs first: not equal | 14:28:37 |
| `\bgit\b` by line | red script 0; env.sh 1 (line 5) | 14:28:37 |
| env.sh 19-21 | 19 `if [ -x "$COAGENT_TOOLS/cargo/bin/cargo" ]`; 20 exports RUSTUP_HOME, CARGO_HOME; 21 keeps CARGO_TARGET_DIR | 14:28:37 |
| red script 9-13, 18-19, 161-164 | RED rule; `cd "$(dirname "$0")/.."`, `. scripts/env.sh`; the four rows as named | 14:28:37 |
| sockets | three crates 0 files; control crates 26 | 14:28:37 |
| test file N3 | `#[test]` 11 (control 12); `back.is_empty()` at 709, 754, 806; fn rn_h 484, rn_i 679, rn_j 731, rn_k 781; `missed.is_empty()` 570; assert lines 569, 708, 754 (one line), 805 | 14:28:37 |
| Role, Removed | `Role { Guest, Observer }` lib.rs:93-98; `Removed { key_id, at_version }` :232-237 | 14:27-14:30 (git show + awk) |
| A-I / A-J / A-K | old 1 (control 2), new before 0 (control 1), new after 1; old after 1 / 0 / 0; old texts at D: 0 (control 1) | 14:31:26 |
| BACKLOG lines | M 2 446; AN3 2 492; N3 2 519; AN3 hunks: 23 inside + 1 of 20 at the end after M's 2446; N3 one hunk of 73 at the end | 14:31:26, hunks 14:30 |
| list_n.txt | 338 lines; 272 `: test$` (grep -c -i); control `rn_h_one` 1 | 14:27 |
| `<ev2>/M` | six `.diff` files printed whole (y4 `999a1000,1002`; y5 `1007c1007`; y2, x9, yl `1000c1000`; yp `357c357`) | 14:27 |
| tools path | `/private/tmp/r3qa/tl` 20 characters, `/private/tmp/r3qa` 17 (`wc -c`) | 14:26:43 |
| prefix free | `ls /private/tmp \| grep -c '^r3qa'` 0; control `^qrn2` 1 | 14:26:43 |
| unused by any brief | `grep -l -i r3qa B/*.md` 0 files; control `qrn2-7c16ef9` 4 files | 14:26:43 |
| evidence paths | `ls -d` verdict and folder: "No such file or directory" each; `ls REV \| grep -c -i notes_3` 0, control `notes_2` 4 | 14:26:43 |
| df | /System/Volumes/Data 88 available; /Volumes/Laptop-DEV 32; load 4.40 6.55 6.93 | 14:26:43 |
| `<ls>` | 418 lines, 97 307 bytes | 14:25:41 |
| `<lb>` / `<qb2>` | 253 lines 71 294 B / 179 lines 71 704 B (`wc`) | 14:26 |
| lane logs ([ST], Python -I over `<lsw3>/logs`) | as AFTER-BLIND section 4: births, dates, rev-parse, porcelain, Compiling/Checking counts, Finished, Running targets, result lines; c_suite first date 14:00:30 vs STATUS 14:00:25 (= slot_c's last date); b_clippy 0 Compiling 0 Checking, Finished 0.62 s; item1_clippy 26 + 41, 9.80 s | 14:29:40 and 14:33 (stat) |
Cited lines checked by reading: `<v2>` :1, :13, :39-47, :55, :58-60, :66-72, :78-83, :111, :115-116, :150-156, :159-164, :167-170, :180; `<a3>` :15, :33-37, :58-60, :302-304, :319, :321, :328-329, :346, :415-419, :426-434; `<ls>` :296-418 whole; `<qb2>` :1-8, :58, :104-105, :165-179; `<lb>` :62-77, :104-112, :141-160.

## 4. The lane's STATUS on the order's unmeasured labels
Friday had not read whether STATUS holds corrections of `<a3>`'s [DR*] labels. It holds NONE, and needed none by its own record: `<ls>`:346-348 and :392 write the `rn_k` labels under X-9 and Y-L "exactly the [DR*] cell's", TRUE, measured (`p2_run_x9.log`, `p2_run_yl.log`). Its one-thread layout reading is also written TRUE (:393). Record slips I found: the heading's `date` taken after the first read (:299, said by the lane); "READ 13:40 onward" (:301) not a `date`; Closing (c) "14:00:25" (:374) is slot_c.log's last `date`, the run's own first is 14:00:30; Closing (b)'s clippy compiled nothing after T3 (0.62 s, artefacts of 13:41:35-45, made before T3).

## 5. Questions for Friday (each with my recommendation)
1. **CONTRADICTED READY run.** Your standing grade "a lane run not shown to have run on its commit is a Major" I applied to NOT RUN and to CONTRADICTED (positive evidence the record is false), and retired N8. Recommend: keep both Major (one rule; the check's own run replaces the step either way). Alternative: CONTRADICTED stays NO GO N8.
2. **X-9 / Y-L killed by `rn_h` but not by `rn_k`.** The first drafter graded it a Major; `<a3>`'s last section says each is killed "by `rn_h` (as before) and now `rn_k` too", so I made it NO GO (N2). Recommend NO GO: the section binds, and the lane measured those labels, so a miss would mean `rn_k` or the lane's record is wrong.
3. **The AFTER-BLIND's three named mutants** (A-I, A-J, A-K: one variant per new test, as your term (d) asks) I made mandatory and never cut, beside the check's own 2-3. Recommend keep: about three whole-crate runs (~2 min each by `<v2>`'s figures) plus three probes. Alternative: count them toward the check's own cap.
4. **Tool folder.** I read term (e)'s "at most 20 characters" as the full path of the tools folder: `/private/tmp/r3qa/tl` = 20. Recommend as written; if you meant `Q` itself, it is 17.
5. **`audit-notes` SHA.** I ran no network command; `AN3` = `77bac8fe…` is copied from the first drafter's 14:11 read. Recommend your `@@LSREMOTE-LINE@@` read name `audit-notes` too, so the brief's `AN3` is yours.
6. **Closing (b)'s clippy.** I wrote (E)'s LOOSE to include "compile in an earlier log of the same target, before the named commit, from source files the record shows byte-equal"; otherwise NOT RUN. Either is a Major at most. Recommend as written (the second check marked the same shape LOOSE at `N`).
7. **Owner card choices.** Section 6 lists at least: land as is with the gap written down; one more fix round; stop the lane. `<a3>` says a third NO GO goes to a card "not to a fourth fix order" (the coordinator does not issue one); I kept "one more fix round" as the owner's choice. Recommend keep; strike it if you mean the owner is not to be offered it.

## 6. Unmeasured (marked so in the pair)
Every cargo command form (UNRUN); `rustc -V` (copied); every whole-crate total in AFTER-BLIND 3a (the lane ran one target); Y-P's `rn_i` and `rn_k` labels (reasoned); A-I, A-J, A-K compiling and surviving, and their probes' figures; tree B's join and its 2 565-line result (computed, not joined); whether a decider refuses a key in the other key's place; the red script writing its row logs under `Q/tl/tmp/m3-roster/red/` (from the lane's layout under its own `COAGENT_TOOLS`); the suite's 359 and list's 275 (the lane's claims).

## 7. Deviations
- One command began with a dummy assignment (`cd_dummy=1;`) before a `stat` loop: no `cd` was run; harmless, said here.
- I read `<lsw3>` logs (the lane's scratch, read-only, Python -I); nothing under its `target/`, `mut/` or `tools/` but by `stat`.
