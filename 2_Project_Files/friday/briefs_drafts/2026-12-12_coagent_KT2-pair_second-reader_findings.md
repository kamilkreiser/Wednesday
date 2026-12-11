# KT2 second reader's findings: the QA-KNOWN-TOOLS-2 re-check pair (for Friday and her successor seat; NEVER for the check seat)

Second reader: Opus, commissioned by Friday, Sat 2026-12-12, 08:20 to 08:45 AEDT. Read whole: the two candidates and the drafter's notes; the model pair (QA-SCANNER-WIRE-2 brief and AFTER-BLIND); the first verdict `gate_KNOWN_TOOLS_verdict.md`; the fix order (ADDENDUM-2) and its answer (ADDENDUM-3); the first check's brief (its RULED, STOP rule and (T2)) and AFTER-BLIND (its RULED); the lane brief's sections 5, 6, 10, 11 and `:61`, `:150`; the lane's STATUS `:176-393`. Code read at the head with git read verbs only. No build, no test, no fetch, no write in the project.

Outputs: `KT2_check_brief_FINAL.md` (204 lines, 72 053 bytes) and `KT2_AFTER-BLIND_FINAL.md` (140 lines, 35 871 bytes), each change marked [SR], [SR-PROPOSED] or [SR-DISPUTED]; no [DRAFTER] mark left (0 by `grep -c -F '[DRAFTER'`; the candidate brief held 9, the candidate AFTER-BLIND 3); `SENT-TIME` exactly once in each, where the model has its sent time.

**Recommendation: SEND WITH THESE CHANGES (24 changes, all already in the FINALs), once Friday has ruled the 10 items below.** The FINALs are written to my recommendation on each item, so if Friday agrees with all 10 they can go as they are.

## FOR FRIDAY'S RULING (10 items)

Each item below is a ruling in the candidates, or a point in your rulings, that differs from the model pair or has no counterpart there. The FINAL is written to my recommendation and marked as shown.

