# KT2 drafter notes: the QA-KNOWN-TOOLS-2 re-check pair (for Friday; NEVER for the check seat)

Drafter: Opus, commissioned by Friday 2026-12-12. Written 08:00-08:30 AEDT. Read-only git verbs on the project repo, `ls`, `df`, `uptime`, `od`, `shasum`, Python over `git show` / `git ls-tree` output; one Python script in this folder (`work/mtree.py`). No build, no test, no fetch, no write in the project.
**Which `main` the figures rest on:** `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (my `git ls-remote origin main known-tools` at 08:03:19 AEDT: `main` = `1d4f136d…`, `known-tools` = `88fd7ba8…`), after Friday's correction. Every merge figure (merged blob, merged tree, path lists, `M..MN` crates) was computed against `1d4f136d`; nothing in the pair rests on `00afbf1e` (it is named only as the ref `main` moved FROM).

## A. The [DRAFTER] marks, numbered, with the ruling each wants
1. **Brief §1: the fix order is read only after the blind list** (as the model hides `<a2>`). Wanted: confirm. Alternative: let the seat read `<a2>`/`<a3>` in the blind part (they are the standard judged against); I recommend NOT, because `<a2>` quotes the first verdict's findings and its own expected red lines (`:91`, `:101`), which are answers. Consequence: the blind-list items describe the round's hunks without `<a2>` item numbers.
2. **Brief §3: "light" runs** (one `--test` target or one daemon test binary in a target that already built it need no slot read). New to this pair; the model has no such class. Wanted: accept, or strike (then every mutant run and every (O) sample waits for a slot read, which adds time on a loaded machine).
3. **Brief §7: `STOP Q6` left unused.** The model's Q6 is `~/.coagent-red` (the daemon red script's file); this check runs no daemon red script. Wanted: accept the gap in numbering, or renumber Q7/Q8 down.
4. **Brief §7: the macOS `cmp -n` sentence** rests on the lane's STATUS and its four controls (`<ls>:185`), not on a run of mine (I ran no `cmp` test; shell rules). Wanted: keep it as a rule (I recommend keep: it is the one tool trap a second seat will meet in (X) and (G)), or have a second reader confirm it with a two-file control.
5. **Brief RULED section: every point is my proposal.** Wanted: rule each, delete the line.
6. **Brief RULED 1 (time): the never-cut list probably exceeds three hours of work.** My estimate by the lane's and the first check's measured times: red script whole 48-74 min; daemon suite at `H` ~32 min + bins; merged-tree daemon suite ~32 min + bins (now NEEDED: `main` changed `coagent-cli`, whose `coagent` binary the daemon tests start); probe trees two builds + runs; 5 required mutants + 2 mandatory own (each a policy test build from empty); (O) bins builds at `H0` and `M` + 15 short runs; (F1) two release builds. Roughly 3.5-4.5 h of heavy runs. Wanted: one of (a) accept "about three hours" with the cut order as written (the check will overrun and say so); (b) set four hours; (c) move (T3) at `H` into the cut list on the ground that (G)'s merged-tree daemon run also runs the lane's code (I do NOT recommend: a red in the merged tree could then not be told lane from `main`). I recommend (b).
7. **Brief RULED 2 (g): Y-G surviving is a Note against the fix order, not a Major.** The model's rule makes every survivor on an order-sketched branch a Major + finding against the order. But `<a2>` itself said Y-G is "rated by effect (it can only raise)": the order foresaw the survival. Wanted: (g) as drafted (Note), or delete (g) so Y-G falls to (h) (Major). I recommend (g).
8. **Brief RULED 3: "wider about protection: N5 if the reader would rely on it for protection, else Minor."** This is a judgement call I could not make crisp. The case it is for: item 5's refusal list says, for "both mode views", "unless another refusal applies (a sandbox flag, a relative working directory, an excluded name)"; the first verdict measured a relative cwd as refused in the OWNER views only [V:42]. If the both-agree view allows a relative cwd, the sentence names a refusal that view does not apply. Wanted: one of (a) as drafted (seat decides reliance); (b) any such sentence is N5 (strict; the order's own words would then NO GO the lane a second time); (c) Minor always, plus a finding against the coordinator (the words are the verdict's own fix text, copied by the order). I lean (c): the parenthesis reads as examples ("unless another refusal applies"), the lane wrote the order's words byte for byte, and the both-agree view is switched off in the product. NOT VERIFIED by me which refusals apply in both-agree at `H`; the pair makes the seat measure it.
9. **AFTER-BLIND: no second reader has read either file.** The model pair carries [SR] marks from a second reader; mine carry none. Wanted: a second reader before issue (I recommend: the anchors and expected reds in AFTER-BLIND §3 and §6 are all [REASONED]).
10. **AFTER-BLIND RULED section: proposed.** Wanted: rule, delete the line.
11. **AFTER-BLIND §7: what `00afbf1e` brought past `M`** was not read by me (I read only the seven newest first-parent subjects of `M..1d4f136d`; the SCANNER-WIRE-2 pair says LINK-UI's merge-in). Wanted: nothing, unless Friday wants the history named; the figures that matter (paths, crates, merge results) were computed `M..1d4f136d` directly.

## B. Outcome tables (each grade rule walked; first-that-applies; no gap found after the fixes noted)
Fixes made while walking: RULED 2 (a)/(b) rewritten (the old (b) could never be reached because (a) already covered "red on a check of the property"); RULED 7 gained a defined "round's class" and lost a duplicate row; RULED 8 gained row (0) (a row NOT red fell through to "closed"); RULED 9 gained "the merged tree does not build" (a build failure of the merged tree had no row); (S) grade 5 now names (T3) (a failing bins/daemon STEP at `H` had no row); RULED 3 gained "narrower".

**Section 4 "results that are not grades"** (before every cell): void → 1; HOME/TMPDIR build failure → 2; edit not applying → 3; instrument missed → 4; floor/load → 5; timing/port red → 6 (re-run; second graded). Otherwise → the cell's rule.

**RULED 2 (mutants)**
| outcome | row |
|---|---|
| X-1 red at `t30:422` (expected) | (a) killed |
| X-1 red at the moved strict line `t30` (c) block (a check of the mark, not the decision) | (b) killed, Note; and F-5's question goes to (C) |
| X-7 red at `:843` `.ENV` | (a) |
| X-8 red at `:868` | (a) |
| Y-F red at `:843` `/.env` | (a) |
| Y-F red only by crash | not a kill → survives → (d) NO GO N2 |
| X-1 survives | (d) N2 |
| Y-G survives, product right, only stricter | (g) Note vs order |
| Y-D survives, (P) shows `H` reads `.env/.` as `.env` | (h) Major + vs order |
| Y-D survives, (P) shows `H` itself gives `.env/.` no target (against its own doc comment) | (e) N2 |
| Y-W survives, `{src,lib}/.env` read at `H` | (h) Major + vs order |
| X-7 survives, product right, `.ENV` looser than `X` | (f) N2 |
| X-8 survives, product right | (f) Minor (stricter only) |
| own mutant shown EQUAL | (c) Note |
| own mutant survives, product right, branch not sketched by the order | (h) Major, no finding vs order |
No outcome reaches no row: (h) is the catch-all for "survives, product right"; (e) for "product wrong".

**RULED 3 (words)**: false+protection → N5; false → Major; wider-protection → N5/Minor (mark 8); wider other → Minor; narrower → Note; wording → Note; true → none. Catch-all: true. Every sentence lands; "exactly as the order worded" adds a coordinator finding at the same grade.

**RULED 6 (O)**
| samples | row |
|---|---|
| leftover > 60 s | (d) Major |
| H red 2+, H0 0, M 0, tie to policy diff | (a) N6 |
| H red 2+, M red 2+, H0 0, tie to crypto/proto | (b) Major merge-in |
| H red 2+, no tie | (c) if step 4 shows the time field, else (e) |
| any red at H0 | (c) Note |
| reds at 2 trees, no pattern | (c) |
| 1 red total | (e) Note |
| 0 reds (likely) | (e) Note, sample counts |
(e) is the catch-all.

**RULED 7 (P / F-1)**
| outcome | row |
|---|---|
| `/.env` closed link nothing excluded `Allow(PostSessionRead)` at `H` | (a) NO GO N5 (F-1 not closed) |
| `/.env` at `.env`'s answer everywhere, and some row LOOSER at `H` than `X` | (b) N2 |
| a STILL OPEN glob (`[.]env`) differs `X`→`H` after masking | (c) N3 |
| a non-`Grep` row of the first check's probe differs | (c) N3 |
| `.env/.` stricter at `H` (in the class) | (e) closed (no row before it) |
| `x**/.env` in class but not at `.env`'s answer | (d) Note |
| all as expected | (e) closed |
Catch-all (e).

**RULED 8 (C)**: row not red twice → (0) N4; F-5 row red on the strict line → (a) Minor (N4 if skip-copy shows no decision check fails); red on other non-property line → (b) N4; N-2 control not red → (c) Note; else (d). Catch-all (d).

**RULED 9 (G)**: `MG` = `M` → nothing; not ancestor / not a commit → Note vs coordinator; landed → nothing; BACKLOG-only conflict → none; no conflict + proofs hold → none; proof fails → Minor merge-in; other conflict → Minor merge-in; merged build fails → Major merge-in; merged red not in (T3) → Major merge-in; red also in (T3) → graded in (S)/(O). Every path ends in a row.

**(S) grades 1-8**: `gb_c` red → (O); `red_decide_slow` → 2; other row not red → 3 N4; normal build red → 4; STEP of T1/T3 → 5; other daemon red → 6; unaccounted figure → 7; leftover → 8. A run with everything green reaches no row: no finding (stated by absence, as in the model).

**(D), (X)**: each check "as named" or N1 / Note (X: N1 only if it changes a lane byte or adds a path; else Note).

## C. Findings
**Against the fix order (`<a2>`), the coordinator's:**
- **FO-1 (the weakness asked about, plainly).** Every spelling item 2 added to `t30` (i) has a last meaningful part that is literally `.env` (`/.env`, `./.env`, `a/../.env`, `a//.env`, `.env/`, `/x/.env`, `../.env`). So each of the fallback's three rules is pinned from one side only: (1) the skip of `.` and `..` parts is never exercised (no spelling ends in `.` or `..`): mutant Y-D (`find(|c| !c.is_empty())`) survives every row [REASONED]; (2) the guard is never met with a bracket, brace or backslash in an EARLIER part (`{src,lib}/.env` counts 0 in `t30`): mutant Y-W (the whole-glob guard the order's own drafter wrote and its second reader rejected as "the N5 shape again", departure (11)) survives [REASONED]; (3) no refused glob that names no credential file is a row (`/src/main.rs` lived only in the uncommitted probe), so a fallback that over-reads survives. The order's hand walk and probe hold all three shapes (`.env/..`, `{src,lib}/.env`, `/src/main.rs` [A2:51, :56]) but none became a test row. Same family as SCANNER-WIRE's "every shape at the end of the text": the test's inputs all share the one position the fix reads. Both mandatory mutants are in the AFTER-BLIND, not the brief.
- FO-2. Item 2's excluded loop uses only `**/.env*`; the default exclusion list (which F-1 named) is never used in `t30` (`default` 0 in the file; control `state_with(` 2).
- FO-3. Item 1d's `cmp -n 431842` literal cannot print nothing on macOS when the files differ in length (lane's controls, `<ls>:185`); the lane proved the prefix another way and took no STOP. The order's literal was wrong.
- FO-4. Item 2's probe printed `input_hash`, which hashes the fixture path (recorded by `<a3>:24` already).
- FO-5. Item 5's words copied the verdict's fix text without its per-view table [V:42]: "a relative working directory" may not refuse in both-agree; "empty cwd", "stop", "pause" not named. Unverified (mark 8).
- FO-6. Closing (c) accepts one green alone as enough for a whole-suite red (the same pattern the SCANNER-WIRE-2 pair seeded).
- FO-7. The order's merge check named `M`; `main` moved twice before the re-check, and the second move changed `coagent-cli/src` (the `coagent` binary the daemon tests start). So (G) must build and test the merged tree, unlike the model, where `main` touched only `apps/` and `BACKLOG.md`.

