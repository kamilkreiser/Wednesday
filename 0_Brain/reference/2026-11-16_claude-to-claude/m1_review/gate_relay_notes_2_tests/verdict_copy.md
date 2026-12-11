VERDICT: GO WITH NOTES — head ec3e8ac026e0ddb733ca7cf1b93286ec5f3956d6

Check seat QA-RELAY-NOTES-2: the short independent re-check of lane RELAY-NOTES after its fix round. Brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QA-RELAY-NOTES-2_check_brief.md` (with its AFTER-BLIND file; no addendum). Work ran from 03:49 to 04:52 AEDT on 2026-12-12. Every figure below comes from a fresh run of mine; lane figures are marked as CLAIMS. Evidence: `gate_relay_notes_2_tests/` (MANIFEST.sha256 is written last). Live log: `<proj>/5_Project_History/STATUS_QA_RELAY_NOTES_2.md`.

## BLUF
1. **All three NO GO items of the first verdict are now held by tests.** With the inode check removed (X-3), with links followed on the key file's own name (X-2), or with the public matcher accepting another letter case (X-6), the new tests now fail. X-3 and X-2 fail on a case-sensitive folder. X-6 fails on both kinds of folder.
2. **Each new test goes red on its own property under its row, at the assertion the order names, and is green at `H`.** M127 fails at `:414` and M128 at `:465`, both on the case-sensitive folder. M129 fails at `:483` on both folders. In each case the failing set is that test alone. `run.py` WHOLE on the case-insensitive `Q/tmpd` gives 115 rows: 113 RED, and M127 and M128 STILL GREEN. Those two tests skip on that kind of disk by design, so the result is recorded and not graded. Each is RED by hand on the case-sensitive folder. Of my four own mutants, three were killed and one is equivalent.
3. **The reworded sentences and the new help sentence say what the code and this Mac do.** Every client await in `rn_slow_reader.rs` is bounded as the words say. On this Mac `ls -l` prints `@` for a plain file and never `+`, while `ls -le` alone shows the access-control entry.
4. **The suites at `H` are green, and the scope is exactly what was granted.** fmt and clippy exit 0. 26 binaries give 200 passed, 0 failed, 5 ignored. The 20 slow-reader runs are all green, with the cut at 2008–2041 ms. Only the 8 granted paths changed, each within its grant, and the product code is unchanged except doc lines and the help text.
5. **The merge is ready.** Main has taken PAIR-HARDEN (`fc59c31c…`). Merging `H` with it conflicts only in `BACKLOG.md` (append on both sides), which I resolved by program. The merged tree is green (200/0/5, and 9 passed on the case-sensitive folder). That is a Note for the merge-in.

## Section 0 facts
- `ls-remote` at 03:49:44–46 gave relay-notes = `H` and **main = `fc59c31c…` = P (written as M2)**. PAIR-HARDEN had landed on main after the drafter's read. pair-harden = P. `cat-file -t` gives commit for H, H0, D, M and P. `merge-base D H` = D. `H0..H` holds 2 commits and `D..H` holds 5, each with one parent (f7a8e93 at 02:52:38, ec3e8ac at 02:53:02, +1100). `<ls>` ends with `Head SHA: ec3e8ac…` and then `READY FOR QA RELAY-NOTES`.
- Prefix `qr2n`: 0 hits in /private/tmp and 0 in tools/tmp (control `rln` 1 each), then 1 after my mkdir. Free space was 188 GiB and 14 GiB; 12 CPUs; the load at the start was 8.29.
- Kind probe (`set -C`): in CS = `<proj>/tools/tmp/qr2n-cs-ec3e8ac`, `a` and `A` are two inodes (237952219 and 237952220) holding 1 and 2, so **CS is case-sensitive**. In Q/tmpd, creating `A` fails ("cannot overwrite existing file") and `A` answers with `a`'s inode 187958825, so **Q/tmpd is case-insensitive**.

## Blind list and the run table
- The blind list was complete at 03:53:10. I first opened the AFTER-BLIND at 03:53:15. The list is quoted whole in STATUS (file list plus BL-1 to BL-8).
- **Items the lane held that my list did not:** item 1's `held` equality checks; the lane's frozen-interface re-run; the README `:48` sentence; the `noowners` mount (AFTER-BLIND).
- **Items of mine the lane did not test:** Z-1 to Z-4; whether each row filter selects exactly one test (it does, 1 each); whether M127's red sits at the named assert rather than an earlier one (it does).
- **Run table** (stat birth | change). In the table SHOWN means the lane's log and file times bear the figure out; LOOSE means only part of it is shown, with the missing part named. Every lane figure is confirmed by a fresh run of mine.
  - (p1) CS and CI, 02:51:21–46: LOOSE. The runs were in the worktree before the commit, a tree that is no commit. My T1 and T1-CS confirm the result at `H`.
  - (p2) M127, M128 and M129, 02:53:42–02:55:11: SHOWN. My R-127 to R-129 confirm them, with the same lines.
  - M129 on CI, 7 `Compiling` (`423fd8/BYHAND_ci.log`, 02:55:11 | 02:55:19): SHOWN that it happened. Cause: see (C).
  - (p3) anchors, 02:52:02–15: SHOWN. My (D) recount matches: 115/27, each 1.
  - item 4 grep at 03:10:41, after every run, though ordered first: LOOSE as to order. My program counts 11 of 11 calls inside `bounded_setup`.
  - item 5 tests and grep, 02:52:29–31: SHOWN, on the pre-commit tree.
  - Closing (b) `final_b.log`, 02:56:15–02:57:34, with 80 `Compiling` naming `rln/e76d87`, 26 binaries and 200/0/5: SHOWN. My T1 gives 26 / 200 / 0 / 5.
  - A1 twenty runs, 02:58:05–03:00:34, 2008–2023 ms: SHOWN. My 20 runs: 2008–2041 ms.
  - run.py WHOLE `red_head.log`, 03:01:01–03:09:51, 115 RED on CS: SHOWN. My run on tmpd gives 113 RED plus the 2 rows that skip there, and those 2 are RED by hand on CS.
  - Frozen interface, 03:10:06–24, base binary from round 1 in the shared `rn/`: LOOSE. Not re-run, because (D) shows the code unchanged (RULED 10 O-4).
  - Scope and invariants, 03:00:51–03:01:02: SHOWN. (D) agrees.

## (D) Scope and frozen interface: TESTED, no N1
- 8 paths, none outside the Scope. Control: D..H0 prints `rn_identity_blob.rs`.
- BACKLOG.md and rn_identity_notes.rs: each H0 file is a byte prefix of its H file. Controls reported.
- run.py:
  - one contiguous 9-line block at H `:302-310`, after M126 and before `]`; the H0 lines are byte-identical and in order (control: two lines swapped, reported);
  - by `ast` with the constants resolved: 107 / 112 / 115 rows at D / H0 / H, of which 22 / 24 / 27 name `identity_file.rs`;
  - every anchor counts 1 (control: one anchor doubled counts 2).
- args.rs: one hunk inside USAGE. identity_cli.rs: one line, `:769`.
- identity_file.rs: 6 changed lines, all `//!`. The non-`//!` lines are equal (512 lines). Control: one code byte changed, reported.
- README: one hunk. The paragraph equals H0's with the old clause replaced by `<a2>` item 5's words, whitespace folded. Control: one word dropped, reported.
- rn_slow_reader.rs:
  - comments changed only at H0 `:14-15`, `:63` and `:183`;
  - one `bounded_setup` helper block;
  - 7 wrap hunks: each added line equals a removed line once the `bounded_setup(...)` wrapper is taken off;
  - control (a space added to one line) reported.