1. **Brief RULED 2 (d): Y-F (the fallback removed) surviving = NO GO (N2).** [SR-PROPOSED] The model has no counterpart: its order-sketched mutant Y-T is a Major. Your ruling 7 lists the guard-drop mutant, Y-D and Y-W as Majors, but does not mention Y-F. **Recommend N2.** Y-F undoes the round's whole fix for F-1. If it survives, no lane test holds the one thing the round was ordered to close. The lane brief's own rule (`<lb>:177`) is that a mutant stops a merge when it "shows the lane's OWN new branch unguarded". The alternative is a Major under ruling 7's general wording.
2. **Brief RULED 2 (f): X-7 and X-8 graded by effect** (Minor if every answer the mutant moves stays at least as strict, N2 if one is looser). [SR-PROPOSED] This differs from the model's AFTER-BLIND RULED 1, where any re-applied first-check mutant that survives is N2. **Recommend keeping it graded by effect.** Both mutants attack C1, which the first check's own RULED 5 and `<lb>:177` grade by effect. I also corrected the drafter's "carried" wording: the first check used N3, and this check's mutant kind is N2. AFTER-BLIND RULED 1 now points at it.
3. **Brief RULED 2 (e): what "acts wrongly" means.** [SR] The model has no counterpart. The candidate gave the same observation two grades. Example: `.env/.` getting no target at `H`, against its own doc comment, is N2 under RULED 2 (e) when Y-D survives, but only a Note under RULED 7 (d). **Recommend:** "acts wrongly" = a (P) row that RULED 7 grades (a), (b) or (c). A doc comment that claims more than the code does is still graded in (W), by RULED 3 (a).
4. **Brief RULED 4: the policy suite rests on the red script's normal build.** This has no counterpart in the model: the model's RULED 4 is about the daemon step. It copies the first check's RULED 2 (a). **Recommend keeping it.**
5. **Brief RULED 6 (c): what counts as evidence of a clock fault.** [SR-PROPOSED] The model's (c) rests on a measurement in step 4. The candidate's (c) rested on step 4's copy, which only runs after a red. With a red this rare, five runs of that copy show nothing. **Recommend:** (c) applies when every red of the check differs, by step 2's key-by-key comparison, only in fields the step 3 reading ties to the clock (with `file:line`), confirmed by step 4 where step 4 ran. The likely cause is `engine.rs:1544` at `H`, `last_proven_frame_s` = `elapsed().as_secs()`.
6. **Brief RULED 7 (grading for (P) and F-1).** No counterpart in the model. It defines the round's class from the fix order and the code's doc comment, then grades: (a) F-1 not closed → N5; (b) any row looser → N2; (c) a change outside the class → N3; (d) a class row not at its plain-glob answer → Note; (e) closed. **Recommend keeping it as drafted**, tied to RULED 2 (e) by item 3.
7. **Brief RULED 8 (grading for cell (C)).** No counterpart in the model; it comes from the first check's RULED 11 and its AFTER-BLIND's RULED 8. **Recommend keeping it, with my fix to (c)** (finding M-7).
8. **Brief RULED 9: rows the model's RULED 3 lacks.** It adds "the merged tree does not build: Major for the merge-in" (the drafter's), plus my rows: the `gb_c` test red in the merged tree goes to (O), and a policy-suite red in the merged tree is graded like a daemon red. **Recommend keeping them.** Without them a build failure, or a `gb_c` red in the merged tree, has no row or two rows.
9. **Your ruling 3: no label collision, and no renumbering.** [SR-DISPUTED] Both halves cannot hold literally. The lane's STATUS uses `STOP Q1` to `STOP Q10` (its brief's Q1 to Q5 plus the fix order's Q6 to Q10, for other causes). So every `STOP Q<n>` this check can use already names a different cause in the lane's record. The first check's `STOP Q4` covered both "literal fails after one correction" and "moved HOME"; this check splits those into Q2 and Q4. The model had the same structure and was issued. The FINAL keeps the numbers and adds one sentence: the labels live only in this check's own STATUS, the lane's and the first check's labels name other causes, and every STOP line carries its cause on the line above. **If you want literal no-collision:** give this check its own label form (for example `STOP K2-Q<n>`). That changes the last-line forms your waiter reads, so it is your call.
10. **Your ruling 11, "its suites": my reading.** I wrote (G) step 5 so that a suite of (S) stands for the merged tree only when the following are equal, by program, at `H` and in the merged tree: its crate, every `coagent-` crate it depends on, every crate whose binary its tests start, the root `Cargo.toml` and `Cargo.lock`. Every other suite runs in `Q/ga`. Against `MN`, the daemon suite runs: `main` changed `coagent-cli`, whose `coagent` binary the daemon tests start, and `coagent-relay`, a daemon dependency. The policy suite stands: its crate is `H`'s and it has no `coagent-` dependency. **If you meant "every suite, always":** add the policy suite in the merged tree. The lane's whole-suite run took 44 minutes.

**Your rulings as written into the FINALs, not reopened:**
- Ruling 1: `<a2>` and `<a3>` stay hidden until the blind list is written, as the model hid its order.
- Ruling 2: the light-run class is kept, now with a written definition, a load rule and an outcome table (finding M-1).
- Ruling 4: on the `cmp -n` question, see the end of this file.
- Ruling 6: four hours of work, and no re-attack of a first-verdict finding is ever cut (now written into RULED 1).
- Ruling 7: the guard-drop mutant, Y-D and Y-W surviving are each a Major plus a finding against the fix order; the drafter's (g) "Note" is struck.
- Ruling 8: see finding H-4.
- Ruling 11: (G), with item 10 above.

## Findings

### HIGH

