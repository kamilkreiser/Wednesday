# VERDICT B2662: Opus G1 gate of X280 (kit B2659D, owed 339 LIMIT-Q: the release guards' job reader refuses every workflow the rules job's spelling rule refuses), round 1 of 2, PR 196, NOT LANDED

**Made before the commission was read: nothing.** `2026-12-05_B2662_verify/` and `fleet/state/s426/g2662/` were both absent at 22:04:21 (`ls` rc 1). I created them at 22:04:21, after reading the commission whole.

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 22:04:21 AEDT, last GET 22:12:20 AEDT (`evidence/last_get.out`), written about 22:14 AEDT 2026-12-05.
- Head `0bb1e160ba727b57b8a945359b078f6b36a82974` on `b2659d/x280-job-reader-refuses-what-the-rules-refuse`: PR 196 open, not draft, 1 commit, +48 -3, 3 files, one parent `2e356dc0`. Author and committer `kamil.kreiser@datasec.com.au`. Message: subject `OXPd release checks: ...` (164 chars) + the one `Co-Authored-By` line (221 chars in all).
- Main `2e356dc0` at 22:04 and 22:12 (did not move). `compare main...0bb1e160`: `ahead`, ahead 1, behind 0, 3 files (`ci.yml` +1 -1, `test_oxpd1_edition.py` +7 -2, `test_release_followups.py` +40 -0). No squash-tree build needed: the head tree IS the would-be squash tree.
- `mergeable` true; `mergeable_state` `blocked` at 22:04 (PR run in progress), **`clean` at 22:12:20**.
- GH_CONFIG_DIR confirmed with `ls -d` only; no file in it read. Tarballs of head and base fetched by `gh api -X GET .../tarball/<sha>` into scratch.

**Read whole:** this commission; the B2651 commission and VERDICT (the form); kit B2659D (225 lines, two pages); X280's STATUS (133 lines); the PR 196 body (`evidence/pr_body.md`); `evidence/head.diff` (`diff -ruN` base..head, 3 files).
**Read at head:** `repo_rules.py` R6 docstring `:36`-`:56`, R6 constants `:117`-`:127`, `yaml_scan`/`check_spellings` `:241`-`:345`; `test_oxpd1_edition.py` `:1`-`:345` (constants, `jobs`, `plain_jobs`, `run_line`, `guarded_folder`, `packaged_folders`, both consumers, `edition_publish_problems`); `test_release_followups.py` K08, K14, K24, K25, K29; `test_pipeline_controls.py` pin lines. Seat's lane: `scratch/r6_reach.py`, `logs/{r6_reach_base,mutants,checks,red1}.out`, `logs/mut/*.log`, `logs/hosted/*.log`, `logs/hosted3.out` tail.
**Limits kept:** no git verb in any OXPd checkout; no write in any project folder (lane read with `ls`/`cat`/`grep` only); no .NET run; no device, printer or tenant call; no GitHub/Jira write, no mail, no board post; nothing deleted; no `cd` (one Bash call holding a stray `cd /dev/null` was REFUSED by the no-cd hook before running; re-issued without it).

## Answers: THE G1 BRIEF (kit FOR TUESDAY)