- Frozen:
  - Tree ids of crates/coagent-relay/src, apps, scripts and crates/coagent-daemon are equal at D, H0 and H (control: cli/src has 3 distinct ids).
  - Only args.rs and identity_file.rs differ in cli/src between H0 and H.
  - The 16 protected sha256 lines (extracted from `<lb>` `:186-201`) are all EQUAL (control: identity_file.rs differs).
  - `<lb>` `:203`'s blob-equal list is equal between D and H.
  - No `pub` line changed and no `unsafe` added. Controls: 11 `pub fn` lines; `lib.rs:5`.
- **The frozen-interface run is not owed.**
- Instrument corrections, each made once with its control re-fired: an empty-line miscount, difflib's alignment of the helper, and the `\bunsafe\b` regex.

## (S) Suites: TESTED, no N3 and no N6
- **T1** (03:55:46–03:57:16, Q/h → Q/th from empty, TMPDIR Q/tmpd):
  - `command -v cargo` is under Q/tools; `rustc 1.100.0 (0ef1bc386 2026-11-09)`.
  - STEP fmt 0, clippy 0, relay-cli 0, list 0.
  - 80 `Compiling` lines, naming `/private/tmp/qr2n-ec3e8ac/h/crates/coagent-{relay,cli}`. Finished in 11.18 s and 7.65 s.
  - 26 binaries; **200 passed, 0 failed, 5 ignored** (sum of the `test result:` lines).
  - 5 `panicked at` lines at `support/mod.rs:238:9`, all in `the_key_scan_finds_a_key_printed_on_purpose`. The test passes and the panics are meant.
  - Warnings: `unused workspace dependency rand_core` ×3; clippy exits 0, so no finding.
  - On tmpd, items 1 and 2 print `SKIPPED` with kind `case-INSENSITIVE` (by design) and item 3 passes.