**H-1. Three of the drafter's four fix-order weaknesses leaked into the brief, almost word for word.**
- Candidate brief line 37, blind item (1), told the seat what to look for: "upper case, an earlier part holding a bracket, brace or backslash, a last part that is `.` or `..`, a refused glob that names no credential file".
- Candidate brief line 88, cell (P), listed the same shapes as spellings the seat must probe, and named the default exclusion set beside them.
- These are exactly the weaknesses the drafter found in the fix order's test rows (AFTER-BLIND §6 points 1, 3 and 4).
- The model's equivalent item names only dimensions ("where in the text the shape stands, which part of a text a broken scan could read").
- **FINAL:** blind item (1) asks only "which spellings the rows hold, which part of each spelling the fallback reads, and which part a broken fallback could read instead". Cell (P)'s own spellings are now "every spelling `<v1>` F-1 and `<a2>` item 2 name (its hand walk, its probe's three groups, its FOR THE CHECK BRIEF list), and, for each refusal `src/glob.rs` names and each step of the fallback, one spelling that step must read and one it must not". Cell (P) is completed after the blind part, so this still makes the seat probe `.env/.`, `{src,lib}/.env` and `/src/main.rs` (all in `<a2>:51`, `:56`, `:131`).
- What remains in the brief: the default set stays in (P)'s state list, because it is the first check's state set ("no / default / `**/.env*`", `<v1>:41`) and the probe needs it. RULED 7 keeps the round's class wording, which is the code's own doc comment, visible in the diff.
- Leak scan with a control, using needles from a file: in the candidate brief the needles hit at lines 37, 88, 132 and 191; in the FINAL they hit only at 89 (the state set), 192 (the class definition) and 162 (an unrelated "ends in", in the `cmp` rule).
- All four weaknesses are still in the AFTER-BLIND: §6 points 1 (Y-D, Y-W), 3 and 4, and §8.

**H-2. The brief stated an expected result, and graded it against your ruling 7.**
- Candidate RULED 2 (g), line 179: "Y-G survives … a Note against the fix order (the order foresaw it, "rated by effect")". This tells the seat, before its blind list, that the guard-drop mutant is expected to survive.
- Candidate (M), line 94, also gave Y-F's and Y-G's edits in the brief.
- **FINAL:** (g) is struck. Y-G now falls under the new (g) (the old (h)): a Major against the lane's tests, not a NO GO, and a finding against the fix order, whose sketched fallback and guard are named as such a branch. (M) now says only that each edit, anchor and expected red is in the AFTER-BLIND (AFTER-BLIND §3 already held them). The AFTER-BLIND's Y-G line and its RULED 1 now say (g), Major, by your ruling.

**H-3. The brief's top heading failed the words gate.** Candidate line 11 read "… the merge-in nothing but `main` and the lane; does `H` merge with the `main` of the hour …". **FINAL:** "… its two-parent commit `X` nothing but `main` and the lane; does `H` join the `main` of the hour cleanly …". Gate scan: the needle file `work/gate_words.txt` (merge, push, start, deploy, continue, resume, archive, begin, proceed) run over every `#` heading line with `grep -i -f` hits 0 in both FINALs (12 headings each). Control: the same filter hits 1 in the candidate brief's headings. File names: `2026-12-12_coagent_QA-KNOWN-TOOLS-2_check_brief.md` and `2026-12-12_coagent_QA-KNOWN-TOOLS-2_AFTER-BLIND.md` hold none of the nine words.

