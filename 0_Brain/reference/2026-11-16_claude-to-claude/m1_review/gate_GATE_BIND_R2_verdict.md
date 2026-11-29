VERDICT: GO WITH NOTES — head 86c79db2c0c55d800b3449ca913169ebc10493b2

# QA-GATE-BIND-R2 — second independent check of branch `gate-bind` (the fix round)

Seat QA-GATE-BIND-R2 (Opus), 2026-11-30 03:39-04:52 (run time 1 h 13 min by two `date` reads; nothing dropped). Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-30_coagent_QA-GATE-BIND-R2_check_brief.md`, with the first check's brief sections 2 and 5 and its addendum 1 (disk), as the R2 brief changes them. Head judged: `86c79db2c0c55d800b3449ca913169ebc10493b2`, one commit on `32d42e0` (the head the first check judged); base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`. Full record with every command and figure: `coagent/5_Project_History/STATUS_QA_GATE_BIND_R2.md`. Evidence: `m1_review/gate_gate_bind_r2_tests/`. Scratch: `coagent/tools/tmp/qgb2/cbc897/` (W) and `/private/tmp/qgb2-cbc897/` (S: every target dir, `COAGENT_TOOLS`, the daemons' data folders).

I judged the fix round only. What the first check established at `32d42e0` stands where the round did not touch it.

## BLUF
1. **Is the missing test there, and does it catch the break?** Yes. The first check's prefix-match mutant (X-4), made by hand on `86c79db`, now fails the lane's test on the round's own new assertion: `(b) the empty id: {"id":7,"ok":true,…`. My harness shows the break that test now catches. Under X-4, 24 hand reads naming `""` or a prefix, and 8 MCP calls, got peer text; the head refused every one. The two Minors of round 1 are also closed: X-7 and X-8 now fail a test.
2. **Did the argument-shape answer go back to the base's?** Yes. Without the gate, `inbox_read` with `[]`, `["x"]`, `["<id>"]`, `"x"`, `5` or `true` is refused as at the base. So is `wait` with `[1,"x"]`, `[1,null]`, `"x"` or `1`. `wait [1]` and every object shape the base accepted answer as the base. I compared base and head on four seeds: 0 differences in both the gated and the ungated (M1) part. The first check found 8 per seed in M1.
3. **Did anything else change?** No. The round has 24 hunks, and each one belongs to one of the five ordered items. In the gated part, 1,266 hook answers and 1,230 activity lines came out equal to the base's. An event carrying the empty id gets the base's hook answer, records no witness, hands out nothing and marks no session.
4. **Are the round's words true?** Yes, against the code and my runs. I found no names or ids in the new lines. Small Notes only.

## Proofs (section 0)
- `git ls-remote origin gate-bind main`, read in my own empty repository with the coordinator's deploy key: `gate-bind` = `86c79db2c0c55d800b3449ca913169ebc10493b2`, `main` = `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2` (unmoved). `git log --format='%H %P' 32d42e0..origin/gate-bind` prints one line, `86c79db… 32d42e0d692e…`. History is linear from 4aa9104 through 8bd1591, 81e30a1 and 32d42e0 to 86c79db.
- `git diff --numstat 32d42e0 86c79db` matches the nine paths and counts of the brief exactly. No STOP Q1.
- The seat's STATUS ends with `86c79db2c0c55d800b3449ca913169ebc10493b2` / `READY FOR QA GATE-BIND r2`.
- Disk: nothing of mine was built on the project volume (`df` showed 11-12 GiB there throughout). S had 166-169 GiB free, on another device. No STOP Q-DISK, and nothing removed.

## (1) Scope — PASS
| check | result | control |
|---|---|---|
| changed paths in the owned list | 32d42e0..86c79db: 9, 0 outside; 4aa9104..86c79db: 15, 0 outside | a range touching other paths: 16 of 18 reported outside |
| 26 protected sha256 (parsed from the lane brief) | 26/26 equal at 86c79db (and at 4aa9104) | Cargo.toml + 1 byte: unequal |
| hook `src/main.rs`, `build.rs` | e05a1f33 = e05a1f33, fb3cc166 = fb3cc166; hook/policy diff 0 bytes | gate.rs b329860e ≠ aaf03086 |
| `BACKLOG.md` | base 351,592 B and 32d42e0 360,003 B are prefixes of head 360,567 B; round = one line appended | flipped byte: not a prefix |
| `docs/M0-OUTCOMES.md` | base 41,677 B is a prefix of head 43,855 B. 32d42e0 without its final newline is a prefix: the round replaces that newline (byte 43,381) with one sentence. That is after the lane's own heading at byte 41,678, and only line 412 differs, so nothing above its own section changed (the seat's claim holds) | flipped byte: not a prefix |