- **T1-CS**: 0 `Compiling`, every kind line `case-sensitive`, all three new tests ok (item 1 prints the hard-link line), 9 passed.
- **Test lists:** `<e1>/list_h.txt` (its sha256 equals MANIFEST line 28) has 202 names and mine at H has 205. H0 − H = ∅. H − H0 = exactly the three names `<a2>` gives. Control reported.
- **T1b** (04:22:25–04:24:59, one build): 20 of 20 green. Cut, ms: 2020 2014 2015 2013 2010 2041 2008 2020 2019 2015 2009 2011 2014 2009 2014 2011 2021 2009 2014 2026, so min 2008 / median 2014 / max 2041. Run 1 rebuilt tokio and 3 more crates because `-p coagent-relay` alone unifies features differently from T1; same source.

## (X) The three NO GO mutants re-applied: TESTED, all killed (no N2)
| mutant | tmpd (builds, 69 `Compiling` naming its copy) | CS (0 `Compiling`) | grade |
|---|---|---|---|
| X-3 (`:393` deleted) | all green (item 1 SKIPPED) | `a_leftover_of_another_file_in_another_letter_case_is_kept` at `rn_identity_notes.rs:414:5` "another file's leftover is kept (0600)" left 1 right 0; only that test | KILLED |
| X-2 (`:388` → `fs::metadata(path),`) | all green (item 2 SKIPPED) | `a_start_through_a_link_keeps_the_leftover_of_the_real_file` at `:465:9` "the leftover is kept (600)"; only that test | KILLED |
| X-6 (`:344` `.is_some()`) | `the_public_matcher_does_not_accept_another_letter_case` at `:483:5` "another letter case is not" | same | KILLED |

## (R) The rows: TESTED, no N4
- **By hand:**
  - M127: its own copy and target (69 `Compiling`), CS. Red at `:414:5`, the named assertion. The hard-link phase printed `confirmed case (hard link): leftover removed` first. Unfiltered failing set: that test only.
  - M128: in Q/x2 (`cmp`-equal edit), CS. Red at `:465:9`; failing set that test only. Its opposite, `a_leftover_whose_spelling_is_a_symbolic_link_is_kept`, is ok.
  - M129: in Q/x6, tmpd and CS. Red at `:483:5` on both; the first assert (exact name) passed; failing set that test only.
- **run.py WHOLE** (Q/c, Q/tc, tmpd, 04:04:03–04:12:18):
  - 115 rows by my count: 113 RED, and M127 and M128 STILL GREEN (recorded, not graded, RULED 2 and 10 O-1).
  - Every row M01–M126 and M129 is RED; M129 is `caught by` its own test.
  - Final lines: `sources restored byte-for-byte`, `red controls: 2 PROBLEM(S)`, exit 1 (those two rows).
  - The sha256 of Cargo.lock and of the 15 edited files are equal before and after. The binaries are under Q/tc.

## (C) M129's recompilation: Note (RULED 8)
- In Q/x6 / Q/tx6, the row's own arguments compiled **0, 0, 0, 0** crates in each of four forms:
  - (i) my form, tmpd;
  - (ii) my form, CS;
  - (iii) as `byhand.py` starts cargo: working folder the copy, `cargo +1.100.0-aarch64-apple-darwin test --locked`, `RUSTUP_TOOLCHAIN` unset;
  - (iv) my form again.
- The 4 R-129 runs before them also compiled 0.
- `ring`'s `rerun-if-env-changed` list (the `cc` variables, `SDKROOT`, `DEVELOPER_DIR`, `MACOSX_DEPLOYMENT_TARGET` and others) does not hold TMPDIR.
- **Cause NOT ESTABLISHED.** What is left: one of those watched variables differing between the lane's two shells, which my single environment cannot reproduce. T1b shows a second cause of rebuilds, package selection (`-p` alone versus together) changing tokio's features, but both lane M129 runs used `-p coagent-cli`.
- The lane's claim that the second run ran the same mutated source holds: its log names `423fd8` and fails at `:483:5`, and so do mine.