**H-4. The words rule did not follow your ruling 8, and that rule can decide a NO GO.**
- Candidate RULED 3, line 181: a sentence "wider about protection" is "N5 if the reader would rely on it for protection, else Minor" (marked [DRAFTER 8]).
- **FINAL** (your ruling 8), first that applies:
  - (a) claims more protection than the code gives (the first check's N5: what is asked, allowed, refused, never decided, measured or closed), shown by a run or a code line → N5;
  - (b) false in any other way → Major (as the model);
  - (c) wider than tested, but no input shows it false → Minor, plus a finding against the coordinator;
  - (d) narrower → Note; (e) wording or placement → Note; (f) true → no finding.
- The seat must say what a plain reader takes from each sentence it grades (a) or (c).
- **For your awareness, not changed:** the sentence most exposed to this rule is the fix order's own (item 5, copied byte for byte by the lane into four places). It says the two reads are "allowed in both mode views for a bound session unless another refusal applies (a sandbox flag, a relative working directory, an excluded name)". The first check measured a relative or empty working directory as refused in the OWNER views only (`<v1>:42`). `docs/POLICY.md` §11, three lines above the round's hunk, names `t21 known_limit_relative_shell_cwd_is_allowed_with_verified_sandbox`. If the seat reads the parenthesis as a claim about both views, its rule (a) gives N5, and the lane gets a NO GO on your order's words. If it reads the parenthesis as examples, no finding. The FINAL leaves that reading to the seat and makes it say which.

### MEDIUM

**M-1. The "light" run class had a definition gap (your ruling 2).**
- Candidate line 61 called a run light when it was in "a target that already built it". But the commands the brief names did not do that:
  - (M) said "after the copy's build" and named no build command;
  - (O) built only the binaries before its light series, so the first series run would compile the test binary with no load check.
- **FINAL** (section 3, its own point):
  - *Definition:* a fixed `cargo test` command, run after the same command with `--no-run` has run in the same tree and target. The `--no-run` run is heavy, and it is the "build" every cell names.
  - *Which runs are light:* (M), (C) and its N-2 control, (P), (O)'s series, and a re-run under section 4 result 6.
  - *Load rule:* no slot read; the load is written down; never beside any other run of the seat's.
  - *Outcomes, first that applies:* L1, a `Compiling` line appears → it was not light: a self-reported Note, and the result still counts; L2, a red that could be timing → result 6; L3, otherwise → the cell's grade.
  - (M), (C), (O) and (P) now each name their `--no-run` step.

**M-2. The same observation got two grades** (RULED 2 (e) against RULED 7 (d)). Fixed by FOR FRIDAY'S RULING item 3.

**M-3. RULED 9 had no row for `gb_c_another_sessions_witness_is_not_consumed` going red in the merged tree.** (S) grade 1 sends that test only to (O), but (G) is not part of (S), so RULED 9 would have graded it a Major against the merge-in. The FINAL sends it to (O) as one more sample.

**M-4. RULED 6 (c) depended on a step that cannot show what it was asked to show.** See FOR FRIDAY'S RULING item 5. The FINAL bases (c) on step 2's key-by-key comparison plus the step 3 reading.

**M-5. Cell (W) hinted at the drafter's weakness 5.** Candidate line 132: "whether any other refusal (a stop, a pause, an empty working directory) applies there too". Those are the first verdict's per-view refusals (`<v1>:42`, `:121`), the material of weakness 5. The FINAL says "every other refusal that applies there (name each from the code at `H`, with `file:line`)".

**M-6. Your ruling 11 was not met.** Candidate (G) step 5 let the policy results stand for the merged tree on an unshown crate-level argument, and did not say which suites run. See FOR FRIDAY'S RULING item 10. The FINAL writes the equality rule and adds a policy-suite run for the case where it does not hold.

**M-7. RULED 8 (c) had a gap.** An N-2 control that went red on a line other than (i)'s `assert!(ok, …)` (`t30:843`), or by a crash, fell through to (d) "closed". FINAL: "not red, or red first elsewhere" → N-2 NOT CLOSED.

**M-8. Cell (P): the first check's probe was not runnable as written.**
- The evidence file is named `P/qkt_probe_v3.rs` (sha256 `e552b32e…`, matching `<v1>:38`). It ran as `tests/qkt_probe.rs` (`<v1>:38`, `:164`).
- It writes only where the environment variable `QKT_OUT` points (`env::var("QKT_OUT")` at `:177`). It declares `mod bypass_common; mod common; mod owner_common;`.
- The FINAL names the file name and says to read the variable from the file. The variable's name is left out of the brief; the seat reads it.

### LOW

- **L-1.** AFTER-BLIND §0 listed seven `Anywhere` credential patterns "at `:129-175`". At `H` there are nine, at `:169-177` (`*.pfx` and `.npmrc` were missing); the `CREDENTIALS` list itself spans `:129-209`. Fixed. Y-G's expected survival still holds: neither `{.env,x}` nor `.e[n]v*` matches any of the nine as a literal name.
- **L-2.** AFTER-BLIND §0 crate table: the `X` column showed "—" for crypto, proto, cli and relay. Filled in: `c7d539fd35`, `2169b4a3cd`, = (`2939e61e31`), = (`76d90b6c40`). Every cell of the table re-read.
- **L-3.** AFTER-BLIND §4 said "`X`'s file a byte prefix of `H`'s: NOT measured". I measured it: true. Also true: `X`'s bytes after `M`'s equal `H0`'s bytes after `D`'s.
- **L-4.** Brief "Fixed": "the base of every comparison of yours between two heads is `X`" contradicted (O) (`H`, `H0`, `M`), (X) and (G). FINAL: `X` is the base for (D), (P) and (F1); the other cells name their own heads.
- **L-5.** Brief blind item (3) put the round's (i) hunk "near `:834`". The changed lines are `:837-841` (`:834` is only the hunk header's start). Fixed.
- **L-6.** Brief (D): `<lb>` section 6 has 19 lines holding a 64-hex hash in `:114-138`. The 18 protected rows are `:117-134`; `:136` is a "for the record" line with other hashes. A program extracting "the sha256 lines" could catch `:136`. FINAL names the rows.
- **L-7.** (S)'s grades had no catch-all. Added "9. None of these: no finding."
- **L-8.** RULED 2 (f) said "the first check's RULED 5, carried" but changed that rule's N3 into N2. The wording is fixed (FOR FRIDAY'S RULING item 2).
- **L-9.** Brief section 6, BLUF point 1, named F-1's spellings. FINAL: "whether the first check's NO GO finding (the AFTER-BLIND names it) is closed".
- **L-10.** The `cmp -n` rule rested on the lane's controls only (the drafter's mark 4). It is now worded to the manual page and my own control (see the end of this file), in the brief's section 7 and in AFTER-BLIND §6 point 6 (a).
- **L-11.** The STOP-label sentence: see FOR FRIDAY'S RULING item 9.
- **L-12.** The brief's Marks paragraph defined "[DRAFTER]" and told Friday to delete each one. Replaced with definitions of [SR], [SR-PROPOSED] and [SR-DISPUTED]. Friday's and the second reader's reads are added beside the drafter's: ls-remote 08:22:12, `df` and `uptime` 08:26.
- **L-13 (Note; no change).** Parked seats' file-name patterns:
  - The literal strings `QA-KNOWN-TOOLS_ADDENDUM` (the first check's addenda) and `_coagent_KNOWN-TOOLS_ADDENDUM` (the lane's) do NOT occur in `…_QA-KNOWN-TOOLS-2_ADDENDUM-<n>…`, the check brief or the AFTER-BLIND.
  - But a glob such as `STATUS_QA_KNOWN_TOOLS*` or `gate_KNOWN_TOOLS*verdict*` matches both the first check's files and this check's.
  - Your waiter for this seat should match `STATUS_QA_KNOWN_TOOLS_2.md` exactly.
