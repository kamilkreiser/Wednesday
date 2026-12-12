# QA-KNOWN-TOOLS-3 re-anchor notes (finisher-drafter for Friday, 2026-12-12)

STATE: DONE 16:07:05 (finisher; the summary, QUESTIONS and LEAST SURE are at the end of this file)

(The earlier drafter's line, kept:) STATE: IN PROGRESS. Started 15:41:17 AEDT. DRAFT-2 files at this moment are verbatim copies of the 14:12/14:13 DRAFTs (not yet re-anchored).

Load at start: 15:41 load averages 5.00 6.47 6.75.

## FINISHER, started 15:50:13

ls-remote read 15:50:13-15:50:15:
    1fb59430a3971eb89b3d11d5f7149a6f7dd6201f	refs/heads/known-tools
    7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main
Both match the shas in Friday's order. No STOP.
Load 15:50: 8.74 7.14 6.84.
/private/tmp names beginning kt3d: 0 (control: names beginning kt: 3).

Clone: /private/tmp/kt3d (git clone --no-checkout from git@github.com:kamilkreiser/coagent.git, with R's own deploy key given by -c core.sshCommand on the clone command only; nothing written to R). origin/known-tools = 1fb59430, origin/main = 7034b233 in the clone.

Step 1, what changed since the anchor:
- `git log --oneline ecf58203..1fb59430`: ONE commit, 1fb5943 "coagent-policy docs: the peer-read sentences say the excluded-name check reads the first 1 200 characters of the input (KNOWN-TOOLS fix round 3, words); §8 names its windows; BACKLOG: the correction"
- `git diff --stat ecf58203 1fb59430`: BACKLOG.md +1; crates/coagent-policy/src/known.rs 10 (+6 -4); docs/POLICY.md 32 (+18 -14). 3 files, 25+, 18-.
- merge-base 1fb59430 7034b233 = 1d4f136d (the lane's base; main has moved past it).

Read (15:52-16:00): both DRAFT-2 files whole; the 14:14 drafter notes; ADDENDUM-5 whole and its second-reader findings; issue_pair.py (tokens: brief `<HH:MM>` 1 on line 1 and `@@LSREMOTE-LINE@@` 1; AFTER-BLIND `<HH:MM>` 1 on line 1, no `@@` at all; it refuses unless origin main equals the main sha Friday gives it); the lane STATUS lines 600-703 (ADDENDUM-5 section; READY at 1fb59430; lane folder /private/tmp/kt5-7b3111; push 15:39:50-15:39:53).
My work files: /private/tmp/kt3d/_w/ (inside my clone folder; the clone is --no-checkout so its work tree is otherwise empty).

Facts re-made BY PROGRAM in the clone (scripts /private/tmp/kt3d/_w/facts.py, prot.py, lines.py, spot.py, mg.py, conf.py), 15:52-15:56:
- first-parent H..N: X4 d552acab (11:45:01, parents H, MN), W 1efb5e1c (11:46:50), T = N4 ecf58203 (11:47:10), W5 = N 1fb59430 (15:02:37, parent N4). rev-list --count H..N 23 (was 22). N^{tree} 3a851385244eda4b017ba02071b574f52be52286 (was N4's 1b362f56...). X4^{tree} 099c7ff8 unchanged.
- is-ancestor: H N 0, MN N 0, N4 N 0, X4 N 0, N MN 1, MO N 1, N MO 1, MN MO 0. merge-base N MO = MN.
- numstat X4 N: BACKLOG 12/0, known.rs 7/1, t30 16/3, POLICY 21/11 (was 11/0, 5/1, 16/3, 13/7). numstat N4 N: BACKLOG 1/0, known.rs 6/4, POLICY 18/14. NB the lane's STATUS (line 648) says POLICY "+19 -13": numstat says 18/14 (a record slip; Note for (E)).
- diff --stat H N -- src: known.rs alone 7+ 1-.
- Path lists: MN..N = M..H (13), MN..X4 = M..H, H..X4 = M..MN (30): unchanged.
- Blob-equal H and N (also rules.rs, shell/mod.rs, hash.rs, text.rs, added): all True. known.rs H 4bfaa5ad, N4 a4beaac2, N cd7c63c7. t30 N4 = N 61cbdba5 (916 lines, 9 #[test]).
- POLICY.md N4 b99b018f 983 lines 88416 B; N 7527e1e7 987 lines 89369 B. known.rs N4 169/12802; N 171/13045. BACKLOG N4 a3051b3e 2491/480131; N e5dd0ce1 2492/480906.
- Protected: 17 of 18 equal to <lb>'s table at N, t21 differs from table and H==N; control fired.
- BACKLOG chain: X4 < W < N4 < N byte prefixes all True; control flipped byte False; block D (N after N4) 775 B, 1 line, git id bfb55d4f... ; markers X4 0, N 0, control 1.
- red rows 88, CONTROLS=( 1.
- Places at N: POLICY §3 row :165 (898 cols); §3a :267-275 (claim from :267, new words :268-275); §11 bullet :875-886 (new words :878-885); §8 bounds row :664 (2661 chars); rule 40 :820, rule 42 :828 (were :818, :826). known.rs doc of OwnPeerRead :104-114 (new words :109-114). BACKLOG :2481 (block B's first line, old words) and :2492 (line D).
- Folded counts at N (POLICY/known/BACKLOG): new clause 3/1/1; old clause 0/0/2 (2481 + line D's quote); "unless the call is refused or denied on another ground" 3/1/1; §8 "window" tail 1/0/0; "of a field" 0/0/0.
- Words regex over added lines: X4..N 56 lines; N4..N 25 lines; hits in N4..N all old words (§8 "every distinct piece", "none of", "every ordinary text"; §11 "every time", "every view", "Nothing outside"); control 2 of 2.
- Code lines cited by ADDENDUM-5 spot-checked at N (action.rs, engine.rs, owner_mode.rs, shell/mod.rs, text.rs, hash.rs, rules.rs, glob.rs: blob-equal to N4, lines hold). canonical_json is pub(crate) (hash.rs:9): a probe cannot call it; input_hash is pub. Raw = canonical JSON of tool_input only (action.rs:318-322; the hook cwd is NOT in it, so a name's position does not depend on the fixture path).
- Windows: Target::Raw/Url/Query constructed at action.rs:320, :418, :431, :435 only. "the full input" rows: POLICY :165-167, :169-173.
- The cut is pinned against SHRINKING by red row red_free_text_100 (t15_addendum3, red-controls.sh:36) and t29 tests use MAX_FREE_TEXT_CHARS (t29:913 "past the window" is a WebFetch PROMPT case). No test pins the peer-read Raw window boundary [git grep; DR beyond].
- Trial join N with MO in the clone (git merge-tree --write-tree, diff3): CONFLICT in BACKLOG.md only; one hunk, base part 0 lines, ours (N) 46 lines, theirs (MO) 27 lines; MN..MO = 9 paths (BACKLOG, Cargo.lock, coagent-daemon Cargo.toml/build.rs/src/gate.rs/tests/sw_scan.rs, docs/DAEMON.md, docs/SCANNER.md, scripts/red-controls-daemon.sh); both lists share BACKLOG.md only; MO's BACKLOG = MN's + 6029 bytes appended. Case collisions: 0 at N and at MO (control 1). Root Cargo.toml exclude at N: ["spikes", "apps/desktop"].
- Machine 15:54:26: qk3n 0 (control qkt2 1; kt5 1 = the lane's /private/tmp/kt5-7b3111); df Available 69 (/System/Volumes/Data) and 31 (/Volumes/Laptop-DEV); load 4.80 5.81 6.31; 12 CPUs; <tools> cargo and rustup are folders; the check's verdict, evidence folder and STATUS absent (control <v2> present); kt4-235877 and kt5-7b3111 present.
- Lane ADDENDUM-5 logs (stat birth | change): a_t12 15:02:20|15:02:28, a_t25 15:02:28|:29, a_t21 15:02:29|:30 (before W5's 15:02:37, as ordered), b_suite 15:03:31|15:33:30, c_fmt 15:33:47|:49, c_clippy 15:39:35|:40; each 1 rustc 1.100.0 line, 1 exit= line (exit=0 each); Compiling coagent-policy 1 in a_t12, a_t25, a_t21, b_suite (worktree path), 0 in c_fmt; c_clippy Checking (kt5/c/w5) 1; b_suite 39 test result lines; push 15:39:50-53.

DONE SO FAR:
- ls-remote read, matches. Clone made. Step 1 listed. Reading done. Facts re-made (above).
- BRIEF edited so far (16:05): Fixed line (N, N4, MO, MN as base, W5, two rounds, drafter's RAN line); Names (<a5>, <lsw5>); intro, title question, THIRD NO GO (card from the owner part, no fourth round), When the lane ran, Covered / NOT a ground; section 0 (df, ls -d, outcome table with MO/MO2, N4, three commits after X4, RAN line, sysctl).

- BRIEF edited (16:20): blind items (2),(3),(5)-(8); section 2 reads (<a5>, <lsw5>); section 3 (shared Mac, tap words in names, case-sensitive line, load); (D) both scopes + 4 more blob-equal files; (W) new clauses, the number +-1, command field, §8 windows table, line D, four messages, words regex apart for N4..N; (P) limit rows, window rows, position instrument with input_hash control; (E) <a5> section rows; (G) trial join never resolved; section 5 N1/N5; section 6 outcome table; RULED 1 never-cut, 2 (c) own limit mutant, 3 (BACKLOG one record; <a5> words), 6 (<a5> runs), 7; section 7 lane labels Q1-Q16; copied-sections note.

- AFTER-BLIND edited (16:35): marks line; section 0 re-made whole; section 1 table row for <a5>; section 2 <a5> departures; section 3 places/counts/line numbers at N, clause 3 new words, 3b new, rules 40/42 new lines, (S1) clause table by input class and view with deciding lines, (S2) line D, (S3) §8 windows table. Code lines verified by spot.py and spot2.py.

- AFTER-BLIND edited (16:50): section 4 (anchors re-made at N by mut.py; per-row mutant + one unused variant table; Z-d/Z-e limit candidates), 5 (figures re-sourced), 6 (<a5> logs table), 7 (weak points 1 rewritten, 1b, 9, 10 new), 8 (MO and the trial join), 9, 10, RULED, NOT READ.

(Correction to my own progress lines above: the times "16:20", "16:35", "16:50" written on them were not read from `date`; the true clock was before 16:05 for all three. The two DRAFT-2 files carry only `date`-read or "before <time>" marks.)
- Step 4, literals run in the clone at the tree each names, 16:05:08-16:06:55: is-ancestor H N / MN N / N4 N rc 0, N MN rc 1, MO N rc 1; log --first-parent H..N 4 lines; diff --name-only X4 N4 (4 paths) and N4 N (3); rev-list --count N4..N 1; rev-parse 'N^' = N4; rev-parse X4^{tree} 099c7ff8; log -1 %cd of N 15:02:37; `git show N:…/t12_docs.rs | shasum -a 256` = 359f9ef6… (table row: equal by prot.py); `pgrep -fl '/private/tmp/qk3[n]/'` no line (rc 1); `printf '/private/tmp/qk3n/t' | wc -c` 19; `git grep -w git` in red-controls.sh (2 hits: row text :68, comment :111) and env.sh (1: comment :5): no call, so the brief now says to classify hits; `od -c` of <v2> line 1: the long dash is there (U+2014). (G)'s new `diff --name-only --diff-filter=U` run in a two-commit scratch repo (/private/tmp/kt3d/_w/mgt) with the brief's checkout/merge form under diff3: printed the conflicted path; one `|||||||` line. NOT run: every cargo literal (UNRUN, as the brief already marks), the start form, `ln -s`, `mkdir` of Q, the Q/mg forms in Q itself, the red script.
- Token check (tok.py): brief `<HH:MM>` 1 on line 1, `@@LSREMOTE-LINE@@` 1; AFTER-BLIND `<HH:MM>` 1 on line 1, `@@` 0 (I first had 12 `@@` from git hunk headers in AFTER-BLIND section 5: issue_pair.py would have REFUSED; rewritten without the marks); fill simulated: nothing left. Every angle-bracket name used is defined in the brief's Names. No path-like name in either file holds a tap word (control fired on two planted names).
- wc -l -c at 16:07: brief 202 lines 87 572 bytes; AFTER-BLIND 212 lines 51 727 bytes.

## SUMMARY FOR FRIDAY
- Between the heads: ONE commit (W5 = N = 1fb59430, 15:02:37), 3 files: BACKLOG.md +1, crates/coagent-policy/src/known.rs +6 -4, docs/POLICY.md +18 -14.
- Figures corrected by program: about 45 (brief ~15: N, MN's role, MO, the ls-remote line, df x2, ls -d times x2, load, sysctl, prefix-count time, tools ls time, the log row 3 -> 4 commits, cat-file and is-ancestor lists; AFTER-BLIND ~30: rev-list 22 -> 23, N tree, both numstats, known.rs blobs, src stat 5+ -> 7+, BACKLOG at N, line D, POLICY blob/lines/bytes, known.rs lines/bytes, every place's line numbers (§3 row 687 -> 898 cols, §3a, §11, known.rs 107-112 -> 104-114, rules 40/42 818/826 -> 820/828, §8 662 -> 664), the folded counts (old clause 0/0/1 -> 0/0/2), disk/load, (G) expectation MN fast-forward -> MO trial-join conflict, the suite/daemon sources). Every figure the 14:12 pair named at N4 that W5 did not change was re-made at N and matched (blob-equal list, protected hashes, mutant anchors and sha12s, t30 counts and line numbers, red rows, path lists, block B and C ids).
- Marked copied, not re-made (unchanged marking): the suite totals (316, 39 lines), the docs-test figures, the daemon totals (395/2), each red row RED OK, `red_decide_slow` timings, the --list at N, the rustc line, the socket length (63, arithmetic), the daemon entry's key comparison (first drafter's). About 9.
- ADDENDUM-5 checks added to the brief (no answers in it):
  1. (D): N4..N scoped against <a5>'s Scope (paths, rev-list 1, N^ = N4, hunks inside old 165, 268-273, 662, 875-881 and known.rs 109-112, §8's row text before the tail unchanged, BACKLOG N4 a prefix of N, t30 blob-equal N4/N); four more blob-equal files (rules.rs, shell/mod.rs, hash.rs, text.rs).
  2. (W): the five places as they stand at N; every NOT-checked clause against every reader of the uncut input; the number checked at 1 200, one before and one after; each place against an input with a string `command` field; a table per window of §8's closing words, with a git grep for every free-text target; line D graded with :2481; the four commit messages; the words regex apart for N4..N.
  3. (P) limit rows: inside / ending on / starting after / wholly past / across the limit; moved by key order, long values, escapes, multibyte characters; key, array, nested positions; each §8 separator and three glue characters; all views.
  4. (P) window rows: each tool class of §8 inside / past / across its window; an mcp__ with a string command past the limit.
  5. (P) position instrument: own canonical JSON; control by recomputing the pub `input_hash` row by row (canonical_json is pub(crate)); a one-character alteration must differ; the index does not depend on the fixture path.
  6. (M): one own mutant may aim at the limit; RULED 2 (c) grades its survival a Note.
  7. (E): the ADDENDUM-5 section's runs (logs in <lsw5>), and a line per kind not re-run at N (departure (5)); RULED 6 lists the runs the new READY rests on.
  8. (G): reported, NEVER resolved (Friday's instruction); conflicted join: unmerged paths, each hunk's three parts counted, BACKLOG sides checked as appends, hex evidence, what a merge-in must run again; RULED 7 rewritten.
  9. Verdict table (STOP / NO GO / GO WITH NOTES / GO, one sentence per cell; a third NO GO is a card from the verdict's owner part, no fourth round ordered).
  10. Shared Mac: patterns name Q only; lane folders kt4-/kt5- named; tap words banned in names; no folder needs case sensitivity (0 case pairs at N and MO, control 1).
- AFTER-BLIND: for each <a5> sentence, the input classes and views with the deciding line ((S1) clause table, (S2) line D, (S3) §8 windows); per-row table of the four <a4> rows: mutant to kill + one unused variant; Z-d/Z-e limit mutant candidates.

## QUESTIONS (each with my proposed answer; I did not wait)
- A. BACKLOG.md:2481 keeps <a4>'s too-wide clause (append-only) and line D corrects it. Grade them as ONE record, the old clause never graded (a) while line D stands after it and names it? PROPOSE: yes (written as DRAFT in brief RULED 3).
- B. An own mutant aimed at the 1 200 cut (Z-d take(-1), Z-e take(+1)) that survives: grade? PROPOSE: a Note ("the limit the words state is held by no test"), not NO GO, since the product at N is unchanged and (P) grades the words directly (DRAFT in RULED 2 (c)). Alternative: a Minor against the lane's tests.
- C. Friday said the check "never resolves" the join. The 14:12 brief resolved a BACKLOG-only conflict in scratch and ran suites in the merged tree. I removed the resolution: a conflicted join is reported only, no build; a clean join still gets the equality test and merged-tree suites. PROPOSE: keep as drafted. Consequence: with main at MO the daemon suite is never run on a joined tree by this check (MN..MO changes coagent-daemon and Cargo.lock); the merge-in order must run it.
- D. §11 lacks "no string command field" (left by <a5>, its Q-A). With a command field, §11's "not checked" claims LESS protection: by RULED 3 (b) a Minor. PROPOSE: keep RULED 3 as is (it already grades this); the AFTER-BLIND names it as weak point 1 (a).

## LEAST SURE (for the second reader)
1. The (S1) table rows marked [DR]: the `@` row (scan B `shell/mod.rs:577-579`), the escape row, the multibyte row, and "ALLOWED past the limit" (it rests on <a5>'s second reader's trace of engine.rs:944-949/:967-976; I did not trace `refused_class`'s `words` term at engine.rs:1108).
2. The brief's limit-row wording ("placed … as the gate's canonical JSON counts characters") and the instrument's control via `input_hash`: I checked the framing at hash.rs:43-56 by reading, not by recomputing a hash.
3. Whether my additions leak answers: the brief now names that §8 lists separators/glue, that canonical_json is pub(crate) and input_hash pub, and that the hook cwd is not in the input (the instrument needs these). I judged them method, not answers; a stricter reader may move the cwd sentence to the AFTER-BLIND.
4. RULED 7 and (G) step 5 now differ from the issued QA-OWNER-PIPE-D model on resolution (by Friday's instruction).
5. My progress lines in this notes file once carried unread clock times (corrected above); please spot-check any time in the two DRAFT-2 files against this notes file.

Clone left in place: /private/tmp/kt3d (my scripts in /private/tmp/kt3d/_w/, scratch repo /private/tmp/kt3d/_w/mgt). Nothing written to R; no git verb run in R but `ls-remote`, `remote get-url` and `config --get`.

STILL TO DO: nothing (the list first written here at 15:50 is done; see DONE SO FAR and SUMMARY).