## (W) Words: READ with runs, no N5
- Await table, by program: 35 `.await`s.
  - 10 inside `bounded(` (10 s).
  - 11 inside `bounded_setup(` (30 s). These are all 11 `make_channel`/`attach` calls; control: at H0 none of the 11 is inside one.
  - The lock ×2, start ×2 and shutdown ×2, as the words say.
  - Also: `wait_until` ×2 (its own 10 s), `exchange` ×2 (bounded inside), and the 5 s `sleep` after the reader task is joined.
  - Inner bounds: connect 5 s, `expect_ok` 5 s.
- `:14-17`, `:65-66`, `:74` and `:194-196`: TRUE.
- O-1 new words: TRUE by my probe (`o1.log`). A file with an ACL, one with an xattr and a plain one all print `-rw-r--r--@` under `ls -l`, and none prints `+`. All three carry `com.apple.provenance`. ` 0: group:everyone allow read` appears under `ls -le` for the ACL file only.
- Folded counts over the whole tree (1,581 blobs):
  - old form: 4 at H0 (BACKLOG, README, args.rs, identity_cli.rs); at H only in BACKLOG (the H0 `[x]` line, plus its quote in the appended correction);
  - new form: 4 at H.
  - Control: a planted, wrapped old sentence counts one more.
- Module doc new lines, test doc comments, the four BACKLOG entries and the row texts: TRUE (the table is in STATUS).
- Absolute words in the 193 added lines: 15 lines; each is judged TRUE, or is advice, or is the mutation's own words.

## (Z) My mutants: no Major
- Z-1 (`a.dev() == b.dev()`): killed on CS at `:414:5`.
- **Z-2 (`a.ino() == b.ino()`): EQUIVALENT, a Note.** Both names are regular files in one folder, so they are on one device. The run moved no outcome on either TMPDIR.
- Z-3: lower-casing both sides in `is_temp_name_of`. My blind edit `.then_some(name)` could not compile, so I corrected it once before any build. Killed on both at `:483:5`.
- Z-4 (the file's own metadata replaced by the leftover's base): killed on CS by item 1 `:414`, item 2 `:465` and T-a1 `:260`.

## (G) Merge readiness
- Refs read at 04:25:11–13: MG = PG = `fc59c31c…`.
  - `--is-ancestor MG H` rc 1, so tree A = H merged with MG.
  - `--is-ancestor PG MG` rc 0, so **there is no tree B**: PAIR-HARDEN has landed.
- Tree ids in Q/mg (root commit, h and m) equal D, H and MG.
- The merge conflicts in BACKLOG.md only. Resolution, by program: MG's file (431,842 B) followed by H's 9,678 added bytes. Every byte proof holds; the control was refused.
- Tree A (Q/tga from empty, 70 `Compiling` naming Q/ga): 26 binaries, **200 / 0 / 5**, EXIT 0. On CS: 9 passed.
- Grade: a Note.

## (N) Names: no N7
- Scanned: the 193 added lines and the 2 commit messages. Needles were given on the command line only, in every spelling, plus id shapes.
- Added lines: 0 hits. Messages: 1 needle (hash 0615570f9ea1, the folder name `Claude`) on the `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` trailers. That is the model's name, not the owner's: listed, not graded.
- Controls fired: a planted text line and a planted binary.

## (O) For the owner: see the last section.

## Findings against the lane
There is no Blocker and no Major.
1. **Note (RULED 7):** some lane figures are LOOSE, and my fresh runs confirm each.
   - (p1) ran in the worktree before the commit; the tree that ran is no commit.
   - The item 4 grep was ordered first but its file was born after every run.
   - The frozen-interface base binary came from round 1 in the shared folder.
2. **Note (RULED 8):** the cause of M129's 7-crate recompilation is NOT ESTABLISHED. My four counts are 0, 0, 0, 0.
3. **Note:** Z-2 is EQUIVALENT: the device clause can never be false for two regular files in one folder. Fix in words: none needed. A later check should not count it as a survivor.

## Findings against the coordinator
- `<a2>` (p2) said M129's second run "compiles nothing". The lane saw 7 and I see 0. The literal held for me and not for the lane; the cause is not established.
- `<a2>` was born at 02:54:08 (`stat`), after the lane's (p1) at 02:51 and its commit at 02:52:38. The order was used before its file existed, as with `<a1>` in round 1. A record Note.
- The README sentences the order left beside the new words: `:48` "while `ls -l` still shows `-rw-------`" and `:96-97` "`ls -l` then shows `-rw-------@` or `-rw-------+`". My probe shows that a plain file prints `-rw-------@` and an ACL file never prints `+` here. Also `:40-42` still says "exactly that pattern", which is narrower than the code. These are owner items (AFTER-BLIND RULED 3).
- Literals I corrected once: in (G), `base^{tree}`, because `base` is the commit message and not a ref (I used the root commit). Also my own toolchain completion of the (C) (iii) form with `--offline`.
- The case-sensitive check folders now sit on the project drive: round 1's `qrn-cs-82c0fc5` and this check's `qr2n-cs-ec3e8ac`. A Note.
- **My own deviations:**
  - Three read-only shell calls began with `cd` in my own shell (03:5x and 03:54); nothing was written.
  - I removed one control file I had just copied into my evidence folder (`g_resolve/side_bad`; its original is in Q/gres). The brief says to remove nothing.
  - A prompt-box line ("Wednesday tap", 04:51) named no brief, so it was not taken as an instruction.
  - A `<bd>` file `…QA-RELAY-NOTES-2_second-reader_findings.md` exists. It is forbidden to me and was not opened.