- **L-14 (Note, against myself).**
  - I wrote scratch files besides the three outputs, all inside `kt2/work/`: copies of blobs (`action_H.rs`, `t30_H.rs`, `BL_*.md` and others), my counting, tree and edit scripts (`counts.py`, `bl.py`, `sr_tree.py`, `sr_apply*.py`, `*_edits*.py`), the `cmp` control folder `cmpn/`, and needle files. Nothing was written outside `kt2/`. The drafter's `work/mtree.py` was not touched.
  - One `git show "$H:…"` without braces failed under zsh (the brief's own warning) and was re-run with braces; it was a read, with no effect.

## Tables walked (first that applies; every reachable result → exactly one row)

**Section 4's results that are not grades** (unchanged; the same as the model): void → 1; HOME/TMPDIR → 2; edit does not apply or compile → 3; instrument missed → 4; floor or load → 5; timing red → 6; otherwise → the cell's own rule. No gap.

**Light runs (new):** a `Compiling` line in the log → L1; timing → L2; otherwise → L3. No log → VOID (result 1). No gap.

**Brief RULED 2 (mutants), FINAL rows (a) to (g):**

| result | row |
|---|---|
| red at the expected line, which is a check of the property | (a) killed |
| red at another line that checks the same property | (b) killed, Note |
| red by crash only | not a kill → falls to the survivor rows |
| shown EQUIVALENT | (c) Note |
| X-1 survives | (d) N2 |
| Y-F survives | (d) N2 [SR-PROPOSED] |
| any other survivor, and a (P) row graded RULED 7 (a)/(b)/(c) | (e) N2 |
| X-7 or X-8 survives, product right, moves only stricter | (f) Minor |
| X-7 or X-8 survives, product right, moves one looser | (f) N2 |
| Y-G, Y-D, Y-W or the seat's own survives, product right | (g) Major + a finding against the fix order (the order's sketched branch) |
| the seat's own survives on a branch the order did not sketch | (g) Major |
| edit does not compile | section 4 result 3 (never a survivor) |

