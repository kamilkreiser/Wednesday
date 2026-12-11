SEND WITH THESE CHANGES (8)

Second reader, 2026-12-12. Read whole: the draft (23 lines); STATUS_KNOWN_TOOLS.md lines 150-234 (the file is 234 lines, not grown); ADDENDUM-2 (145 lines); the brief's Part C heading and C1 (`:103-104`); in `<kt2>` = `coagent/tools/tmp/kt/9e10aa/probe/`: `kt_c1_raise.rs`, `kt_c1_cmp.py`, `run.sh`, `item23_tree.txt`, `masked_supplement.txt`, and the two TSVs by program; in `<wt>` = `coagent/worktrees/known-tools`: `src/hash.rs`, `src/action.rs:640-700`, `src/engine.rs:1480-1525,1585-1595`, `tests/common/mod.rs:15-23,40-70,109-118`, `tests/bypass_common/mod.rs:15-30`. Git: read verbs only (`diff` between X and the tree, `log -1`). Ran one Python script in my scratchpad (`kt_tools/brute.py`, `python3 -I -B`).

The 8 changes, in the FINAL marked [SR] (18 marks): (1) outputs unchanged, by shasum; (2) the leftover-`sha256:` check replaces the `input_hash`-in-another-form check; (3) 3(ii) replaced by a full hash recomputation; (4) named figures for 3(iii) plus a byte-length check (iv); (5) a fourth control after the hash, the third pinned to a tier change; (6) a sentence for the comparer stopping and for point 2/3 failures (A-M); (7) A-P0 names the tree and checks the commit's tree and parent; (8) the STOP label rule and the archive-before-commit departure stated.

## A. Outcome table: MEDIUM
Draft results (in its order A-P4, A-P3, A-P1, A-P2, A-P0) map one sentence each for: control fails once then fires (A-P4, then down the list); a control fails twice (A-P4, STOP); keys differ or count ≠ 1 710 (A-P3); LOOSER (A-P1); STILL OPEN/CONTROLS not EQUAL (A-P2); clean, write-tree match (A-P0 commit); clean, write-tree mismatch (A-P0 STOP). Failing a control twice AND differing keys: A-P4 first, single-valued. Control fails once, fixed, keys differ: A-P3, single-valued.
Results with ZERO sentences in the draft:
- point 3 (ii) false (a glob with two hash values in a file) and point 3 (i) false: no sentence (it would only show up later as A-P2, but 3(ii) has no consequence at all);
- point 3 (iii): no expected figure, so nothing to fail against;
- point 2's anomaly is a STOP outside the ordered list, so its place in the order is not stated;
- the comparer stopping (`kt_c1_cmp.py:17-21,32,36`: bad line, duplicate key, Ask without tier, unknown decision): no sentence. The draft's third control "its decision word" changed can trigger this (a word other than Allow/Ask/Deny makes the comparer exit with no verdict);
- after A-P4's correction, the draft re-runs only "the control", not the others: a correction can break a control that had fired;
- A-P0 says nothing about the commit's own tree after the commit.
FINAL: A-M added first; A-P4 re-runs all four controls and point 3; A-P0 extended. No two sentences disagree in the draft.