1. **A quoted value `jobs()` cuts that `check_spellings` does not refuse: one shape found, not live on libyaml, UNMEASURED on GitHub (I1).** R6 opens a quote only at a token start (`R6_TOKEN_START = " \t[{,"`). A quote adjacent to a colon, `"run":"echo a` (either quote, also `- "name":"a` and plain `run:"echo a`), is not opened by R6 and not refused by `R6_QUOTED_KEY` (it needs a blank or end after the colon): `check_spellings` `[]`, `plain_jobs` the four jobs, uploads `[]` at head and base (`evidence/q2_r6.out`). libyaml 0.2.1 (Ruby Psych, MEASURED) refuses all three as `could not find expected ':'` in block context, while the controls parse (a flow `{"run":"echo a"}` reads adjacent; `run: "echo a` reads one value over three lines: the LIMIT-Q itself) (`evidence/q2_libyaml.out`, `evidence/q2_yaml/`). YAML 1.2 allows the adjacent value only after a JSON-like key in a FLOW mapping (GENERAL KNOWLEDGE), and R6 refuses every `{` and `[`. Block extent: R6's `block_key` counts the sequence dash, so where it differs from YAML it judges more lines as YAML (stricter); a block indicator after a tag (`run: !!str |`) is not a block start to R6 (stricter). Tag and anchor before a quote (`run: !!str "a`, `run: &a "a`): refused (control rows, `q2_r6.out`). I found no other shape.
2. **The empty set never passes where the old code found a finding.** D1 is one early `return set()`; both consumers take `judged` only for `job in plain`, so a finding list can only grow; `edition_publish_problems` does not read `plain_jobs`. MEASURED: over the whole head suite (223 calls, `evidence/reach_head.out`) every call whose result differs from BASE's `plain_jobs` on the same text is one where head returned the empty set.
3. **Landed rows that plant a refused spelling: seven, not five (M1).** The other landed rows that plant a quote or a backslash read as at BASE (R6 finds no line: K25 `env: X: '1'`, K28's `X: '1'`, K29's two controls; K14's continued `|| true`/`; exit 0` rows and K08's `$D`/`%D%` hold no R6 spelling). Detail in commission Q1 below.
4. **`release_guard.py` and `repo_rules.py` byte-equal to BASE:** sha256 `a0cf1db23f460e51...` and `9b5c3999d154e9f7...` at both base and head (`shasum -a 256` over both tarballs).
5. **`REVIEWED_WORKFLOW` holds the committed file with FLOOR 162:** see commission Q4.
6. **Mutants, red first, CHECKS (seat's logs read, not re-run):** `MUTANTS: 3 of 3 MATCH, 3 of 3 undone equal`; FAIL labels: `mNoSpellingRefusal` 8 (rows 1-8), `mEscapeBlind` 1 (row 8 only), `mDoubledQuoteBlind` 1 (row 3 only), each equal to the kit; `red1.out` `Ran 162`, `FAILED (failures=9)` = 8 K29 rows + the floor cell; `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`. The seat's gate copy holds the 10 tools with the kit's 10 sha256 (0 missing by `comm`).
7. **Hosted run and CodeQL:** see CHECKS.

## Answers: the commission's questions

1. **FOR TUESDAY 1: CONFIRMED, and wider: seven landed rows now reach their finding through D1, and five of them lose the only pin of their own rule (M1).**
   - **My method** (`evidence/g_reach.py`, not the seat's wrapper): the whole head suite with `plain_jobs` wrapped; for each call it records the calling test and its subTest `label` (from the caller's frame), whether `check_spellings` finds a line, and BASE's `plain_jobs` (loaded from the base tarball) on the same text. `Ran 162`, 0 failures. R6-refused calls outside K29: K08 `an expression the job sets`, K14 `a shell: key`, K24 `a quote`, K25 `a matrix`, K25 `a matrix after the steps` (BASE result non-empty: D1 changes the result; = the seat's five), **plus K25 `a later job's key in double quotes` and `... in single quotes`** (BASE result already empty by the line-under-jobs branch, now preempted by D1). The seat's wrapper counted only calls where BASE's result was non-empty, so it saw K25's 8 refused calls but reported 4.
   - **Paired mutants, each run as a whole suite at base and at head** (`evidence/g_mut.py`, `evidence/gmut.out`; scratch copies, each undone `cmp`-equal):

     | Mutant (the row's own rule) | Red at BASE (161) | Red at head (162) |
     |---|---|---|
     | `gK08expr`: `folder()` binds a `${{ }}` folder | K08 `an expression the job sets` | none (survives) |
     | `gK14shell`: `run_line` skips a `shell:` line | K14 `a shell: key` | none (survives) |
     | `gK24quote`: `PACKAGE_RUN` tag class takes `'` | K24 `a quote` | none (survives) |
     | `gK25matrix`: job head lets `strategy:`/deeper lines through | K25 `a default working folder`, `a matrix` | K25 `a default working folder` only |
     | `gK25tail`: tail lets `    strategy:` through | K25 `a matrix after the steps` | none (survives) |
     | `gK25qkey`: `JOB_KEY` takes a quoted name | K25 both quoted-key rows | none (survives) |
   - The first five survive for a **live** shape, not only an equivalent one: re-planted in spellings R6 accepts, each row reds its mutant at head again (`evidence/g_replant.py`, `replant.out`): K08 `run: echo D=out/secret >> $GITHUB_ENV` (R6 `[]`, head 1, mutant 0; control: the landed quoted spelling stays 1 under the mutant); K14 `shell: sh` (1 -> 0); K24 tag `x:c'i` (a quote not at a token start: R6 `[]`; 1 -> 0); K25 `x:` then `- 1` before and after the steps (1 -> 0 each). `gK25qkey` is equivalent while D1 stands: `R6_QUOTED_KEY` refuses every quoted key followed by a blank or the end of the line, so the old branch is defence in depth for those two rows, not unproved behaviour.
   - **Grade: Minor, owed item (agree with Tuesday's default).** Why not a defect of this PR: the guards' behaviour only narrows (brief 2); every landed row stays green and still refuses its input; the loss is in mutation coverage of five test-harness rules, not in what CI refuses today; fixing it in-lane means editing landed rows, which the kit's HOLDS forbid. Why not Info: this PR is what removed the pins, a later edit that breaks any of those five rules would now pass CI, and the seat's and the PR body's count is short by two. Conditions on the owed item: name all seven rows; re-plant the five with spellings R6 accepts (the five above are measured candidates); name the two quoted-key rows as now pinned by R6/D1 (no R6-accepted quoted-key spelling exists).
2. **FOR TUESDAY 2 (`"a":"b`): the seat's reading is right; the edge is real for R6 and the job reader, and not live for libyaml.** See brief answer 1. MEASURED: R6 and `plain_jobs` accept the adjacent forms, and the guard counts the cut guard (uploads `[]`) at head as at base; libyaml 0.2.1 refuses each in block context. **How GitHub Actions' parser reads them: UNMEASURED** (no measurement exists here; GitHub's own parser is not libyaml). If it accepted one, the rules job would accept it too, so the job reader is as strong as the rules job there (Q-C3's LIMIT), never weaker (I1).
3. **D-2 and D-5 could not have changed what was committed.** The three committed files at head hash to the kit's PREDICTED values (`d4c54353...`, `7fb9f0f8...`, `f9d2dcaf...`), which the frozen apply programs produce from BASE; `git hash-object` of each equals the commit's blob (`c6401169`, `5fee9c65`, `ef509526`), so the tarball is the commit. D-2: `r6_reach.py` (read whole) opens no file for writing, wraps `plain_jobs` in-process, prints to stdout, and lives in `<lane>/scratch`, outside the clone; it ran at 21:49-21:50, before the cells edit (21:51:14). D-5: load changes timing only; the added lines hold no sleep, clock or subprocess (seat's CHECK 7), and every run was a whole-suite `OK`/`FAILED` count, not a time.
4. **`REVIEWED_WORKFLOW` holds the committed `ci.yml` exactly** (`evidence/g_q4.py`, `q4.out`): the pin is the sha256 of the file with `FLOOR=<n>` read as `FLOOR=N`; at head it is `d5706285ec191e803112decf43c02cfc075205d6365a6030461429febb9e9981` = the constant (base the same). The raw head sha256 is `d4c54353...` (differs, as expected: the pin is FLOOR-blind). Control: one edit elsewhere (`persist-credentials: true`) changes it. `FLOOR=162` once, at `ci.yml:253`; planted `def test_` count at head 162 (column-1 0).

## CHECKS

- **12 of 12 check-runs success at 22:12:20 AEDT** (`evidence/last_get.out`): push run 47511738026 (linux, rules, secret-scan, windows); pull_request run 47512502514 on `Merge 0bb1e160 into 2e356dc0` (same four); CodeQL Analyze (csharp), (python), (actions) (dynamic run 47512500862); `CodeQL` (github-advanced-security) success, "No new alerts in code changed by this pull request".
- At 22:04 `CodeQL` read `completed neutral` "2 configurations not found" while csharp and python ran; success by 22:10:51 (I3, transient as in B2651 I5).
- PR run job logs (`evidence/pr_joblogs.out`): linux `total: 5099` x2, `failed: 0`, `skipped: 4`, `0 Error(s)`, GUARD 48 and edition 46; windows `total: 5099` x2, `failed: 0`, `skipped: 21`, `0 Error(s)`, GUARD 49 and edition 47; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1128 files)`; secret-scan `no leaks found` x3.
- Code-scanning analyses on `refs/pull/196/head` at `0bb1e160`: csharp, python, actions `results_count` 0; open alerts 0.
- Seat's push run (`logs/hosted/*`, re-counted ANSI-stripped): the same numbers; `HOSTED 0bb1e160...: PASS`; CELL-WATCH 0.
- Local: base `Ran 161`, `OK`; head `Ran 162`, `OK` (`evidence/unit_base_head.out`, TMPDIR in scratch).
- **Mergeable: `true`, `clean`** at 22:12:20, main `2e356dc0`.

**PR 196 body against the diff and STATUS.** True: the BLUF (D1, K29 8 + 2, floor 161 -> 162, the two product files unchanged); the file counts; base/head and ahead 1 behind 0; the push run's numbers; "3 of 3 killed by K29". Short (M1): "five landed rows (K08, K14, K24, two K25) now also reach their finding" is seven rows (two K25 quoted-key rows missed). Loose (I2): "Closes owed item 339" is written before the gate and the item text says it stays open until it lands; the body uses the words `Kit`, `seat` and a B-number.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| M1 | Minor | K08, K14, K24, K25 x2 lose the pin of their own rule; K25 quoted-key x2 now preempted by D1 | 6 paired mutants red at BASE, survive at head (`gmut.out`); 5 re-plants restore the kill (`replant.out`); seat's STATUS and PR body say five rows | Owed item (Tuesday's default): name seven rows, re-plant five in R6-accepted spellings (candidates measured), record the two quoted-key rows as pinned by R6/D1. Correct the PR body's count before landing, or in the squash message. Not a fix-round item. |
| I1 | Info | `"run":"echo a` / `'run':'echo a` / `run:"echo a` (adjacent quote) | R6 and the job reader accept; the guard counts the cut guard (`q2_r6.out`); libyaml 0.2.1 refuses all three in block context (`q2_libyaml.out`); GitHub UNMEASURED | Name in owed 339's closing note as a LIMIT of R6's token-start model, beside Q-C3's block-extent LIMIT. A later R6 row could refuse a quote right after `:`; not this lane. |
| I2 | Info | PR 196 body | "Closes owed item 339" before the gate; internal words (`Kit`, `seat`, a B-number) | Optional: squash message = the commit's subject + `Co-Authored-By`. |
| I3 | Info | `CodeQL` check | `neutral` "2 configurations not found" at 22:04, success by 22:10:51 | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 3.

## DEVIATIONS (mine)

- **D1: one Bash call held a stray `cd /dev/null`;** the no-cd hook refused it before it ran; re-issued without it. Nothing ran from that call.
- **D2: Ruby Psych (libyaml 0.2.1, system Ruby) used as a YAML measurement** for Q2, over five 5-line files I wrote in scratch; it measures libyaml, not GitHub.
- Gate mutants edited only scratch copies (`mbase`, `mhead`) and were each undone `cmp`-equal. Nothing deleted.

## FOUND / TESTED / HOW

- **FOUND:** one commit on `2e356dc0`, exactly 3 owned paths at the PREDICTED hashes; product files byte-equal; D1 only narrows; `REVIEWED_WORKFLOW` holds; 12 of 12 checks, CodeQL success, 0 alerts, `clean`. One Minor (proof loss in seven landed rows, five live) and three Info.
- **TESTED:** whole unittest at base (161/OK) and head (162/OK); my reach reader over the head suite against BASE's `plain_jobs`; 6 paired mutants x 2 trees, whole suite each; 6 re-plant probes with their mutants; Q2 probes (7 shapes, base and head) and libyaml on 5 files; Q4 hash with a negative control; sha256 / `git hash-object` compares; PR job logs; code scanning.
- **NOT TESTED:** the kit's 3 mutants and the red-first were not re-run (seat's logs read: labels and counts equal the kit); `repo_rules.py` not run locally (hosted rules job read: `RULES: clean (1128 files)`); no .NET run (none needed; hosted legs read); how GitHub's parser reads the adjacent-quote shapes or any K29 row (UNMEASURED).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`-ruN`, `shasum -a 256`, `git hash-object`, `cmp`; `python3 -I -B` programs in `evidence/` (`g_reach.py`, `g_mut.py`, `g_replant.py`, `g_q2.py`, `g_q4.py`), TMPDIR `fleet/state/s426/g2662/tmp`; `ruby -ryaml` for libyaml; controls: base tree reach (0 differing calls), landed-spelling control under `gK08expr`, Q2 control rows, Q4 one-edit control. `LC_ALL=C uptime` load1 6.35 at start, 2.69 before the mutant runs.

GATE B2662-X280: GO WITH FINDINGS @ 0bb1e16