No gap; (g) is the catch-all for "survives, product right". The old (b) is now reachable, because (a) needs the expected line.

**Brief RULED 3 (words):** protection claim beyond the code → (a); false in another way → (b); wider than tested, not shown false → (c); narrower → (d); wording → (e); true → (f). Every sentence lands in exactly one row; a sentence worded by `<a2>` also gets a finding against the coordinator.

**Brief RULED 6 (cell (O)):**

| samples | row |
|---|---|
| a process of the run alive more than 60 s after its test ended | (d) Major |
| red twice or more at `H` only, tied to `M..H` | (a) N6 |
| red twice or more at `M` and `H`, never at `H0`, tied to `H0..X` | (b) Major for the merge-in |
| red at two or more trees, or at `H0`, or only clock fields differ (step 2 plus step 3) | (c) Note against the test |
| no red, or no pattern | (e) Note with sample counts |

A single red at `H` with clock-only keys lands in (c); a single red without that evidence lands in (e). No gap.

**Brief RULED 7 ((P) and F-1):**

| result | row |
|---|---|
| one of F-1's seven spellings not at `.env`'s answer | (a) N5 |
| any row looser at `H` than at `X` | (b) N2 |
| a row outside the class differs after masking (non-`Grep` rows included) | (c) N3 |
| a row in the class (not one of the seven) not at its plain-glob answer | (d) Note, plus (W) |
| otherwise | (e) closed |

One overlap, handled by the order: a row of the seven that is also looser goes to (a) N5. NO GO either way. No gap.

**Brief RULED 8 ((C)):** not red twice → (0) N4; an F-5 row first red on the strict line → (a) Minor, or N4 when the skip copy shows no decision check fails; any of the four rows first red on a non-property line → (b) N4; N-2's control not red at `:843` on a mode view → (c) Note; otherwise → (d). Gap fixed: M-7.

**Brief RULED 9 ((G)):**
- `MG` = `M` → nothing to grade;
- `MG` not a commit, or not a descendant of `M` → Note against the coordinator;
- the lane has landed → nothing;
- conflict only in `BACKLOG.md`, resolved → none;
- no conflict, both proofs hold → none; a proof fails → Minor for the merge-in;
- any other conflict → Minor for the merge-in;
- the merged tree does not build → Major for the merge-in;
- a merged-tree red not seen at `H` → Major for the merge-in;
- a red also seen at `H` → graded in (S) or (O);
- `gb_c` red in the merged tree → (O) [SR];
- a policy red in the merged tree → like a daemon red [SR].

No gap after M-3.

**(S) grades 1 to 9:** `gb_c` → (O); `red_decide_slow` → 2; another row not red → 3 (N4); normal build red → 4; a STEP fails → 5; another daemon red → 6; a figure not accounted for → 7; a leftover process → 8; otherwise → 9 (none). No gap.

**AFTER-BLIND RULED 1 to 6:** each points at a brief row; "the row that NAMES the mutant applies" settles overlaps (as in the model).

## The re-attacks of first-verdict findings the fix order took in (by the check's own inputs; pass/fail over state the product owns)
- **F-1:** cell (P) runs the first check's own probe, plus the seat's own probe at `X` and `H`, over `Decision` values the policy crate returns. Y-F, Y-D, Y-W and Y-G run on the product code. (W) re-reads §3 `:157` and §10 rule 5 against (P). RULED 7 grades the product's answers, not the lane's test results. Never cut.
- **F-3:** (W) checks the four sentences against the per-view refusals in (P) or the seat's own probe row (code `file:line`). RULED 3. Never cut.
- **F-4:** (D) by program: item 4's two removed lines are byte-equal to the two added lines, directly above `fn glob_root(`. Plus (W). Never cut.
- **F-5 (two items):** (C) runs each row's own line by hand and grades its first `panicked at` line; the skip copy follows the first check's RULED 11. X-1 goes in (M). Never cut.
- **N-2:** (C)'s control is the seat's own scratch copy with the class switched to the next one in `RefusedClass::ALL`, which at `H` is `CriticalSpelling` (`bypass.rs:98-100`). The anchor `RefusedClass::Credential` appears 2 times in `t30` at `H`, at `:838` and `:840` (control: `RefusedClass::` appears 8 times). It must go red at `:843` on a mode view. Never cut.