## (2) The round's hunks, classified — all inside the five items
24 hunks (`-U0`), each classified in STATUS:
- **F-1**, gb_call_bound tests: `bent_ids` and `counts` helpers, the three bent reads in (b), bent `_meta` in gb_f.
- **F-1 red control**: a `cfg!`-guarded branch in the consume match, the name in both build lists, row GB-5.
- **F-2**: in `ipc.rs` only.
- **F-3**: `call_of` refuses the empty id; new test `gb_empty_call_id_no_witness`.
- **F-4**: `arguments.call_id` with no `_meta` in gb_f.
- **Words**: DAEMON.md :885 and three table rows, one BACKLOG line, one M0 sentence.

`ipc.rs` has 48 lines added and 6 removed:
- **8 lines** add `WaitArgsBefore`. Its body and attributes are byte-equal to the base's `WaitArgs`, apart from the name (checked by program).
- **7 lines** change `inbox_read`: absent, `null` or `{}` names no call; any other object is parsed as `ReadArgs`; every other value gets the base's refusal text, byte for byte.
- **12 lines** change `wait`: an object goes to `WaitArgs` (with `call_id`); any other value goes through `WaitArgsBefore`, so the call id stays `None`.
- **21 lines** extend the unit test: `[]` and `["x"]` refused for `inbox_read`; `[1,"x"]`, `[1,null]`, `[]` refused and `[5]` accepted for `wait`.

The seat also changed the before/after comparison in `gb_a_b` from the whole status object to three counts. It disclosed this as the fix for a clock-field flake; it stays inside F-1's test. No hunk falls outside the five items. The code the plugin-path measurement rests on is unchanged in a normal build: `coagent-mcp` is untouched, consume's byte equality is unchanged, and `call_of` behaves as before for a non-empty id. So no model-run question reopens.

