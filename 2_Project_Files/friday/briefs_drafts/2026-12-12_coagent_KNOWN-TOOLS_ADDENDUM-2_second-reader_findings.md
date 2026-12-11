KT second reader findings: KNOWN-TOOLS ADDENDUM-2 fix order (main taken in, fix round after the NO GO), 2026-12-12.
Read at H = 75805f2e…, M = fc59c31c…, D = 82617aee… with git read verbs only (show, diff, rev-list, merge-base, ls-tree, rev-parse, grep). Blobs written to `kt/sr/`. Python (`-B -I`) over those copies: anchor counts (`str.count`), BACKLOG byte checks, an independent merged-tree rebuild, a model of `split_pattern` plus the credential match for the hand walk. Built nothing. Ran no cargo or test. Clock: none quoted.
Verdict: SEND WITH THESE CHANGES (all applied in `KT_fix_order_FINAL.md`, 144 lines; candidate 134). 19 changes: 3 HIGH, 7 MEDIUM, 8 LOW, and 1 ruling applied (O-3). Four additions need the coordinator's confirmation (listed below).

## HIGH
H1. Item 2, the fallback's guard (candidate line 34, plus 41-44 and 47). The fault: `Err(_) if glob.contains(['\\','[',']','{','}']) => return None` tests the WHOLE glob. So `{src,lib}/.env`, `[s]rc/.env` and `x\y/.env` get no target, although their last part is plain `.env`. At the head and after the fix the answers are the same: `Allow(PostSessionRead)` after the link closes, T0 with `.env` excluded, and allow in the owner's ALLOW. But `docs/POLICY.md:157`, §10 rule 5 `:727-729` (both "NOT edited: they hold") and the new BACKLOG still-open list say more. The still-open list says only globs "whose last part spells a credential name with a bracket set, a {…} list or a backslash" stay open. That is the N5 shape again, on a spelling the re-check can try. It also breaks R-A's "the still-open list names exactly what stays open".
   What I changed [second reader's; it overrides the detail of the O-2 ruling]: the guard now tests only the chosen last part. The new code is under item 2. It covers `{src,lib}/.env` and `x\y/.env` (each → `.env`). It still gives no target for `[.]env`, `.e[n]v`, `{.env,x}`, `.env{,.local}` and `a\.env`. The candidate's still-open list is now exact; `.env{,.local}` is added to it as an example. The comment at `:372`, "never outside the root", still holds: the part has no `/`, no backslash and is never `..`. Departure (8) became (11) and was reworded. The doc lines were rewritten (114/112/64 cols). The BACKLOG line now says `{src,lib}/.env` "measured once, not pinned by a test". The probe corpus gained `{src,lib}/.env`. Its 5 still-open globs now include `.env{,.local}`. The hand walk below shows the effect.
   If the coordinator keeps the ruled whole-glob guard instead, three edits are needed. The still-open list must add "a glob holding a bracket, brace or backslash in ANY part (`{src,lib}/.env`, `x\y/.env`)". `POLICY.md:157` and `:727-729` must be narrowed to "a glob whose parts hold no bracket, brace or backslash". Those edits narrow words, which R-A forbids for F-1.
H2. (p2) and R0 (candidate lines 87, 92-93). The fault: each red row ran the WHOLE `t30` binary and R0 required "failing set exactly that row's test". Under `red_own_peer_read_below_t3` the two names are T2 with no mark (READ `action.rs:503-525`). So (d) (a wide grant, no view) and (f) (ClosedTainted, which asserts the T3 card) should fail too [REASONED]. That makes R1 fire and gives a false `STOP Q8`. The check's own runs used the row's filter (`--test t30_own_inbox_tools -- a_command_field…`, V:176), and so does `red-controls.sh:114-120` (READ). What I changed: each (p2) row runs exactly as the script does, with its filter. A sentence says why, and the order notes that a row that does not compile is Q7.
H3. Departures that had no number (shape f). (1) O-4: the load-slot rule replaces brief section 7's `heavy_runs.sh` counter, so it is now departure (9), with the rule written out under Closing. The candidate still said "the counter first". (2) O-6 and the closed work list: brief section 4 is a CLOSED list ("anything else is a STOP"). Items 1-6 add to it, and item 4 moves comment lines that A3's "and only those" forbids. This is now (8). (3) Item 5 changes words that brief A5 dictated for the §3 row and §11. With O-3 applied it changes §11 too. This is now (7), which replaces the old "§11 not edited". (4) Final (d)'s "83 → 86, + 1 with B5" against 88 rows: added to (6). (5) The red script's "at most twice" is counted afresh: now (10). With O-3 applied, the old departure (7) and the "Not edited: §11" lines were removed.

## MEDIUM
M1. The must-fire control "one new-spelling row replaced by `Allow{PostSessionRead}` (must be LOOSER)" (line 49). A row that was already `Allow(PostSessionRead)` at X (ClosedTainted, none, no view) gives EQUAL, not LOOSER. The control then "does not fire", and P4 would make the seat "correct" a sound comparer. What I changed: the row is now named exactly: `/.env`, Open, none, Console, no view (T0 Ask at X per V:163).
M2. (p1) (line 86) had no `--nocapture`. libtest captures `eprintln!` from passing tests, so the `REACH T30-I:` line would never print. What I changed: added the flag, and gave the expected figure as reasoned (456 at H → 876).
M3. 1d (line 24). The control "the same over your scratch copy of the conflicted file before the rewrite prints 3" referred to a copy that no step made, and the rewrite overwrites the file. The `M:BACKLOG.md` and `H:BACKLOG.md` scratch copies had no command either. What I changed: added an ordered first step (copy, two `git show` into `<kt2>/merge/`, marker count 3). I also defined `<kt2>`, a new scratch folder, listed before use.
M4. O-5, the probe's fixture (line 49). "the fixture's default" does not exist: `fx.state()` is `state_with(vec![])`, the empty list (READ `tests/common/mod.rs:88-102`). The default list is `coagent_policy::patterns::default_exclusions()` (READ `src/patterns.rs:366`; used as `patterns::default_exclusions()` in `owner_common/mod.rs:353`). Also: `mode_fixture` is in `bypass_common/mod.rs:22`; `every_view` is private to t30; the probe's path in the tree and its run command were not given. What I corrected: named all of these. `refused_as` (`bypass_common:75`), `owner_refused_as` (`owner_common:118`) and `RefusedClass::Credential` (`bypass.rs:58`, first in `ALL`) are confirmed.
M5. Gaps in the outcome table (shape c). These results had no sentence: item 4's proof failing; item 5's t12/t25 red for a cause other than a pin; Closing (b)'s red test, which pointed at R2 (R2 is t30-only); Closing (d)'s row count ≠ 88 (the drafter flagged it); Closing (e), which had no outcome at all; Closing (c)'s port or clock tests, where one flaky test gives a false Q9. Each now has one sentence. The tables are below.
M6. "rustfmt's layout accepted" (lines 30, 53) gave no command. `cargo fmt --all` would also format main's merged files: a Scope breach if they are not fmt-clean. What I changed: `cargo fmt -p coagent-policy`.
M7. Item 5 §3a anchor (line 61). "after `session with the link open` [count 1]": by `str.count` that one-line string occurs 2 times (`:267`, `:870`); only the two-line form counts 1. What I changed: the three replaced lines are named by their own beginnings (1 each, `:267`, `:268`, `:269`).

## LOW
L1. strict_on_command's first panic: candidate ":425 at H" (the condition line). The check reported `t30:424`, the `assert!(` line, which is where a multi-line `assert!` reports. Now ":424-427, the panic names its first line".
L2. The red twin's span: `:736-740` (the doc line is 736), not 737-740.
L3. "Everything else passed" is a coordinator-voice "passed". Now "The verdict found nothing else blocking".
L4. Item 5's BACKLOG notes are at `:2280/:2282` at H and `:2289/:2291` at X (M's 9 lines come first; by program). Both are now given.
L5. Indentation of the code blocks in items 2 and 6 (c) is stated, so the markdown's own indent is not copied.
L6. 1a also checks the branch name and says "Every one as named: go on to 1b". The "a git command that fails otherwise" sentence moved to item 1's head, because it governs 1a-1e and not only 1e.
L7. The merge figures were independently recomputed. They are tagged that way and kept as REASONED (no merge was run).
L8. Not changed, and noted for the coordinator. (a) On Windows, `Path::join("C:x.pem")` replaces the root. This predates the round, at H, through the Ok branch. So the `:372` "never outside it" comment is unverified on Windows. (b) A last part that holds a brace or bracket and literally matches a credential pattern (`.env{,.local}`, `.env[0-9]`) gets no target. §10 rule 5 `:729` says "a `{…}` list, a bracket spelling … is read as before", which covers this only loosely. This too predates the round.