## Heavy cells: slot rule, floors, folders, processes (checked)
- **Slot rule:** load below 8 on two reads 20 s apart, quoted, before every heavy run; one heavy run at a time; light runs defined (M-1).
- **Floors:** 6 GiB on Laptop-DEV and 8 GiB on `/private/tmp` (the system disk) before every build or test, with `STOP Q-DISK` at each. Free at 08:26: 10 GiB and 150 GiB.
- **Folders:**
  - The one folder is `Q` = `/private/tmp/qkt2-88fd7ba` (25 bytes). Absent at 08:25; no `/private/tmp` name starts with `qkt2` (count 0); one starts with `qkt` (count 1).
  - Nothing is written under `<proj>` except the check's STATUS; the verdict and evidence go under FRIDAY `0_Brain/reference`. cargo and rustup files under `<tools>` are the stated exception.
- **Processes:** only the seat's own, stopped by recorded pid (`/bin/kill` CONT, TERM, then KILL); never by name.
- **The red script:** its relative form `bash crates/coagent-policy/red-controls.sh` matches `heavy_runs.sh:23`'s pattern. The script does not source `scripts/env.sh` and calls `cargo test … --offline` without `--locked` (`:119`, `:135`), so the (T2) form sets `CARGO_HOME`, `RUSTUP_HOME` and `PATH` itself, as the first check's (T2) did.

## What I recomputed, and what I could not
**Recomputed or re-read at source (read verbs and Python only):**
- **Refs:** `ls-remote` at 08:22:12 gave `known-tools` = `88fd7ba8…` and `main` = `1d4f136d…`. `cat-file -t` prints commit for `H`, `H0`, `M`, `D`, `MN` and `00afbf1e`.
- **First-parent `H0..H`:** five commits. `X` = `8d4b3194…` (parents `H0`, `M`; 04:16:16), then `bc60cf14` 04:30:12, `50b705b9` 04:30:29, `5824e65e` 04:31:05, `88fd7ba8` 04:31:24. `rev-list --count` = 13.
- **Ancestry:** `merge-base H MN` = `M`; `merge-base H0 M` = `D`; `H` is not an ancestor of `MN` (1); `M` is (0).
- **Diffs and trees:**
  - `--numstat X H`: 2/0, 17/3, 1/1, 23/6, 10/8 on the five paths.
  - `M..H` names = `D..H0` names (13, `cmp` silent).
  - `H0..X` = main's 11 paths; `M..X` = 13 paths.
  - `M..MN`: 30 paths (21 under `apps/`, `BACKLOG.md`, 8 under `crates/`); 19 commits.
  - Trees: `X^{tree}` `88c567a3…`; `H^{tree}` `224ed38b…`. Blobs: `X:BACKLOG.md` `b7976183…`; `H:BACKLOG.md` `d03e9938…`.
  - Blob-equal at `H0` and `H`: `engine.rs`, `bypass.rs`, `owner_mode.rs`, `glob.rs`, `red-controls.sh`, the crate `Cargo.toml`.
  - Equal at `M` and `H`: root `Cargo.toml`, `Cargo.lock`, and the daemon, hook, mcp, crypto, proto, apps and scripts trees. `MN` differs from `M` only in apps, cli and relay.
  - The whole crate tree table; `gb_call_bound.rs` is the same blob (`161bd4460f…`) at all five heads.
- **`BACKLOG.md`:**
  - Sizes and line counts: `D` 428 997 / 2 279; `H0` 441 684; `M` 431 842 / 2 288; `X` 444 529; `H` 446 245 / 2 322; `MN` 462 494 / 2 446.
  - Prefixes: `D` of `H0`; `M` of `X`, `H` and `MN`; `X` of `H`.
  - `H` holds 14 403 B and 34 lines after `M`.
  - Merged (`MN` first): 476 897 B, 2 480 lines, blob `8b7b25a3…`.
  - 0 marker lines in all six files.
  - Flipped-byte control: not a prefix.