## Merge readiness
Ready. Merging with main as of 04:25 (`fc59c31c…`, which holds PAIR-HARDEN) conflicts only in BACKLOG.md, append on both sides, and the merged tree is green. The merge-in addendum must re-run four things on the real merge commit: the BACKLOG.md resolution (main's file first, then the lane's bytes), `cargo test -p coagent-relay -p coagent-cli` whole, `rn_identity_notes` with TMPDIR on a case-sensitive folder, and run.py WHOLE on a case-sensitive TMPDIR.

## For the owner, in plain words
- **What the fix round changed for you:** three small tests now guard the rule for cleaning up stale temporary copies of your relay key. Each one fails if its part of the rule is broken. The help text now tells you to use `ls -le` to see access-control entries, because on this Mac `ls -l` shows `@` on almost every file. Your key file and everything the app sees are unchanged.
- **What is still not protected:** the relay's write timeout at its flush step has no test (it is recorded in BACKLOG). Two of the new tests only run on a case-sensitive disk; they skip on a normal Mac disk.
- **What nobody has seen:** Windows, FAT/exFAT or network disks, the relay across a real network, and the key being wiped from memory (later work).
- Lines owed to you at landing (verbatim at `H`):
  - `crates/coagent-cli/README.md` (the leftover rule, still "exactly that pattern"):
    > 40: temporary file behind, holding the private key: so every `--identity-file` start, after the folder check and before
    > 41: creating or loading, removes leftover files of exactly that pattern that are regular files of yours with no group or
    > 42: other bit, and prints one line saying how many it removed; anything of the pattern that fails those checks is left
  - `crates/coagent-cli/README.md` (Known limits, kept on purpose):
    > 96: * `ls -le` prints an access-control entry as an indented line starting with a number (` 0: group:everyone allow
    > 97:   read`); `ls -l` then shows `-rw-------@` or `-rw-------+`.
  - The new help sentence, `crates/coagent-cli/src/args.rs` USAGE:
    > 22:               an access-control entry. Use `ls -le` for this, not `ls -l`: the `@` that
    > 23:               `ls -l` prints after the permissions also appears on files that have no
    > 24:               access-control entry. Use a folder of your own that you have never shared.
  - The same in `crates/coagent-cli/README.md`:
    > 51: entry. Use `ls -le` for this, not `ls -l`: the `@` that `ls -l` prints after the permissions also appears on files that
    > 52: have no access-control entry. Keep the file in a folder of your own that you have never shared (Finder's "Sharing &
  - Also README :48: "folder. An ACL can let other users read the key while `ls -l` still shows `-rw-------`, and a folder ACL that new files".

## What was NOT checked
- FAT, exFAT and network file systems.
- Non-UTF-8 names: this file system refuses them with os error 92, so that test SKIPs.
- Windows; the desktop app and the daemon running the relay; a relay across a real network.
- The flush-site write timeout (Y-3, in BACKLOG; I did not re-run it).
- Anything landing on `main` after (G)'s read at 04:25:13.
- The owner check on the `noowners` Laptop-DEV mount: no CS test shows another user's file.
- The frozen-interface run (not owed: the code is unchanged).
- The lane's `rn/` and `rln/` folders beyond `stat` and the logs I read.

## Space and re-runs
- `du -sh /private/tmp/qr2n-ec3e8ac`: 3.2G.
- CS was left in place and holds only `kindtest/a` and `kindtest/A`, 8.0K:
```
drwx------@   3 kamilkreiser  staff    96 12 Dec 04:27 .
drwxr-xr-x@ 300 kamilkreiser  staff  9600 12 Dec 03:49 ..
drwxr-xr-x@   4 kamilkreiser  staff   128 12 Dec 03:49 kindtest
```
- After a restart empties /private/tmp, the trees and targets would be gone. The logs the verdict rests on are in the evidence folder, so nothing needs a re-run unless `H` changes.
