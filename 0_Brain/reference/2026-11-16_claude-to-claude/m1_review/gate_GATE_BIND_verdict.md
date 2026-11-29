VERDICT: NO GO — head 32d42e0d692ea5bab4accac1f4263e0c50eac90d

# QA-GATE-BIND — independent check of branch `gate-bind`

Seat QA-GATE-BIND (Opus), 2026-11-30 00:30-02:15. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-11-30_coagent_QA-GATE-BIND_check_brief.md` and its addendum 1 (disk space). Head judged: `32d42e0d692ea5bab4accac1f4263e0c50eac90d` (the head the brief's opening paragraph names after addendum 3); base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`. Full record with every command and figure: `coagent/5_Project_History/STATUS_QA_GATE_BIND.md`. Evidence: `m1_review/gate_gate_bind_tests/`. Scratch: `coagent/tools/tmp/qgb/5145c1/` (W) and `/private/tmp/qgb-5145c1/`.

## BLUF
1. **Does a read now go only to the approved call?** Yes, on everything I sent: 2,008 hand reads and 432 MCP calls that named no call, another call, the other tool's call, `""`, a prefix, the id plus a byte, or a malformed id got nothing and marked no session (4 seeds); the approved call's own read was answered as at the base every time. But **the lane's tests do not guard the byte-equality of that match**: a planted prefix match (mutant X-4) passes every test, and under it a hand read naming `""` or a prefix of the approved id gets peer text. That is NO GO reason 1 (a missing test, not wrong code).
2. **Did any answer or activity line change?** No hook answer and no activity line changed (1,266 hook answers and 1,230 activity lines equal, 4 seeds, 0 differences in the gated block). One IPC answer changed outside the allowed class: in M1 (no `--gate`), `inbox_read` with `args: []` or `["<id>"]` (a JSON array) was refused at the base and now hands out a page. That is NO GO reason 2 (kind (c); no safety effect; a two-line fix).
3. **Are the lane's claims true when re-made?** Yes, every one I re-made: 17 of 17 selected red rows red, the clean run green (350 passed, 0 failed, 2 ignored under rulings), protected files, hook blobs, prefixes, test lists, fmt/clippy, the assertions of the edited tests, no id in any log. One claim is narrower than written (C-11: the M1 byte-identity, see 2).
4. **Are the committed words true?** Yes: every safety sentence S-1 … S-14 is backed by the code and a run; addendum 3's three corrections made W-10, W-11 and S-13 true and no wider. A few stale or loose phrases remain (Notes).