- **Merged tree** `099c7ff88dd33cb1fa4b0a0819df0ed8bc417b1b`, by my own Python builder (route: `H` + `M..MN`'s 30 paths, with the merged `BACKLOG.md`). Controls: the same builder gives `H` → `224ed38b…` and `MN` → `b1b36a1c…`, each equal to `rev-parse`.
- **Anchors (Python `str.count`):** each counts 1 at `H` unless shown otherwise:
  - the Y-F 12-line block; the 3-line guard and its first line; `.find(…)`;
  - the X-7 and X-8 line (also 1 at `H0`);
  - X-1's insertion anchor `let (kind, mut t) = unknown_shell(…)` (also 1 at `H0`); `H0`'s `:508` `}` counts 4;
  - `H0`'s Y-F line counts 1 at `H0` and 0 at `H`;
  - `fn glob_credential_name(` counts 2;
  - `gb_call_bound.rs:221`'s assert line counts 1; the phrase "nothing handed out" counts 5;
  - in `t30`: `"{src,lib}/.env"` 0, `".env/."` 0, `".env/.."` 0, `"/src/main.rs"` 0, `default` 0 (controls `".env/",` 1, `"a/../.env",` 1, `state_with(` 2); `[&str; 15]` 1; `[..13]` 1.
- **Line numbers at `H`:** `t30:204-205` (`red_card_no_reason`), `:208` (the moved strict assert), `:422` (`!is_allow`), `:837-841` (the class branch), `:843` (`assert!(ok`), `:851` (the excluded loop), `:868` (the targets check), `:805` (`OTHER_GLOBS`); `action.rs:503-508`; `engine.rs:1544`; `glob.rs:345-369`; `patterns.rs:169-177`; `bypass.rs:98-100`; the daemon's `Cargo.toml:23-30`.
- **First-check evidence sha256:** `qkt_probe_v3.rs` `e552b32e…`; `qkt_probe.rs` `3bc186f0…`; `kt_diff.rs` `4a9567f0…0df`; `p1.tsv` 21 747 787 B. `c1_unsplit_p0.tsv` and `c1_unsplit_p1.tsv`: 3 640 lines each. `x1`, `x7` and `x8.diff` read.
- **Every keyed path:** checked with `ls -d`. All exist, except the four outputs the check will make and the two issued file names, which are absent.
- **Every [V:n], [A2:n], [A3:n] and [S:n] citation** in the AFTER-BLIND checked against its line.

**Not recomputed (the drafter's; marked so in the FINALs or unchanged):**
- anything that needs a build or run: every expected red and survivor; that the probe and harness compile at `X` and `H`; that (F1) is equal everywhere; the trial merge itself; the merged tree's suites; the cause of `gb_c`;
- the lane's `<lsw2>` logs (`c_M_test.log`, `c_head_test.log`), which I did not open;
- the 18 protected sha256 lines at `H`;
- the second readers' findings on `<a2>` and `<a3>`;
- what `00afbf1e` brought;
- the drafter's time estimate.

## Your ruling 4: the `cmp -n` question
**Confirmed for this machine, but not by its manual page.**
- `man cmp` first opens OpenSSL's `cmp` page. The system page, `/usr/share/man/man1/cmp.1`, says only:
  - "-n num, --bytes=num: Only compare up to num bytes";
  - that a file identical to the first part of the other gets an `EOF` message on the shorter file.
  It does not say what `-n` does when the lengths differ.
- My two-file control in `kt2/work/cmpn/`, with `/usr/bin/cmp`:
  - a 6-byte file `abcdef` against a 9-byte file `abcdefXYZ`: `-n 6`, `-n 5` and `-n 9`, in either order, each printed `cmp: EOF on <the 6-byte file>`, exit 1;
  - two equal 6-byte files with `-n 6`: silent, exit 0;
  - `-n 6` against `abcdeQXYZ`: "differ: char 6".
- So `cmp -n` reports `EOF` whenever the lengths differ, even when the limit ends inside both files.
- The fix order's `cmp -n 431842` proof (`<a2>:26`) could never print nothing here. That is a finding against the coordinator, not the lane.
- The FINALs word it this way: the brief's section 7 rule and AFTER-BLIND §6 point 6 (a).

## Disputed ruling
Your ruling 3 only (FOR FRIDAY'S RULING item 9): the FINAL is written to the ruling as far as it can hold, and marked [SR-DISPUTED]. Every other ruling is applied as given.