## (3) F-1 is closed — TESTED
- **X-4**: I made the same one-line edit by hand on a copy of 86c79db (`mutants/x4.diff`; the round reformatted the line, so the first check's diff no longer applies). Results:
  - `gb_a_b_only_the_approved_call_reads` FAILED: `assertion left == right failed: (b) the empty id: {"id":7,"ok":true,"result":{"ack":1,"messages":[…`
  - `gb_f_mcp_forwards_the_call_id` FAILED: `(f) the empty id in _meta`
  - The first check's harness (my R2 copy), seed 985559099134, under X-4: 183 differences. 24 `ctl` reads naming `""` or a prefix were answered `ok` with peer text (10 distinct messages). 8 MCP calls were released (`_meta` `""` ×6, prefix ×2). gate.json changed. The unmutated head refused every one, which is the right reason for the test to fail.
- **Red `witness_prefix_match`** (built by hand in the head tree, `RED CONTROL BUILD` printed): gb_a_b fails on its own new assertion "(b) the empty id", and gb_f on "(f) the empty id in _meta". Named reads stay green under it in gb_a_b_wait, gb_c, gb_d, gb_e, gb_call_id_bound, gb_empty_call_id_no_witness, gb_no_call_id, p1p_liveness ×3 and p1p_taint ×2.
- **`witness_any_call`** still fails on its own assertion: `(b) no call named: {"id":7,"ok":true,…` (first panic unchanged).

## (4) F-2 is closed, and nothing the base accepted changed — TESTED
Method:
- The first check's harness, copied from its evidence folder. My copy differs by three additions, each declared in STATUS:
  1. The `tool_use_id: ""` event is now read by the head-only probes (`read_none`, `read_named ""`) instead of by the approved read, because at 86c79db an empty id records no witness.
  2. A gate.json cell after each id shape.
  3. The seven M1 shapes the brief names that the first corpus lacked.
- Comparer: the first check's, unchanged.
- Builds: release, from empty targets.
- Noise control (seed 1 twice at the base): only `session_id`, relay `url` and `pin` vary, as in round 1.

| seed | cells base / head | hook | IPC+MCP | IPC probes | MCP probes | gate.json | activity | W-2 pairs | **differences** |
|---|---|---|---|---|---|---|---|---|---|
| 985559099134 | 994 / 1682 | 349 | 223 | 435 | 128 | 55 | 343 | 7 | **0** |
| 754224988631 | 944 / 1734 | 305 | 250 | 537 | 112 | 69 | 296 | 7 | **0** |
| 675792765964 | 1018 / 1631 | 369 | 211 | 438 | 64 | 57 | 357 | 7 | **0** |
| 280339261629 | 829 / 1748 | 243 | 260 | 626 | 128 | 68 | 234 | 7 | **0** |

- M1, all 4 seeds, by program:
  - `inbox_read` with `[]`, `["x"]`, `["<id>"]`, `"x"`, `5`, `true`: base and head both answer `bad_args` "this command takes no arguments".
  - `wait` with `[1,"x"]`, `[1,null]`, `"x"`, `1`: base and head both answer `bad_args` "arguments missing or invalid".
  - `wait [1]`, `inbox_read` absent / `{}` / `null`, and `wait {"timeout_s":1}`: the same page on both sides.
  - The seven `call_id` shapes of RULING 7 are accepted (7/7) and equal to the base's answer without `call_id`. That is the ruling's behaviour, not a finding.
- Must-fire control: one M1 array cell planted as `ok` in a copy of the head output was reported (1 difference).

## (5) F-3 — TESTED (all 4 seeds)
| case | head | base | result |
|---|---|---|---|
| event with `tool_use_id: ""` on our `inbox_read` | hook exit 0, stdout | the same bytes | equal (R1) |
| a later read naming no call / naming `""` | `gate_missing` / `gate_missing` | — (probes are head-only) | no witness recorded |
| session counts after it | unread, unread_bytes, recv_upto | the same | nothing handed out |
| gate.json after it | byte-equal | — | nothing tainted |
| opposite case: event with the one-byte id `"q"`, then a read naming `"q"` | `ok`, the same page; gate.json gains that session | the same | the witness is still recorded and taken |

## (6) F-4 — TESTED
- X-7 (`call_of(event).or(Some(""))`): `gb_empty_call_id_no_witness` FAILED with `a read naming the empty id after an event carrying it: {"id":7,"ok":true,…`
- X-8 (`coagent-mcp` falls back to `arguments.call_id`): `gb_f_mcp_forwards_the_call_id` FAILED with `(f) the id in arguments.call_id, no _meta`.
Both now fail a test's own assertion. Round 1's two Minors are closed.

## (7) The closed mutant list — TESTED, none dropped
Each mutant is one edit on a copy of 86c79db. Every log shows its own crates compiled from its own path. The unmutated head is green on the same test set.

| mutant | edit | first panic, or "survives" | harness, 1,682 head inputs | rating |
|---|---|---|---|---|
| X-1 | drop the match-side `bounded(c) &&` | survives | 0 differences | equivalent (the record side bounds every stored id); Note |
| X-2 | drop the record-side bound (the empty-id refusal kept) | survives | none in 1,682 | Note: test owed (as in round 1; fails closed) |
| X-3 | `<=` → `<` | gb_call_id_bound "an id at the bound: {…gate_missing…" | 89 | red |
| X-4 | prefix match | gb_a_b "(b) the empty id" | 183 | red (F-1 closed) |
| X-5 | `(None, Some(_)) => true` | gb_a_b "(b) no call named"; gb_d "(d) a read naming no call" | 183 | red |
| X-6 | `*slot = None` on refusal | gb_c "(c) S-OTHER's own named read: {…gate_missing" (+5 tests) | 364 | red |
| X-7 | `.or(Some(""))` | gb_empty_call_id_no_witness | 68 | red |
| X-8 | `arguments.call_id` fallback | gb_f "(f) the id in arguments.call_id, no _meta" | 25 | red |
| X-9 | drop `coagent-mcp`'s length filter | survives | 0 differences | equivalent; Note |
| X-10 | `ReadArgs` without `deny_unknown_fields` | ipc unit test "unwrap_err() on an Ok value: (1, InboxRead { call_id: None })" | 156 | red |
| **Y-1** | remove the empty-id refusal at record | gb_empty_call_id_no_witness "a read naming the empty id after an event carrying it: {…ok:true…" | 68 | red |
| **Y-2** | `inbox_read`: `Some(v @ Object(_))` → `Some(v)` (an array accepted again) | ipc unit test "unwrap_err() on an Ok value: (1, InboxRead { call_id: None })" | 12 (the M1 array cells) | red |
| **Y-3** | `wait`: the same | ipc unit test "unwrap_err() on an Ok value: (1, Wait { timeout_s: 1, call_id: Some("x") })" | 8 | red |

None of X-4, X-7, X-8, Y-1, Y-2 or Y-3 survives. Y-2 and Y-3 are caught only by the `ipc` unit test, not by an integration test. That is enough for this list.

## (8) The red script subset — TESTED
- Rows counted by program before the run: 208 in the script, **7 selected** by the anchored `RED_ONLY`. A control regex `^(witness_|taint_)` selects 9. No STOP Q2. Heavy count of other seats at the start: 0.
- The run went from the clone `c` at 86c79db through the wrapper; logs are in `S/tools/tmp/m1-daemon-red/`, mine alone, each showing my clone's path.
- **7 of 7 `RED (as required)`**, each on its own test:
  - P1P-5a `witness_not_required`: "(a) read without a witness"
  - P1P-A1-M4 `taint_failure_ignored`: "(h) a failed taint write releases nothing"
  - GB-1: "(b) no call named"
  - GB-2: "(f) the named read through coagent-mcp: … refused (gate_missing)"
  - GB-3: "an id one byte over the bound"
  - GB-4: "(b) no taint written"
  - GB-5 `witness_prefix_match`: "(b) the empty id"
- **Final clean run: green.** 82 binaries, 351 passed, 0 failed, 2 ignored under rulings (the two `gr3` tests, as at the base). 351 = daemon 348 − 2 + mcp 5, which matches the seat's 348 (+1 = `gb_empty_call_id_no_witness`). Exit 0 after 1,828 s.

## (9) The words the round changed — TRUE
- **DAEMON.md:885**: now reads "…a same-user client that names the approved call's id CAN consume it…". True: consume uses byte equality. Round 1's stale sentence is fixed.
- **DAEMON.md tests table**: the three rows (gb_a_b, the new gb_empty_call_id_no_witness, gb_f) match their tests and their reds.
- **BACKLOG.md:1950**: corrects the open entry's "Why deferred (2) … the owner has not granted". The quoted words sit at :1929/:1932 by grep. It gives no ruling number and no id, and its measurement scope is the first check's (D). True.
- **The M0 sentence**: true for parsing and in M1, as measured. Note on its "answer … as the base did": in gate mode, `wait [1]` (accepted at the base) now names no call, so it is refused where the base, with a live witness, released. The sentence's own parenthesis ("an array names no call") carries this, and it under-claims refusal rather than over-claiming safety. Not kind (d).
- **The ipc.rs and gate.rs comments**: true against the arms and the tests.
- **Absolute words** (never / every / only / always) in the added lines: 2, both disclosed by the seat and both judged true. "Every `args` value that is not an object": the `other =>` arm takes them all. "Always refused": old quoted words on the changed line.
- **No card id or ruling number** in the added lines.
- **Byte scan** (words given on the command line at run time; 37 words, 107 spellings, any case; plus `toolu_`/UUID/32-hex patterns and the seat's 4 measurement ids), over the 9 files whole and the commit message: **0 names, paths or ids on new lines or in the message**. The only new-line hits are the product name "Claude" ("Claude Code", `claudecode/toolUseId`, the commit trailer), which matched because one folder under `!CODING` has that name. Both planted controls were found (a line in a copy of gb_call_bound.rs, and a binary).

## Findings against the lane
No NO GO reason: (a), (b), (c), (d) and the closed mutant list all came out clean.

**Notes:**
- N-1. X-1 and X-9 are equivalent, as in round 1.
- N-2. X-2 still survives. An over-bound event replaces a live witness, and nothing tests that; it fails closed (round 1's Note; a test is owed by the next daemon lane).
- N-3. The M0 sentence's "as the base did" leaves out the gate-mode `wait [1]` case. It is stricter at the head, not looser (see (9)).
- N-4. DAEMON.md:885 adds "(lane GATE-BIND: …)". This is a lane name, already used in the file before; it is not a seat or person name.
- N-5. The seat's STATUS dates its differential "03:2x-04:0x". Its comparison files are dated 03:33-03:35, before READY was read at about 03:38. The time label is wrong; the runs exist. No effect on the product.
- N-6. Round-1 Notes the round did not touch stand as written: W-3 (two refusal texts), W-6 (bound counted in bytes, NUL and control bytes allowed), the hook's too-large `deny`.

## Findings against the coordinator's rulings (none is a NO GO reason)
- **FC-R2-1.** The R2 brief binds the first brief's §2 (`COAGENT_TOOLS=W/tools`, targets under W). It also overrides that rule for exactly the reason round 1 gave (FC-9): sockets too long, disk full. Followed as overridden. Note.
- **FC-R2-2.** Item (4) says to extend the corpus "only by the shapes below". The harness also needed one non-shape change to stay valid at 86c79db: the empty-id event can no longer be read by the approved read, because F-3 is the intended change. Made and declared. Note.
- **FC-R2-3.** RULING 7's wording ("every answer stays byte-identical") is still wider than its behaviour, as addendum 5 already concedes. Unchanged; no action.

## For the owner, in plain words
1. "The missing safety test is now there and it works: when I planted the old weakness (a read naming an empty or shortened call id), the lane's own test failed. Under that weakness, 24 hand reads and 8 tool calls would have received messages; the real code refused all of them."
2. "The input-checking fix put back the old answers exactly: across four test runs, every request the version before refused is refused again with the same words, and 0 answers differ from the version before."
3. "Nothing you are asked and nothing the activity window shows changed: 1,266 hook answers and 1,230 activity lines compared equal to the version before."
4. "Still open, as before: a program running as you that learns a call's id can still read with it, and the plugin path was measured on one Claude Code version only."

## What was NOT checked
| item | why |
|---|---|
| the other 201 red rows of the script (208 − 7) | the R2 brief's subset; the coordinator's merge check runs the whole script |
| any model run / plugin path | brief: none; no code the measurement rests on changed ((2)) |
| `scripts/check.sh`, `scripts/test-p1p.sh`, fmt/clippy | not in the R2 brief's closed list |
| Windows | not in scope |
| planted loosenings PL-1 to PL-3 | not in the R2 list; the comparer is unchanged and was proven by them in round 1 |
| the first check's findings the round did not touch | brief: not reopened |
| mutants beyond X-1 to X-10 and Y-1 to Y-3 | closed list |

## Nothing left
No process of mine is running: no daemon, relay, `coagent-mcp`, test binary or STATUS ticker (`pgrep` for my folders is empty). Left in place:
- W `coagent/tools/tmp/qgb2/cbc897/`: sources, the clone `c`, `gho`, trees, logs and outputs.
- S `/private/tmp/qgb2-cbc897/`: target dirs, my cargo registry and the tests' run folders. It holds key files the daemons made; none was copied.
- The evidence folder `gate_gate_bind_r2_tests/`.

Nothing was removed, except my own temporary file `/tmp/x` (diff lines only, written and deleted in one command; recorded in STATUS as a slip).