## B. Does masking hide a real loosening? HIGH (the guard), conclusion: no loosening hidden
READ `src/hash.rs:42-57`: `input_hash(tool_name, cwd, tool_input)` = SHA-256 over length-prefixed tool name, cwd, and canonical JSON of the EXACT tool input (keys sorted, nothing dropped). Called once, `action.rs:665` (`raw_input_hash: input_hash(&input.tool_name, &input.cwd, ti)`). So the glob itself IS hashed (draft's "hashes the fixture's path" is incomplete; FINAL corrects it). The glob is the same in both runs (same probe, `cmp` silent by the seat's STATUS:198), so only cwd varies.
READ by `git diff -U0 8d4b319 9565246`: changed paths `BACKLOG.md`, `action.rs`, `t30_own_inbox_tools.rs`; `action.rs` hunks at `:725` (+3 doc) and `:728` only; `hash.rs` and line 665 untouched.
Point 3(ii) "each glob has one hash value within each file" is NOT a guard: the probe classifies once per glob (`kt_c1_raise.rs:43-44`) and reuses the Action for all 90 rows, so it holds by construction whatever the code does.
RAN (my script): in each file 19 globs carry a hash, 1 value each, 19 distinct; every value recomputes exactly as `input_hash("Grep", "<K>/testtmp-<side>/m2-policy/kt-c1-<pid>/ws", {"glob": g, "pattern": "TOKEN"})` with pid 29447 (`pX`) and 30491 (`pI`), 19/19 in both files (`tmp_base` = `COAGENT_TEST_TMP/m2-policy`, `common/mod.rs:18-19`; root `{name}-{pid}`, `:55`; hook cwd = `fx.ws`, `:112`). That proves each hash is a function of the probe's inputs and the run's pid only. FINAL's 3(ii) orders this recomputation. Could not establish: nothing; the fixture folders are gone (`testtmp-*/m2-policy` empty), hence the pid search.

## C. The mask's text form: MEDIUM
READ a `pX.tsv` row (`*.rs Open none Console no view`): `... tool_name: "Grep", input_hash: "sha256:55a8fd1c…b687", command: None, ...`: the draft's form is exact (Rust `Debug` of a `String`, hex lower case from `hex::encode`). RAN counts: `sha256` occurs 464 times in `pX.tsv` and 352 in `pI.tsv`, on 464/352 lines, and every occurrence is `input_hash: "sha256` (`grep -o '[A-Za-z_]*hash: "sha256'`). A second form exists in the code: `Scope::ExactInput { hash: action.raw_input_hash }` (`engine.rs:1488-1490, 1494-1496, 1520-1522`) would print `hash: "sha256:…"` in a card's options or an approval; `ExactInput` occurs 0 times in either file. The draft's anomaly sentence looks for the text `input_hash` "in any other form" and would MISS `hash: "sha256:…"`; such a row would fail closed (A-P2), not hide a loosening, but under a wrong cause. FINAL: any `sha256:` left after replacement stops. RAN: masked copies are exactly 68 bytes × count shorter (426 081 − 394 529 = 31 552 = 68 × 464; 359 337 − 335 401 = 23 936 = 68 × 352); FINAL adds this as (iv), the general over-mask check.

## D. Figures: LOW
256: STATUS:210 and :232. 1 710: STATUS:190, :206; ADDENDUM-2:56. "Both controls fired": STATUS:204-205. Staged/not committed, X local: STATUS:228. No draft figure lacks a source. FINAL's new figures (464, 352, 31 552, 23 936, 29447, 30491, the tree and parent hashes) are mine by program or from STATUS:187, :198 and `item23_tree.txt`.

## E. The controls: HIGH
c1 (`/.env` → Allow) changes the decision word at the row's START; c2 as the seat ran it (STATUS:192) appends ` PLANT` at the row's END; c3 (tier or decision word) is also BEFORE the hash (`Ask { card: Card { tier: T0, …, input_hash: …`). A broken mask that eats from the hash to the row's last quote (e.g. `input_hash: ".*"`, greedy) hides `command`, `cwd`, `targets`, `reasons` and most of `options` (where a real loosening would show) and passes all three. The whole-row mask fails c1/c2; a mask of the hash only passes. FINAL: c4 plants `reasons: [PLANT]` (after the hash, before the last quote) and (iv) checks the byte arithmetic. RAN: `[.]env Open none Console no view` and `{.env,x} …` in `pI.tsv` are `tier: T0`, `reasons: []`, so c3 and c4 have rows. c3 pinned to a tier change so the comparer cannot stop on it.

## F. The write-tree sentence: MEDIUM
STATUS:198 records `git write-tree` = `956524646ea90bd20dc125e73d8ce53a1fbed408` (also in `item23_tree.txt`: `tree=9565246…`), and `pI` was archived from that tree. Executable, but the draft does not name the hash and does not check the commit afterwards. STATUS:193 is the seat's own plan to compare the commit's tree with that hash. FINAL names the hash and adds `HEAD^{tree}` and the parent (`log -1` now prints `8d4b319… 75805f2… fc59c31…`, so HEAD is still X).

## G. "Nothing is re-run": LOW
Sound once 3(ii) is the recomputation: it proves the only difference in the hash is the pid, at no build cost. A re-run (remedy b or c) is cheap by the seat's STATUS (each tree about 6 s, STATUS:201-202, plus the load-slot reads), but remedy (c) cannot fix the path without changing the probe or `common/mod.rs:55`, and (b) proves less than the recomputation. Not recommended; the coordinator decides.
Note: the seat already ran the masked comparison (`masked_supplement.txt`, P0), so the "rules before the first run" discipline (ADDENDUM-2:56) is no longer blind for the mask; the four controls and (i)-(iv) carry the weight. FINAL asks for the rule in STATUS before the judged run.

## H. Contradictions with ADDENDUM-2 / the brief: MEDIUM
- ADDENDUM-2:8: "A different cause under a label already answered is a new `STOP Q<n>`"; the draft uses `STOP Q10 AGAIN` for every cause (LOOSER, key mismatch, tree mismatch) without saying it replaces line 8. FINAL states the replacement; the coordinator may prefer to keep line 8 instead.
- ADDENDUM-2:56 orders the after-tree as "archive the item's commit, then copy the probe in"; the seat archived the staged tree before the commit (STATUS:193, :198). The draft accepts this silently; FINAL states it.
- Draft point 1 ("no change to the two output files") vs point 2 ("replaces in BOTH files"): read literally, point 2 edits the files point 1 protects. FINAL: in memory or on copies, shasum before and after.
- Draft "Also" says P0 to P4 "replaced by the five above"; with A-M there are six (FINAL updated).
- Brief `:104` says C1's allowed class is "each answer stricter than main's"; ADDENDUM-2:109 allows COVERED SAME-RANK (296 rows by STATUS:207). Not the draft's matter; not changed.
Could not establish: whether the seat's masked copies (`pX_masked.tsv`, `pI_masked.tsv`) were made with exactly the draft's regex (the byte arithmetic matches it).