**Against the lane (Notes at most, for the check to confirm):** untaken STOP Q6 on the `cmp -n` line (its own disclosure); (p1)/(p2) started at load 9.09/10.07 with `slot.sh` exiting 0 on `SLOT WAIT` (disclosed, fixed after); two `cd`s (disclosed). Its fix-round scratch `9e10aa/` sits on the project drive (10 GiB free) and holds `tools/` with daemon run folders, plus several targets: disk, not a finding of the branch.

**Against the coordinator (other):**
- The commission says the lane's STATUS lists "Open items … `gb_c_another_sessions_witness_is_not_consumed` red at a commit it calls M". Its "Open" line in the fix round is under "UNVERIFIED" (`<ls>:388`), not an "Open" heading (the first round's "Open: none", `<ls>:165`). Wording only.
- My shell rules forbid `cargo`; the pair's every expected red is therefore [REASONED].

## D. What I verified at source, and how
- Refs: `ls-remote` 08:03:19 (H, MN=1d4f136d); `cat-file -t` commit for H, H0, M, 00afbf1e, 1d4f136d, D.
- Ancestry: `merge-base --is-ancestor` H0→H 0, M→H 0 (control), M→MN 0, MN→H 1, H→MN 1; `merge-base H MN` = M; `merge-base H0 M` = D.
- First-parent `H0..H`: 5 commits, one merge (X = 8d4b319, parents H0, M), dates 04:16:16 to 04:31:24; `rev-list --count H0..H` 13. The lane merged main in at X; main `M` = fc59c31c.
- `git diff --stat H0 H` (15 files incl. main's), `--numstat X H` (5 files), `--name-only H0 X` (11), `M X` (13), `M H` (13) = `D H0` (diff silent); `X^{tree}` 88c567a3 (= order's), `X:BACKLOG.md` b7976183 (= order's).
- The whole fix-round diff `X..H` read (crates, docs, BACKLOG).
- Crate trees at D/H0/X/M/H/MN by `rev-parse`; daemon `Cargo.toml` deps; daemon tests' `bin("coagent")` users by `git grep`.
- BACKLOG sizes, prefixes, marker counts, merged blob 8b7b25a3 and merged tree 099c7ff8 by Python (`work/mtree.py`), two routes, controls H tree and MN tree equal to `rev-parse`, control blob hash equal to `rev-parse H:BACKLOG.md`, flipped-byte control.
- Anchors counted by Python `str.count` on `git show` blobs: Y-F block (12 lines) 1, guard (3 lines) 1, `.find(…)` 1, X-7/X-8 line 1 at H and H0, X-1 insertion anchor `let (kind, mut t) = unknown_shell(…)` 1 (H0's `:508` `}` counts 4), X-5 line 1, `gb_call_bound.rs:221` assert line 1 (message alone 5); `t30` counts with positive controls (section 0 of the AFTER-BLIND).
- `t30` lines `:203-208`, `:420-426`, `:800-870`; `patterns.rs` Anywhere rows; `bypass.rs:98-102`; `engine.rs:1544` (by `git grep`); `gb_call_bound.rs:200-225`.
- `<e1>`: `P/` and `F/` listings; sha256 of `qkt_probe_v3.rs` (e552b32e…, = the verdict's), `kt_diff.rs` (4a9567f0…), `compare.py` (c99d7262…); `c1_unsplit_*.tsv` 3 640 rows, 8 globs ×455; `M/x1,x5,x7,x8.diff`, `M/stage1.sh`, `F/frun.sh`; verdict line 1 by `od -c` (U+2014 present).
- `<lsw2>` listing; `closing/c_M_test.log` lines 377/392/402 by `grep -F`; `c_head_test.log` 86 result lines, 0 `test result: FAILED`.
- BACKLOG search for the open test at H and MN (3 hits each, none a flake record).
- Preconditions: `Q` absent; verdict, evidence folder, STATUS absent; `/private/tmp` `^qkt2` 0, `^qkt` 1; `df` 10 GiB / 151 GiB; load 7.14; 12 CPUs.

## E. What I could not verify
- Any compile or run: every expected red (X-1 at `:422`, X-7/Y-F at `:843`, X-8 at `:868`), every expected survivor (Y-G, Y-D, Y-W), that the first check's probe v3 compiles at `X` and `H`, that (F1) is equal everywhere, that the merged tree builds and its daemon suite passes.
- Which refusals apply in the both-agree view at `H` (mark 8 rests on [V:42]).
- `src/glob.rs` refusal list (taken from `<a2>:31`); whether `component_match` treats `{`/`[` in the NAME as literal (Y-G's expected survival rests on it).
- The second readers' findings on `<a2>`/`<a3>` (not opened).
- The lane's claim that the two failing values differed only in `last_proven_frame_s` (values not read).
- The `cmp -n` macOS behaviour (lane's controls only).
- Heavy-run times in mark 6 are from the lane's and first check's logs, not measured.