## Ruling applied
C1. O-3: `docs/POLICY.md` §11 `:869-870` makes the same claim. My read at H: ":869 '- This product's own `inbox_read` and `wait` (…): in both mode views' / :870 'the two calls are allowed for a bound session with the link open (`t30`, rows (b)); with no mode they ask every'". So it is added to item 5. `:869` is unchanged. `:870-873` are re-wrapped to five lines (115/112/113/105/86 ≤ 116). t25's pinned "a tool the gate has not been taught" stays on one line (it is in 5 places). No line starts with "| `". By program, 299 literals of 12 or more characters in t25 and t12 were checked: none falls in the edited lines except that one pin (control: 222 literal hits in the file).

## (a) The hand walk (a Python model of `split_pattern` at H plus the Anywhere credential match; REASONED, not the Rust)
Anywhere credential patterns at H (`patterns.rs:169-177`): `.env*`, `id_rsa*`, `id_ed25519*`, `id_ecdsa*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `.npmrc`.
| glob | head | candidate rule | FINAL rule | raise-only vs head? |
|---|---|---|---|---|
| `/.env` `./.env` `../.env` `a/../.env` `a//.env` `.env/` `/x/.env` | none | `.env` | `.env` | yes: a target added |
| `//` `/` `.` `..` `a/..` `""` | none | none | none | equal |
| `.env/..` `.env/.` `*/.env/` | none | `.env` | `.env` | yes (over-strict for `.env/..`, never looser) |
| `**/.env` | `.env` | `.env` | `.env` | equal (Ok branch) |
| `{.env,x}` `[.]env` `a\.env` `.e[n]v` `.env{,.local}` | none | none | none | equal |
| `{src,lib}/.env` `x\y/.env` | none | **none** | `.env` | yes (H1) |
| `/.ENV` | none | `.ENV` | `.ENV` | yes (case folded) |
| `/.env\0x` (NUL) | none | `.env\0x` | `.env\0x` | yes; the same name the Ok branch already gives `.env\0x` at H |
| `a\n/.env` (newline) | `.env` | `.env` | `.env` | equal (splittable at H) |
| `x**/.env`, 40 parts then `/.env` | none | `.env` | `.env` | yes |
| `a/x**.pem` | none | `x**.pem` | `x**.pem` | yes (a literal target, as `*.pem` at H) |
| `/src/main.rs`, `./x` | none | none | none | equal: non-credential, old answer kept |
Panic or unbounded loop: none. `rsplit` and `find` are linear, there is no indexing, and `component_match` is the H function. Looser: none by construction, because the change only adds a `Read` target below the root. The verdict's C1 corpus at H showed 0 looser for that same target kind (V:49). A NON-credential glob the splitter refuses keeps its old answer: no credential match means `None`, the same as H. Result: every listed glob gets a target only where its last part (FINAL rule) is credential-named, and never a looser answer. The candidate's rule left `{src,lib}/.env` open (H1).