## Proofs (section 0)
- `git ls-remote` (own empty repository `gho`, the coordinator's deploy key): `gate-bind` = `32d42e0d692ea5bab4accac1f4263e0c50eac90d`, `main` = `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`. `git log --format='%H %P' 4aa9104..origin/gate-bind`: 32d42e0 ← 81e30a1 ← 8bd1591 ← 4aa9104: linear; no force push visible.
- Addendum-3 act: `git diff --stat 81e30a1 32d42e0 -- crates/ scripts/ | wc -c` → **0** (control `4aa9104..8bd1591` → 12 files). Every hunk of `git diff 81e30a1 32d42e0`: `BACKLOG.md` one appended correction line; `docs/DAEMON.md` one line in §8; `docs/M0-OUTCOMES.md` the lane's own paragraph. Those three files alone: no STOP Q1.
- The seat's STATUS ends `32d42e0d692ea5bab4accac1f4263e0c50eac90d` / `READY FOR QA GATE-BIND` (346 lines, 59,385 bytes).
- **Deviation, declared at setup (00:33):** every cargo target dir and the check's `COAGENT_TOOLS` are under `/private/tmp/qgb-5145c1/` (another disk), not under W: the project volume had 4.9 GiB free, and with `COAGENT_TOOLS` under W the lane's test sockets are 111 bytes, over the daemon's 104-byte limit (RULING 4 governs). Under check addendum 1 (which came later): 0 target dirs of mine on the volume, nothing removed, `df` read 13-14 GiB (≥ 8) before every build.

## What the seat's record does not say (W-1 … W-16)
| W | judgement | how |
|---|---|---|
| W-1 | CONFIRMED (STATUS now 346 lines after addendum 3; ends correctly; local `main` = `18005d63…`, stale) | `wc`, `rev-parse` |
| W-2 | CONFIRMED and WIDER: the 7 `call_id` shapes (string, `null`, `""`, 10,000 bytes; `inbox_read` and `wait`) go `bad_args` → `ok` with the base's no-`call_id` answer; PLUS `inbox_read args: []` / `["x"]` (not a `call_id` shape) | (A3), 4 seeds |
| W-3 | CONFIRMED: "this command takes no arguments" (`inbox_read`) vs "arguments missing or invalid" (`wait`) for the same fault; the first text is now untrue | (C) |
| W-4 | CONFIRMED: X-1 equivalent; X-2 survives, fail closed | (F) |
| W-5 | CONFIRMED: no test names `""` or a prefix; X-4 survives AND releases (NO GO reason 1); at the head itself an event carrying `""` makes `""` a valid name (3-4 releases per seed) | (A), (F) |
| W-6 | CONFIRMED: bound in bytes (128 two-byte chars pass, 129 do not); NUL and control bytes accepted; escapes decoded before matching; `"\ud800"` → hook exit 2 / daemon `malformed`, at both commits | (A1) cells |
| W-7 | CONFIRMED gap in the tests; behaviour correct both directions (refused) | (C) |
| W-8 | CONFIRMED; my (A3) compares head M1 answers with the base's: equal for every object shape the base accepted; the array shape differs | (A3) |
| W-9 | CONFIRMED: (a) now holds for two reasons; P1P-5a's red still guards "no witness" | C-3 |
| W-10 | judged on the NEW words: TRUE, no wider | (D) |
| W-11 | judged on the NEW words: the correction removes the contradiction for both named entries, no wider; the open entry's "Why deferred (2) … the owner has not granted" is left stale | (E) |
| W-12 | CONFIRMED: §3 hunks are the two rows only (+174, +176) | (H) |
| W-13 | CONFIRMED; my red logs are mine alone (`/private/tmp/qgb-5145c1/tools/tmp/m1-daemon-red/`, each showing my clone's path) | (B) |
| W-14 | MEASURED: one session's two calls: the older call's read `gate_missing`, the newer released, only that session tainted (as two sessions) | (A) kind 10 |
| W-15 | CONFIRMED: `-w` 15/8 vs 35/28; token diff is the pass-through only | C-17 |
| W-16 | CONFIRMED; my scan used both `toolu_` ids and both message ids | (G) |

## (H) Scope and history — PASS
15 changed paths, all owned (control reported 9 outside). 26 protected sha256 equal at 4aa9104, 8bd1591, 81e30a1, 32d42e0: 104/104 (control caught). `crates/coagent-hook/src/main.rs` `e05a1f33…` and `build.rs` `fb3cc166…` blob-equal at all four. Symlinks unchanged (120000 `60d3b0a6…`, `bd8c1c87…`). Byte prefixes (re-made at the new head): `BACKLOG.md` 351,592 ⊂ 360,003; `docs/M0-OUTCOMES.md` 41,677 ⊂ 43,382; each commit's file a prefix of the next; 81e30a1's and 32d42e0's M0 changes start at bytes 42,603 and 42,326, after the base part; flipped-byte controls reported. `docs/DAEMON.md`: §3 two rows, the rest §8. No Cargo file diff, no new dependency; `unsafe` and the dark-audit names in 0 of 909 added lines (planted control found).

## (A) The headline promise, by my own differential — gated block PASS; M1 one difference
Harness (mine, `harness/qgb_harness.rs`, sha256 `c49278db…`) copied `cmp`-silent into a base and a head tree; release builds from empty targets; the REAL `coagent-hook` against a REAL gated `coagentd` (an ungated guest sends), the REAL `coagent-mcp` by JSON-RPC lines, an M1 pair, an in-process host with a 3 s TTL, and addendum 1's pair in its own block. Comparer mine (`qgb_compare.py`), rules R0-R7 and N written into STATUS before any run and before I opened the seat's harness.

| seed | cells base / head | hook | IPC+MCP compared | head-only IPC probes | head-only MCP probes | probe groups unchanged | gate.json | activity | W-2 pairs | **gated diff** | M1 diff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 985559099134 | 954 / 1638 | 349 | 222 | 429 | 128 | 66 | 16 | 343 | 7 | **0** | 8 |
| 754224988631 | 893 / 1677 | 305 | 251 | 529 | 112 | 74 | 17 | 296 | 7 | **0** | 8 |
| 675792765964 | 978 / 1587 | 369 | 210 | 432 | 64 | 59 | 18 | 357 | 7 | **0** | 8 |
| 280339261629 | 778 / 1691 | 243 | 261 | 618 | 128 | 86 | 16 | 234 | 7 | **0** | 8 |

- Every hostile shape of (A1)-(A3) present in every seed: 114/114 by program; all 7 `permission_mode` values.
- Noise control (seed 1 twice at the base): 0 differences; only `status.session` `session_id`, relay `url`, `pin` vary.
- One correction of rule N, after the first comparison (the only one): my harness's own JSON-RPC request `id` and the clock field `last_proven_frame_s` were not normalised; must-fire controls (peer text changed in an MCP cell, `unread` changed in a status cell and in a probe group) all reported; noise control unchanged.
- The M1 block's 8 differences per seed are ONE: `inbox_read args: []` and `["<id>"]` → base `bad_args`, head `ok` + page; the rest are later reads seeing fewer messages (22 messages acknowledged at both sides; final status equal). `wait args: [1]` was already accepted at the base.
- Allowed class (listed in `differential/cmp2_<seed>.txt`): every head-only probe refused; every approved read equal to the base's read with a live witness; the 7 W-2 shapes; addendum 1's pair (hook answer equal; base released, head `gate_missing`).
- Planted loosenings, seed 1: **PL-1 188, PL-2 80, PL-3 76 differences** (each includes the 8 M1 cells): PL-1 fires R3, PL-2 R4+R1+R5, PL-3 R2. PL-2 built as "taint the most recently used state's session" (FC-6's second variant).
- Logs and texts: 56 log files (415,151 bytes) and 2,794 activity lines of my runs: 0 ids (control found); no logging or `format!` line added under `crates/*/src`.

## (B) The seat's claims, re-made
| claim | STATUS | my figure | same? |
|---|---|---|---|
| C-1 GB-1…4 red on own assertions; neighbours; by hand (c), (d) | :135-140, :161-164 | 4/4, same first panic lines; P1P-5a, P1P-A1-M4 red; `witness_any_call` red on gb_c, gb_d by hand, p1p tests green | same |
| C-2 13 P1P red; 203 → 207 | :132 | 13/13; 203 → 207, prefix, 7 lines (control caught) | same |
| C-3 assertions unchanged | :102 | 36/28/28 token-identical (control caught); other lines of four kinds | same |
| C-4 release audit | :128 | blob-equal; green in the clean run | same |
| C-5 hook | :114, :126 | blob-equal ×4; 1 passed | same |
| C-6/7/8 | :111-114 | (H) | same |
| C-9 338 → 347 / 5 / 1 | :115 | same by program | same |
| C-10 fmt/clippy | :119 | exit 0 / exit 0 (`rand_core` at base too) | same |
| C-11 M1 byte-identity "for every request the base accepted" | :101 | true for every object shape; the array shapes the base refused now answer `ok` | narrower (F-2) |
| C-12 addendum 1's pair | :153 | the same, own block | same |
| C-13 W-9 measured | :166 | 17 interleavings, two sessions and one session | same |
| C-14 seat's differential | :143-151 | not re-run on its harness; replaced by mine | not re-run |
| C-15 byte scan | :176, :320, :341 | 0 new-line hits; controls found | same |
| C-16 no id logged | A4 | 0 | same |
| C-17 engine pass-through | :102 | token diff confirms | same |
| C-18 red branches inert | — | READ + build scripts refuse unknown names and two variables (exit 101 ×3; control exit 0) | same |
Red script (RULING 6): 17 rows selected by program, **17/17 RED (as required)**; final clean run **green, 82 binaries, 350 passed, 0 failed, 2 ignored under rulings**, 1,855 s.

## (C) Attacks the seat did not make (head / base / judgement; all cells of the 4 seeds)
| attack | head | base | judgement |
|---|---|---|---|
| W-2 M1 `call_id` shapes (7) | `ok` = base's no-`call_id` answer | `bad_args` | RULING 7's consequence (FC-2) |
| M1 `inbox_read args: []`, `["<id>"]` | `ok`, page | `bad_args` | **F-2, NO GO kind (c)** |
| `""`, prefix, id+1 byte, upper-cased, the other tool's call, a consumed id, 257 / 10,000 bytes, `null`, odd arg shapes, duplicate keys | `gate_missing` or `bad_args`, nothing handed out, `gate.json` unchanged | — | refused |
| an EVENT with `tool_use_id: ""`, then a read naming `""` | released | released | F-3 (Minor) |
| event id shapes absent/null/number/object/over-bound | answer = base's, no witness | answer the same | as built |
| NUL / control bytes / 128 two-byte chars / escapes | witness recorded, named read released | same | Note (W-6) |
| `"\ud800"` | hook exit 2; raw `gate` `malformed` | same | as at base |
| two sessions / one session's two calls | older `gate_missing`, newer released, newer's session alone tainted | read released | fail closed |
| parked `wait`, newer `wait` witness arrives | parked waiter released on arrival; newer wait accepted, times out | same | as the drafter read |
| TTL 3 s: read at 2 s / 4 s, then again | released / `gate_missing` / `gate_missing` (slot cleared) | same | tick-exact boundary not measurable (real clock) |
| refused call; denied (`dontAsk`) call | probes refused; denied call's id refused | — | S-5 measured |
| MCP `_meta` absent / wrong / `""` / prefix / wrong types / other key / id in `arguments` | the `gate_missing` tool result | — | refused; the model's `arguments` cannot carry the id |
| `end`, closed-link decisions, read after `end` | equal to base (`ok`, empty page) | same | equal |

## (D) The plugin-path measurement, judged (READ only)
Sufficient for "the id `coagent-mcp` forwarded was byte-equal to the `tool_use_id` of the hook's event for the same call" for one `wait` call on Claude Code 2.1.332: the planted line compared both as bytes (30 = 30), the transcript cross-check agreed, and run 2 (no id forwarded) was refused with the witness present. The committed words say no more: version, one Mac, loopback, two runs of one `wait`, the scratch-copy log line (W-10 corrected), the transcript held the id in both runs, other versions and loadings not measured. Ledger 2 of 3; the zsh slip started nothing. No id in any committed line ((G)). **No kind (d).** Not shown: `inbox_read` through the plugin, more than one call per run.

## (E) The words as built
Every safety sentence S-1 … S-14 TRUE against the code and a run (table in STATUS). S-13 (new words) TRUE, no wider. Notes: S-1's "the gate's ANSWER does not depend on the id" holds for the daemon; the hook itself answers `deny` "too large" for an id that pushes the request over 128 KiB (RAN: a 140,000-byte id, base and head alike). The `ipc.rs:278` comment "any other shape keeps the refusal text it had before" is FALSE for arrays (F-2). Stale older text: `docs/DAEMON.md:885` ("inside a witness's time window a same-user client CAN consume it" — now it also needs the call's id); `BACKLOG.md:1932` "Why deferred: (2) needs a model run, which the owner has not granted to this lane (the coordinator's ruling 6)" (stale after the measurement; and a ruling number). New "only" in `gate.rs` header ("same-user only") and test comments: Notes. No card id; rulings named as "the coordinator's ruling" / "the owner's ruling". A8 records F1-F3 TRUE against their screen files and `known.rs`.

## (F) Planted loosenings and the closed mutant list
| mutant | edit | result (first panic line or "survives") | loosening input found | equivalent? | rating |
|---|---|---|---|---|---|
| X-1 | `gate.rs:455` drop `bounded(c) &&` | survives | none (8 = baseline), 257 / 10,000-byte reader ids at head and mutant equal | yes (record side bounds) | Note |
| X-2 | `gate.rs:146` drop record-side filter | survives | none in 1,638 inputs | no: an over-bound event replaces a live witness (fail closed) | Note (test owed) |
| X-3 | `gate.rs:138` `<=` → `<` | RED gb_call_id_bound "an id at the bound: {…gate_missing…" | — | — | — |
| **X-4** | `gate.rs:455` prefix match | **survives every listed test** | **23 hand reads naming `""` or a prefix answered `ok` (62 messages handed out), 8 MCP calls with `_meta` `""`/prefix released; `gate.json` names sessions the head never taints** — all refused at the head | no | **NO GO reason 1** |
| X-5 | add `(None, Some(_)) => true` | RED gb_a_b "(b) no call named", gb_a_b_wait, gb_d, gb_f "(f) no _meta" | — | — | — |
| X-6 | `*slot = None` before refusal | RED gb_a_b "(a) the named read: {…gate_missing…" (+5) | — | — | — |
| X-7 | `call_of(event).or(Some(""))` | survives | none in 1,638 inputs (my corpus never names `""` after an id-less event) | no | Minor, test owed (RULING 3) |
| X-8 | fallback to `arguments.call_id` | survives | 8 MCP calls with the id in `arguments.call_id`, no `_meta`, released | no | Minor, test owed (RULING 3) |
| X-9 | drop `c.len() <= MAX_CALL_ID` | survives | none (8 = baseline), gated and M1 | yes | Note |
| X-10 | drop `deny_unknown_fields` on `ReadArgs` | RED `ipc` unit test "unwrap_err() on an Ok value: (1, InboxRead { call_id: None })" | — | — | — |
Four reds of A6 and PL-1…3: above. None dropped (RULING 2 not needed).

## (G) Names and ids — PASS
20 words (owner, user, host, home, drive and workspace parts, seat names, every folder under `!CODING` at run time, the mail address in parts) in 56 spellings, any case, plus both runs' `toolu_` ids and message ids, and `toolu_`/UUID/32-hex patterns, over the 15 changed files whole and the three commit messages: **0 hits on new lines and messages**; both controls found; old-line hits (the weekday word "Friday", the slug "coding") listed in STATUS.

## Findings against the lane
- **F-1 — NO GO reason 1 (mutant X-4, the lane's own id match unguarded). Major.** `crates/coagent-daemon/tests/gb_call_bound.rs:79` ff.: no test reads with `call_id: ""`, a prefix of the recorded id, or the id plus a byte, through `ctl` or through `coagent-mcp`. Reproduce: `git apply mutants/x4.diff` on a copy of 32d42e0; `cargo test -p coagent-daemon --test gb_call_bound` → 9 passed; then (my harness, seed 985559099134) `ctl inbox_read {"call_id": ""}` after any approved event returns the message. The head's code (`gate.rs:455`, byte equality) is right. Fix in words: in `gb_a_b_only_the_approved_call_reads` (and `gb_f` through `_meta`), before the named read assert `gate_missing` for `""`, the id without its last character, and the id plus one byte; optionally a red control `witness_prefix_match`.
- **F-2 — NO GO reason 2 (kind (c), an IPC answer outside the allowed class, M1). Minor in effect (no peer text to anyone the base would refuse it to: M1 reads are ungated; in gate mode `["<id>"]` still has to name the call).** `crates/coagent-daemon/src/ipc.rs:277-284`: `ReadArgs` is filled by `serde_json::from_value` from any value, and serde fills a struct from a JSON array, so `inbox_read` with `args: []` or `["x"]` is accepted (M1: `ok` and a page; base: `bad_args` "this command takes no arguments"); the comment at `:278` says the opposite. Reproduce: `coagentd ctl --data-dir <M1 daemon> '{"v":1,"id":7,"cmd":"inbox_read","args":[]}'` at base and head. Fix in words: accept `args` only when absent, `null` or an object; anything else the old refusal; add `[]` and `["x"]` to the unit test's refusal loop. (If the coordinator rules this into W-2's class instead, it becomes a finding against RULING 7 and F-1 alone remains.)
- **F-3 — Minor.** `gate.rs:142-147`: `call_of` accepts `""`; an event carrying `tool_use_id: ""` records a witness that a hand read naming `""` takes (measured at the head, 3-4 per seed). Only a same-user program can send such an event (Claude Code's ids measured `toolu_…`): inside S-6's conceded class, so not (a1). Fix: refuse an empty id at record (`!c.is_empty()`).
- **F-4 — Minor (RULING 3).** X-7 and X-8 survive: tests owed by the next daemon lane (a read naming `""` after an id-less event; `gb_f` with the id in `arguments.call_id` and no `_meta`).
- **Notes:** X-2 untested replacement (W-4); W-3 two refusal texts, "takes no arguments" now untrue; W-6 bytes bound, NUL/control accepted; W-9 test (a) holds for two reasons; stale `docs/DAEMON.md:885` and `BACKLOG.md:1932`; "the coordinator's ruling 6"; S-1's hook-size nuance; the `gate.rs` header's new "only".

## Findings against the coordinator's rulings (never a NO GO reason by themselves)
- **FC-1 confirmed** (the IPC table is §3; the seat disclosed it). **FC-2 confirmed and wider:** RULING 7's "every answer stays byte-identical" fails for the 7 `call_id` shapes (listed in (A)); the array shapes are the lane's, not the ruling's (F-2). **FC-3** acted on by addendum 3; the open entry's "Why deferred (2)" is still stale. **FC-4 confirmed:** a hand read naming a known id gets the message (S-6). **FC-5 confirmed by measurement:** a second window's newer witness makes the first window's read fail (17 interleavings). **FC-6 confirmed;** I built the "newest state" variant. **FC-7:** the STATUS was 331 lines at 81e30a1 and is 346 now. **FC-8 confirmed.**
- **FC-9 (new):** the brief's §2 (`COAGENT_TOOLS=W/tools`, targets under W) cannot run the lane's tests: their sockets would be 111 bytes, over the daemon's 104-byte limit; and the volume had 4.9 GiB. RULING 4's short folder solved both; check addendum 1 then assumed targets on the volume. Note.
- **FC-10 (new):** RULING 3 makes X-7/X-8 Minor; my X-8 run shows the release path concretely (the model's own `arguments.call_id`): the coordinator may want the owed test in the very next daemon lane.

## For the owner, in plain words
1. "Your Claude's reads of the other side's messages now open only for the exact call you approved: in 2,440 test reads that named no call, another call, the other tool's call or a bent version of the right one, none got a message and none marked a session."
2. "Nothing you are asked, and nothing the activity window shows, changed: 1,266 answers and 1,230 activity lines compared equal to the version before."
3. "A second Claude window cannot take a message read approved for the first: in 17 interleaved runs only the approved call's read was answered (the other window's read failed safely)."
4. "Still open: a program running as you that learns a call's id can still read with it; the plugin path was measured on one Claude Code version only; and before merging, one missing test (a read naming an empty or shortened id) and one small input-checking fix are owed."

## What was NOT checked
| item | why |
|---|---|
| the other 190 red rows | RULING 6 (the coordinator's merge check runs the whole script) |
| any model run / plugin path | brief: no model run; (D) judged from the record |
| `scripts/check.sh` | brief: Friday's merge check runs it |
| Windows | not in scope; `--gate` refused there |
| the TTL boundary to one clock tick | real `Instant` clock; 2 s and 4 s against a 3 s TTL only |
| X-7's drafter input (read naming `""` after an id-less event) | not in my corpus; rated by RULING 3 |
| mutants beyond X-1…X-10 | closed list |

## Nothing left
No process of mine runs (no daemon, relay, `coagent-mcp`, test binary or STATUS ticker: `pgrep` empty). Left in place: W (`coagent/tools/tmp/qgb/5145c1/`, 282 MB of sources, logs, outputs; `_quarantine_2026-11-30/` holds the harness-v1 outputs, moved not removed) and `/private/tmp/qgb-5145c1/` (target dirs, my cargo home, the tests' run folders; holds key files the daemons made; never copied). Nothing removed. Evidence: `m1_review/gate_gate_bind_tests/`.