## (b) The next action (REASONED, not run)
Grep's targets are `SearchRoot(root)` plus this `Read(norm(root.join(name)))` (READ `action.rs:362-381`). `root` is `path` or cwd, never the glob. For each of the seven spellings `name` = `.env`, so the target is byte-identical to the one `.env` gets. The credential list then gives T3 `CredentialPath`. `**/.env*` matches it, so `Deny Excluded`. In the modes the refused class is `Credential`, first in precedence (`bypass.rs:53-111`). So the three answers follow for all seven: closed → asked T3; excluded → denied; owner ALLOW → refused as `Credential`. They are the answers t30 (i)'s `.env` row already passes at H (the suite was 316/0/0 per the verdict).

## (c) Outcome tables for the rules I added or changed
1a: main≠M → STOP Q6 | any of origin/HEAD/branch/porcelain wrong → STOP Q6 | all as named → 1b. 1c: U = {BACKLOG.md} → 1d | U other → STOP Q6 | no conflict, commit made → 1e | a git failure not named → item head's STOP Q6. 1d: control ≠3 or any proof differs → STOP Q6 | all as named → add, commit. 1e: as the candidate.
(p2): red at the named statement, failing set = the filtered test → R0 | green, or another statement → R1 Q8 | no compile → R1 Q7. Disjoint.
P-rules (1 710 rows): P4 → P3 → P1 → P2 → P0, as the candidate; the counts are updated. A COVERED row is EQUAL/STRICTER/SAME-RANK → P0 (raise-only, not effect).
Item 4: the diff is exactly two lines moved → go on | anything else → STOP Q7.
Item 5: both green → commit | pin broken → Q4 | other red → Q9.
Closing (b): list equal and failed 0 → go on | name added or removed → Q7 | a red that is not z_timing → Q9 | z_timing red then green → go on | z_timing red twice → Q9.
Closing (c) [second reader's]: none differs → go on | red at both → Note, go on | differs, port/socket/clock test, green alone → go on | differs otherwise, or red again → Q9.
Closing (d): count ≠88 → Q7 (checked first) | decide_slow MISSING then red → go on | MISSING twice → Q8 | other MISSING → Q8 | NOT GREEN → Q9 | all OK → go on.
Closing (e) [second reader's for fmt outside the 5 paths]: clean → go on | clippy unclean → Q9 | fmt on your path → Q9 | fmt outside only, same at M → Note | fmt outside only, not at M → Q9.
Load slot: <8 twice → start | ≥8 → wait 5 min, re-read.

## (d) The merge-in
I recomputed by read verbs, and every figure matches the drafter's. D..M = 8, D..H = 5, H..M = 8. `diff --name-status D M`: 11 paths (3 added: `ph_noise_peer.rs`, `ph_pake.rs`, `scripts/red-controls-pair.sh` 100755). D H: 13. Both sides changed only `BACKLOG.md`. Sizes D/H/M = 428 997 / 441 684 / 431 842. D is a prefix of both; all three end in a newline. Added lines: H 32, M 9. Conflict-marker lines in D/H/M/resolved: 0. Resolved blob `b7976183…`, 444 529 B, 2 320 lines. Merged tree, rebuilt in my own Python: `88c567a3…` (controls: H `db8f592b…`, M `73cbfea1…`, each equal to `rev-parse`). Main's side: `scripts/red-controls-pair.sh` and the crypto tests run `-p coagent-crypto` only (READ :41-77), which no proof in this order runs. The daemon suite builds main's crypto and proto on both sides (M and the new head), so it compares like with like. `cargo fmt --all --check` does read main's files (M6, Closing (e)). The steps follow the WIZARD ADDENDUM-3 PART A model (A1 → 1a, A2 → 1b/1c, A3 → 1d, A4 → 1e). PART A's A5 suite and A6 push-after-merge are not copied: the policy suite runs in Closing, and the push is at Final. Acceptable.

## (e) Anchors (Python `str.count` over blobs at H)
All candidate anchors are 1 where 1 is named, except the §3a one-line form (2; M7). The rest, re-counted: `action.rs` :728, :722-723, :724-725, :742, the name 3 (1 call at :373), `glob_root` 2; t30 :780, :786, :834, :824, :173, :207-210, `:389`/`:406` (2), :432, :206, :425, :826; the new spellings 0 each (control `".ENV"` 1); 9 `#[test]`; POLICY :165 1; known.rs `    /// session.\n` 1; BACKLOG :2310 1. New anchors I wrote: `session with the link open. Whether` 1 (:267), `built later (BACKLOG).` 1, `our prefix is strict` 1, the §11 :870 line 1. X BACKLOG :2289 and :2291, by program.

## (f) Departures
See H3. Departures (1)-(6) as the candidate, with (6) extended. (7) was rewritten, (8)-(10) are new, and (11) is the old (8).

## (g) Scope
5 paths, each needed: item 2 and item 4 → action.rs; 2, 3, 6 → t30; 5 → POLICY.md, known.rs; 2 and 5 → BACKLOG. Nothing is missing or extra. O-3 stays inside POLICY.md.

## (h) F-5 after the move (REASONED from t30 at H and V:110-112, V:174-176)
- below_t3: the kind (:172) and the target asserts pass under the feature, because only the mark and the choke point change (r1 reached :206). The moved strict assert now comes after the every_mode loop. First panic: :206 at H (:205 at the new head), "T30-A: … not the red card: …". It goes red on the decision.
- strict_on_command: the kind asserts (:388, :405) pass. With :389 and :406 gone, the zshrc loop passes (hard deny comes before the modes: r2 reached :406), and the plain npm T3 passes (r3 reached :424). First panic: the `assert!(!is_allow(&d), …)` at :424 at H. The new strict loop comes later, never reached.
- glob: the first glob `.env*`, Open, Console, no view → T0 → the panic at :826 with `.env*` in it. Neither the inserted spellings nor item 3 come before it.
Each row is therefore red on its own decision line [REASONED].

## (i) Words
No coordinator "passes/red/compiles" remains (L3). No clock time is quoted. SENT-TIME is kept. No person name, account or home path appears. The workspace paths are the brief's own form (not committed). The new BACKLOG and doc words contain no never/every/only/always.

## (j) FOR THE CHECK BRIEF
The section names the verdict's P/ C1 rows, its unsplit corpus, the comparer finding (F-2) and C-7. I added `{src,lib}/.env`, `.env{,.local}` and `/src/main.rs`; the second mutant is now "drops the last-part guard"; item 5 is checked in all four places.

## Additions awaiting the coordinator's confirmation (marked "[second reader's: …]" in the FINAL)
1. The last-part guard (H1, departure (11)). Its follow-ons: the doc lines, the BACKLOG sentence on `{src,lib}/.env`, and the still-open example `.env{,.local}`.
2. Probe corpus 16 → 19 globs (adds `{src,lib}/.env`, `.env{,.local}`, `/src/main.rs`); 1 440 → 1 710 rows.
3. Closing (c): one alone re-run for a differing port, socket or clock daemon test.
4. Closing (e): the fmt-outside-your-paths rule (compare with M).

## Findings against the coordinator
- K-1. The O-2 ruling ("as drafted": spelling refusals excluded by a whole-glob guard) cannot meet R-A's "still-open list names exactly what stays open" unless the list grows to name globs that are not the ruling's. H1 gives the choice.
- K-2. R-A fixes t30 (i)'s additions at exactly seven. If H1 is confirmed, `{src,lib}/.env` is held only by the scratch probe, not by a test; adding it to t30 would be a departure from R-A, which is the coordinator's call.
- K-3. The drafter's D-1 to D-4 stand (not re-checked beyond D-1's :2310, which is confirmed).

## NOT READ / NOT ESTABLISHED
- NOT READ: `engine.rs` (beyond what the verdict and the `bypass.rs` doc say about class precedence); `PosixNormaliser`'s handling of NUL, backslash or `*` in a joined name; t30 (b), (d)-(h) bodies; the RELAY-NOTES model beyond the two files; WIZARD ADDENDUM-3 past :70; `gate_known_tools_tests/`; the lane STATUS beyond its headings and :90, :130.
- NOT ESTABLISHED: everything compiled or run. In particular: that the FINAL's Rust compiles (`str::contains([char; 5])` is the form `split_pattern` already uses with 4); that git conflicts exactly as 1c says and makes tree `88c567a3…` (rerere or merge config could differ); that (d) and (f) fail under `below_t3` (H2's reason, but the repair holds either way); the (p1) REACH figure; that main's merged files are fmt-clean; that every COVERED probe row comes out STRICTER rather than SAME-RANK; daemon flake behaviour.
