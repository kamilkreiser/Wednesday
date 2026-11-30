VERDICT: NO GO — head 827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3

# QA-POLICY-C: the independent check of `policy-c` (head `827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3`, base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`)

Seat QA-POLICY-C (Opus), 2026-11-30. Brief `briefs_drafts/2026-11-30_coagent_QA-POLICY-C_check_brief.md`. STATUS `coagent/5_Project_History/STATUS_QA_POLICY_C.md`. Evidence `m1_review/gate_policy_c_tests/`. My folders: `W=coagent/tools/tmp/qpc/81eead` (sources), `B=/private/tmp/qpc-81eead` (everything a tool makes again). Every comparison is against `4aa9104` (main) and `5cab5e4`; later mains are not judged.

## Proofs (section 0, re-read by my own read verbs)
- `git ls-remote origin policy-c main`: `827cc937…` / `4aa91041…`. Four commits `a4afe30`, `163d426`, `4f8eb99`, `827cc93`, one parent each, first parent `4aa9104`. `827cc93^{tree}` `367d6722…`; `827cc93:crates/coagent-policy` `fd8c4119…`. The policy crate and `docs/POLICY.md` at `4aa9104` equal those at `4b1a942`. Numstat as the brief. The seat's STATUS: 294 lines, 56 286 bytes, last line `READY FOR QA POLICY-C`. No STOP Q1.

## BLUF
- **Nothing is looser than main or the base, and the bracket-dense list is fixed** (my differential, two seeds of my own at full size, 20 953 rows × 11 exclusion setups × 12 answer columns = 2 765 796 decisions per tree per seed; comparer exit 0 on both): 0 cells looser than `5cab5e4`, every cell that differs from main is in the allowed class, 0 terminal-command differences, the head's scan-B work equals my arithmetic of A6 on every row. The ten F-1 rows answer as `cd7b6fd` (50/50 cells) and every late listed name is `X X X X` (190/190); the 15 built shapes of the bounds row stay refused, also behind `x[`.
- **NO GO, for two unguarded branches of the lane's own new code (kind (e)):** mutant M-1 (every window seeds the re-spelling set) and mutant M-6 (scan A's never-counted pieces seed it) survive every committed test (t29 16/16, unit 19/19, t28 8/8), and on rows of mine each ADMITS a call the head refuses (`K-M1:20:92`: head `L L L L` 8 003 units, M-1 `a2 r r b`; `K-M6:40:88`: head `L L L L` 8 019, M-6 `a2 r r b` with 6 930 units never counted). No test in the crate has a web fetch whose URL holds `[`. The fix is two test rows (closed list below).
- **The lane's claims re-made are true** (C-1 … C-23: same, or same in substance; differences are Notes). Its record understates the worst cost.
- **What a built instruction costs now:** the worst admitted calls I found check 13 711 and 15 049 units (twice the guard is 16 000) and decide in **500-565 ms with the default list and 1.39-1.58 s with the longer list** (release), where main refused them in 0.4 ms; the record's "slowest built row, 811 to 822 ms" is about half the worst I found. Before this lane a plain-text instruction of 190 such characters already took 648 ms (longer list) at main.

## What the seat's record does not say (W-1 … W-12, my judgement)
- W-1 confirmed (local `main` `18005d6`, stale; the four commits are on `policy-c`).
- W-2 confirmed and wider than drafted: the fold-`@` times in the BACKLOG were scratch-tree figures; at the head I re-timed the seat's row at 798-805 ms LONG (A/A −7.0 … +11.5), and two generated rows of my differential take 1 393 and 1 579 ms LONG (Minor m-1).
- W-3 confirmed: three figures for one row. My head run supports **798-805 ms** (LONG; default 285 ms) for the seat's 120-character row: neither "821" nor "822" exactly, both within about 2 %; main's 190-character string row: 648 ms (mine) against the record's 663 / 756.
- W-4 confirmed: the 60 ms line was already broken at main (the K1max piece-count rows, 13 cells LONG over +60 ms at main and at the head; head adds nothing: 0 cells over at the head and not at main).
- W-5 confirmed: `fetch_b`'s literals cannot see `classify`'s wiring (M-9 red only on the answers assert `:1396`, never on the B-work assert `:1390`). The two JSON spellings agree on every non-string prompt I ran (`canon_eq` true on 3 389 rows per seed, 3 000 of them generated C4 rows with non-ASCII, escapes, numbers). Note.
- W-6 confirmed (the "admitted" assert is `!contains('L') && !contains('X')`, default list only). Note.
- W-7 confirmed and decisive: only the last window seeds the set, scan A's pieces are not in it, and **no test sees either** (M-1, M-6 survive): the two NO GO reasons.
- W-8: I relied on none of the seat's outputs; every figure here is re-made.
- W-9: nothing of mine can see the seat's slips; a Note for the coordinator.
- W-10: judged under (E) (S-1, S-22): Notes.
- W-11 confirmed (`grep -o -i -c 'for the check'`: 0 in the lane brief, its draft and both addenda; 1 in the AUDIT-EMAIL-5 brief).
- W-12: targets named as cargo knows them below (`t29_free_text`, `t28_at_names`, `--lib`).

## (H) Scope — PASS
7 paths, all owned (control: `4b1a942..4aa9104` lists 9 others); under `src` only `action.rs`, `shell/mod.rs` change (19 entries); `engine.rs` blob `7aa6a6d` at `5cab5e4`, main, head; the 17 protected files 34/34 sha256 equal to the lane brief's table (control: a missing path refused); BACKLOG base a byte prefix of the head (351 592 → 360 265 bytes; control: a flipped byte → False); `docs/POLICY.md` one hunk `-162 +162`; crate `Cargo.toml` comment + `red_fetch_brackets_refused = []` after `red_fetch_list_refused = []`; red script one row before `)`, rows 82 → 83; `Cargo.lock`, root `Cargo.toml`, `rust-toolchain.toml` unchanged (control `83e4d55` shows a lock change); no `unsafe`, no dependency; constants 1024 / 8_000 / MAX_CARD_FIELD+200 / 2 / 6 at both; commit 2's src diff 25 lines, 0 not comments (control: commit 1, 133); `4f8eb99..827cc93 -- crates/` empty; tests 299 → 304, none removed, five added; the 36 `t25` phrases once each at main and head (control: an appended copy → 4 not once). `cargo fmt --check` and `cargo clippy --all-targets --locked -D warnings` (empty target) rc 0.

## (A) The differential — PASS on the head; every plant reported
Harness `zz_qpc.rs` = the second check's `zz_qpb.rs` + its R2-1..R2-4 + my QC-1..QC-5 (adapter passes the second reading apart; B pieces and split counts per row; the canonical reading's answers `cn`; an oracle-word twin `tw`; generator C4 of non-string web fetch prompts). Same file `cmp`-silent in `5cab5e4`, main, head and every copy; release; empty targets; one fixture root. Comparer `cmp_qpc.py`, rules R0-R8 written in STATUS before the first run; corrected once each for R6 (by its own control before any real result) and R1 (an `allow:*` code ranked as an ask; corrected on the outputs already made, with a planted cell the old rule missed and the new one reports); both seeds re-judged.

| run | rows / decisions per tree | looser than `5cab5e4` | outside the allowed class | command diffs | prefix | head work/over ≠ my A6 | bound broken | exit |
|---|---|---|---|---|---|---|---|---|
| seed 1 `0x475e1e9409` | 20 953 / 2 765 796 | 0 | 0 | 0 (2 581 cmd rows) | 0 | 0 | 0 | **0** |
| seed 2 `0x8fa3aa7756` | 20 953 / 2 765 796 | 0 | 0 | 0 (2 546) | 0 | 0 | 0 | **0** |

Allowed class, seed 1 / seed 2: (a) `L`→`X` with a listed name among my oracle's words 12 111 / 11 671; (b) `L`→ the canonical reading's answer under my arithmetic's bound: `a2` 20 391 / 18 221, `U` 6 276 / 5 598, `B` 6 276 / 5 598, grant allow 1 575 / 1 372, `X` 198 / 11. Largest admitted checked work: 13 711 / 15 049 units (≤ 2 × counted, as the lane states). Noise control: the head run twice, byte-equal.

| plant / fault (seed 1 full size unless said) | first report | exit |
|---|---|---|
| PL-1 every second-reading piece uncounted | outside the class 6 578 (`F:-/a/a/:xarr` `L`→`a2`, my arithmetic 212 194 over); R6 82; R5 2 414 | 1 |
| PL-2 second reading dropped | outside the class 37 554; `C:w5a:obj` main `X X X X` → `a2 U U B` (looser than main); prefix 2 616 | 1 |
| PL-3 guard never denying | outside the class 114 213 (built families `L`→`a2`) | 1 |
| PL-4 scan A's targets not pushed | **looser than `5cab5e4` 114 313**; outside 133 221 | 1 |
| PL-5 = M-2 substring | outside 6 578; R6 82 | 1 |
| PL-6 = M-6 | seed 1: no row reaches it (search: 0 of 3 389 non-string rows have a bracketed scan-A piece the second reading re-spells); **with my two added row kinds (156 rows): outside 550, R6 5** | 0 / **1** |
| DF-1 `red_fetch_brackets_refused` | R5 only (2 417): 0 looser, 0 outside; F-1 class 0/50 = `cd7b6fd` ("F-1 not fixed") | 1 (different fault) |
| DF-2 = M-3 | as DF-1 | 1 (different fault) |

## (B) The seat's claims, re-made
| claim | STATUS | mine | |
|---|---|---|---|
| C-1 cut, base = `4b1a942` crate, no upstream | :3-10 | crate/docs blobs equal; `ls-remote` as stated | same |
| C-2 repro rows at main | :21-37 | 13/13 equal the check's `repro.txt` (8 002 / 8 014 / 8 013 / 4 012 …) | same |
| C-3 per-window split; 137/341 not re-spellings | :43-49 | split counts in my outputs; the number pairs' counted 6 972 = 4 654 + 2 318 holds by my arithmetic (R5) | same in substance (not re-tabled per window) |
| C-4 W-2 / kind K | :52-63 | 1 370 / 208 739 (596, 177 310, max 594); 996 / 213 053 (845, 177 663, max 420) | same |
| C-5 criterion (i) | :103 | 10 class rows × 5 lists 50/50 = `cd7b6fd`; late 190/190 `X X X X` | same |
| C-6 criterion (ii) | :104 | my 128 rows behind `x[` + families: 0 cells outside the class; 10 admitted, all admitted at main | same |
| C-7 the bound | :114, :150 | R6 on every row of both seeds; largest checked 15 049 ≤ 2 × counted | same |
| C-8 A1, A4 fail | :104, :145-148 | READ; PL-1 re-makes A1's failure, PL-2 the reading `cd7b6fd` loses | same |
| C-9 final differential | :232-237 | NOT re-run on the seat's harness; (A) replaces it | — |
| C-10 four plants fail | :239-243 | PL-1..PL-4 each exit 1 | same |
| C-11 (iv)(a) worst +52.0 outside K1max | :115 | +46.7 LONG / +27.0 default (1 834 rows) | different figure (time), same finding |
| C-12 worst built +821.2 over main | :150 | seat's row +797.8 … +805.0; **my rows +1 392 / +1 579** | different (Minor m-1) |
| C-13 string 190 at main 663 / 237; non-string 90 460 / 166 | :113, :152 | 648 / 232; 444 / 162 | same in substance |
| C-14 red script | :185-188 | 83 RED OK, 38 lines 304 passed 0 failed, new row red on `T29-BRACKET: object of pairs: B work` | same |
| C-15 must-fires | :124-129 | A1 `T29-HIDDEN: array: B work`; MS3, MS8 `T29-FAMILY: words x<i>{…}` + `T29-THREE`; MS0 `T29-FAMILY: one-character stems`; MB2 `T29-INNER: {"text":"read [.env] now"}` | same |
| C-16 neighbour / opposite case | :130 | as stated; under `red_fetch_array_glued` also `bracketed_name_in_a_string_value_is_read` red (3 red, not 2) | same in substance (Note) |
| C-17 red at the base | :131 | with MY shim: red `:1390 T29-BRACKET: object of pairs: B work` | same |
| C-18 7 (c) | :161-171 | t29 16 (both places), t28 8, t25 19, t12 4, t21 19, t14 10 | same |
| C-19 invariants | :174-179 | (H) | same |
| C-20 byte scan | :182-183 | 0 identifying new hits (G) | same |
| C-21 fmt, clippy | :190-191 | rc 0 both (empty target) | same |
| C-22 R-a, R-e rows | :82-95, :263 | 7 432 / 6 800 / 5 400 / 5 100 / 4 047; R-e answers as the entry | same |
| C-23 one-stem family through MCP/untaught `a3 r r b` | :132 | my rows: `a2 U U B` (WebSearch, Agent, WebFetch, …), `a3 r r b` MCP / untaught | same |

## (F) The closed mutant list
| mutant | t29 / lib / t28 | first red on its own assertion | input that loosens | rating |
|---|---|---|---|---|
| M-1 `last_window` never updated | 16 / 19 / 8 ok | **survives** | `K-M1:20:92`, `K-M1:10:100` admitted (head `L`) | **NO GO (e)** |
| M-2 substring match | t29 2 failed | `:1468 T29-HIDDEN: array: B work` (1370,false)≠(8174,true) | — | guarded |
| M-3 no bracket removal | t29 1 failed | `:1390 T29-BRACKET: object of pairs: B work` (8002,true) | refuses more | Note (DF-2) |
| M-4 `[` only | 1 failed | same assert (8011,true) | refuses more | Note |
| M-5 `]` only | 1 failed | same assert (8017,true) | refuses more | Note |
| M-6 scan A seeds the set | 16 / 19 / 8 ok | **survives** | `K-M6:40:88`, `K-M6:20:100` admitted (head `L`) | **NO GO (e)** |
| M-7 `collecting` dropped | survives | — | equivalent: harness output byte-equal to the head on 729 rows | not a gap |
| M-8 b_off filter dropped | survives | red row by hand still red (`:189 T29-VISIBLE …`, `:373 T29-PROP …`) | — | Note |
| M-9 main's wiring | t29 1 failed | `:1396 T29-BRACKET: object of pairs: admitted, got L L L L` (cols assert; B-work assert did not fire) | refuses more | Note (W-5) |
Nothing dropped.

## (T) The fold cost (release, interleaved X Y X Y, smallest of five, three lists)
| row | list | `5cab5e4` ms | main ms | head ms | head − main | A/A spread of the row (head−head) | answers b5 / main / head |
|---|---|---|---|---|---|---|---|
| T-1 seat's string, 190 fold chars `@` | LONG | 0.05 | 648.4 | 659.8 | (4 runs) +11.4 +0.5 −4.0 +4.9 | −9.9 … +8.6 | admitted ×3 |
| same | default | 0.04 | 231.8 | 233.1 | +1.3 +0.4 −3.8 −0.6 | −1.1 … +1.4 | admitted ×3 |
| T-2 seat's `["[…]"]` 90 | LONG | 0.05 | 443.9 | 451.6 | +7.7 +0.0 −1.4 −0.6 | −2.5 … +1.5 | admitted ×3 |
| T-3 seat's `["[…]"]` 120 | LONG | 0.05 | 0.3 (`L`) | 798.1 | +797.8 | −7.0 … +11.5 | admitted / `L` / admitted |
| same | default | 0.04 | 0.3 | 284.7 | +284.3 | −2.0 … +3.0 | |
| mine `T3` 120 (another character order) | LONG | 0.05 | 0.3 | 805.3 | +805.0 | −5.3 … +12.1 | |
| **generated `c4:1136` (13 711 units)** | LONG / default | 0.05 / 0.04 | 0.4 / 0.4 | **1 392.8 / 499.5** | +1 392.4 / +499.1 | −17.1 … +7.7 / −6.8 … +1.0 | `X X X X` (LONG lists its name) / admitted |
| **generated `c4:831` (15 049 units)** | LONG / default | 0.06 / 0.04 | 0.4 / 0.4 | **1 579.4 / 565.4** | +1 579.0 / +565.0 | −19.5 … +5.4 / −4.2 … +4.4 | `X X X X` (a listed name in it) |
| T-4 F-1 object / pairs / 236 tokens | LONG | 0.06-0.08 | 0.3-0.4 (`L`) | 7.6 / 7.4 / 36.8 | +7.0 … +36.3 | ±0.5 | admitted |
| T-4 string control 236 | LONG | 0.06 | 19.4 | 19.3 | −0.4 … +0.1 | −0.2 … +0.3 | admitted |
| K1max CJK / fold (string) | LONG | 10.9 | 81.6 / 91.8 | 82.3 / 91.4 | within A/A on repeat | | `a2 r r b` |
| spin control (5 ms on Y) | all | | | | +1.9 … +13.5 | | |
Time per checked unit (LONG, head): 0.07-0.105 ms. T-5 ordinary corpus (1 834 rows): worst over `5cab5e4` outside the K1max rows +46.7 ms LONG / +27.0 default; head − main −3.1 … +2.0 ms; 0 cells over +60 at the head and not at main.
**CHECK-RULING 3:** (i) no row breaks the structural bound; (iii) 0 cells; (ii) on four repeated main-vs-head runs, 20 of 22 cells (rows admitted at main, default and LONG) are within the pooled A/A spread and 2 are beyond it at the edge (`T1:cp:str190` default +1.3 … +5.4 against A/A max +1.2; `T1:long:str190` LONG +3.2 … +8.6 against +3.0); the first run's K1max gaps did not repeat. I do not count it as a stop (see "Findings against the coordinator's rulings"). **T-1's head time equals main's within about 1 %.**

## (E) The words
| file:line | sentence (short) | evidence | verdict |
|---|---|---|---|
| S-1 `docs/POLICY.md:162` | a non-string prompt read as the first 1 200 characters of its canonical JSON, then a second time with `[`/`]` as blanks | `action.rs:520-541` | true |
| S-1 | a re-spelling "is checked and not counted again against the second scan's bound" | `shell/mod.rs:136-142`, `:536-541`; R5 on every row | true |
| S-1 | "… are checked at 6 972, 7 076 and 4 035 units" | my rows: counted 6 972 / 7 076 / 4 035; checked in all 9 340 / 10 787 / 8 047 | true as counted units in its context (the bound); a reader may take them as all the work: **Note n-1** (say "counted at") |
| S-1 | "so a built word hidden behind a bracket (`["x[-/a/a/…"]`) is denied as too large" | the 15 bounds-row families behind `x[` at full size: `L L L L` (array, object, before each word); cut brace spellings and the one-stem family behind `x[` admitted, as unhidden and at main | true for the built words of the bounds row; general wording: **Note n-2** |
| S-2, S-3 `action.rs:514-518`, `:533-537` | E-2 and m-3 comments | code at `:519-541`, `:575-584` | true |
| S-4 `Sink::respelled` | "the pieces B counted in the prompt's canonical window" | `:538` `scan.pieces[last_window..]` (new pieces of the last window, each counted) | true |
| S-5 `add_piece` | "a re-spelling … is collected, pushed and checked; its work is not added" | `:137-142` | true |
| S-6 `SHORT_CHARS` | 2 refused, three-character refused, one-stem admitted 4 336, 3 → 4 135, 8 admits the bounds row's spelling | my rows; MS3 4 135 admitted; MS8 3 983 admitted | true |
| S-7 `scan_free_text` | "in the normal build … no piece of scan B holds `\`" | `ESCAPES_BLANKED` is true in the normal build | true (scoped) |
| S-8 `scan_free_text_unbracketed` | "the work checked in one call is at most twice its counted work" | my proof (stripping `[`/`]` never raises `piece_work`; each uncounted piece re-spells a distinct counted canonical piece) and R6 on every row | true **for the head's code**; its guard is untested (M-1, M-6) |
| S-9 `t29::b_scan` | models a string prompt only | `:148` `as_str` | true |
| S-10 `fetch_b` | "as `classify` wires it" | true at the head; its literals cannot follow `classify` (M-9) | **Note n-3** |
| S-11 `bracketed_rows`, `bracket_boundary` | the three F-1 shapes; the bracket-dense boundary | my rows 7 076 / 6 972 / 4 035; boundary 8 000 admitted, 8 001 refused (7 neighbours as expected) | true |
| S-12 … S-16 the five tests' doc comments | as their asserts | runs above; `built_families_stay_refused`: "admitted through every tool at its measured work" — the work is measured through `WebSearch` only | true; **Note n-4** for that phrase |
| S-17 BACKLOG Part A `[x]` | 8 002 / 8 014 / 8 013 at main; 7 076 / 6 972 / 4 035 at the head; `["x[-/a/a/…"]` 8 174; "slowest built non-string prompt found … 811 to 821 ms" | first three: my figures equal; the time: my re-timing 798-805 ms; slower rows exist (1 393 / 1 579 ms) | true except the cost line: **Minor m-1** |
| S-18 B-2 line | +85.0 / +77.1 ms | mine +79.4 / +71.1 (head), +77.9 / +69.1 (main), LONG, vs `5cab5e4`: fold above CJK holds | same finding, figures vary by run: Note |
| S-19 B-4 line | +17.7, +5.1, +44.8 ms and 61 debug cells, as the check's | second verdict `:96`, `:233` | true |
| S-20 R-a entry | 7 432 … 4 047; "each admitted … with ` .env ` late denied" | my rows | true |
| S-21 R-e entry | answers per working folder | my rows (20 cells per folder) | true |
| S-22 n-1 correction | `:116` / `:117` and the `grep -m1` line | red script at both SHAs | true; omits the `head -5` pipe at `:120`/`:121`: **Note n-5** |
| S-23 fold entry | figures of the string and non-string rows at main; "POLICY-C's slowest built row … 811 to 822 ms at the POLICY-C head"; "built shapes, not ordinary text" with +52.0 / +77.8-81.2 | string 648 / 232 ms, non-string 444 / 162 (mine); the head row 798-805 ms; **slower built rows exist (1.39 / 1.58 s LONG)**; ordinary rows +46.7 outside K1max | **Minor m-1** (the worst understated about 2×); the rest true in substance |
| S-24 m-4 correction | 190 pieces decide slower than 161 + 1 024 | 648 ms against 89-92 ms | true |
| S-25 four commit messages | as the diff | (H), (F) | true |
| S-26 crate `Cargo.toml` comment, red row text | re-spellings counted twice under the feature | DF-1: work = plain count, F-1 rows `L` | true |
Absolute words by program over added lines ("never", "every", "only", "always", "all", "none", "as before", "at most"): 24 hits; each in a space the code or a run covers (the table above), or an identifier (`None`). Ruling names: "the owner's ruling (CLARIFICATIONS C-27)" and "the coordinator's ruling" only; 0 card ids. **No sentence about what is checked, admitted or refused is wider than the code or my runs: no NO GO of kind (d).**

## (G) Names — PASS
112 words, 604 spellings (owner, account, mail, seat names, drive/workspace/home path, hosts, 95 client and project folder names), over the 7 files whole and 4 messages: 13 NEW hits, all generic folder words (`debug`, `docs`, `POLICY`, `New`, and `Claude` in each `Co-Authored-By` trailer); 0 with the identifying words alone. Controls found (planted line, planted UTF-16LE binary). Card ids 0 (control: 5 ids in the base BACKLOG).

## (P) Both places — PASS
`t29_free_text` at the head: `/private/tmp`: `test result: ok. 16 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 146.55s`; project volume: `test result: ok. 16 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 155.86s`.

## Findings against the lane
**NO GO reasons (a closed fix list for the build seat):**
1. **Blocker, kind (e): M-1 unguarded.** `crates/coagent-policy/src/shell/mod.rs:530` (`last_window = scan.pieces.len();`): deleting it leaves every committed test green, and the call `K-M1:20:92` (URL `https://example.com/ ` + 165 two-letter words + 20 tokens `[q<i>/a/a/a/a/a/a/a/a]` that scan B reads in the URL window; prompt `["x[q0/a/a/a/a/a/a/a/a x[q1/… … -/a/a/…"]` with 92 `/a`) is then admitted (`a2 r r b`, 7 509 counted units) where the head refuses it (`L L L L`, 8 003). Reproduction: `python3 -B coagent/tools/tmp/qpc/81eead/h/mk_rows_m16.py <out>`, row `K-M1:20:92`, through the head and `W/diffs/M1.diff`. **Fix in words:** a `t29` test row of this kind (a web fetch whose URL, after scan A's 161 pieces, holds bracketed words that the prompt hides behind `x[`), asserting `L L L L` and its B work as a literal; with M-1 planted it must turn red on its own tag.
2. **Blocker, kind (e): M-6 unguarded.** `crates/coagent-policy/src/shell/mod.rs:538` (`sink.respelled = scan.pieces[last_window..]`): seeding it with scan A's pieces as well (`already.iter().chain(…)`) leaves every committed test green, and `K-M6:40:88` (URL: 40 tokens `[v<i>/a/a/a/a/a/a/a/a]` inside scan A's share; prompt `["x[v0/… x[v1/… … -/a/a/…"]` with 88 `/a`) is then admitted (`a2 r r b`, 6 979 counted + 6 930 never counted) where the head refuses it (`L L L L`, 8 019). **Fix in words:** a `t29` test row of this kind asserting `L L L L` with its literal B work; with M-6 planted it must turn red on its own tag. (Both rows exercise `fetch_b` with a URL other than `https://example.com/`, so `fetch_b` must take the URL from the input, as it does.)
Both: a red-row-free change (tests only, no answer changes). Kind (e), 2 of at most 3.

**Minor**
- m-1 `BACKLOG.md` (the fold entry, `827cc93`, and the Part A `[x]` entry's cost line): "POLICY-C's slowest built row … 811 to 822 ms" / "the slowest built non-string prompt found … 811 to 821 ms" are scratch-tree figures and not the worst: at the head two generated lists of fold-to-three-or-more characters (`c4:1136`, `c4:831`, 418 and 428 canonical characters) check 13 711 and 15 049 units and decide in 1 393 / 1 579 ms with the longer list (500 / 565 ms default); the seat's row re-timed at the head 798-805 ms. Reproduction: `W/h/mk_rows_time.py` rows 6-7 with `W/h/time_drive.py`. Fix in words: one dated correction line with the measured worst, by the next lane (append only).

**Notes**
- n-1 `docs/POLICY.md:162` "checked at 6 972, 7 076 and 4 035 units": counted units (9 340, 10 787, 8 047 checked in all); "counted at" would say it.
- n-2 `docs/POLICY.md:162` "a built word hidden behind a bracket … is denied": true for the bounds row's built words; cut or one-stem spellings behind `x[` are admitted as they are unhidden.
- n-3 `t29::fetch_b` (W-5, FC-6): its literals cannot see `classify`'s wiring (M-9 caught by the answers only).
- n-4 `t29::built_families_stay_refused` doc: "admitted through every tool at its measured work": measured through `WebSearch` only.
- n-5 the n-1 correction line omits the `head -5` pipe (`red-controls.sh:120` / `:121`).
- n-6 M-8: under `red_free_text_b_off` with the filter dropped, the red control would still read a non-string prompt's second reading; its red rows stay red (they use string texts).
- n-7 C-16: under `red_fetch_array_glued`, three tests go red (also `bracketed_name_in_a_string_value_is_read`), not two.
- n-8 the seat's own slips (W-9), and its targets moved under `/private/tmp` (FC-4): records only.

## Findings against the coordinator's rulings
- FC-1 confirmed: the lane brief named no mutant list for its check (W-11). And by run: its A.4 asked rows "near the guard" but none whose URL holds bracketed words, so the two new branches the NO GO names were left without a test by the order itself.
- FC-2 confirmed (the figures are STATUS's, :113, :115, :150, :271).
- FC-3 confirmed by my rows: the K1max piece-count rows are over +60 ms against `5cab5e4` at main already (13 cells LONG), so lane criterion (iv)(a) as written could not be met by any tree; CHECK-RULING 3 (iii) is met (0 cells).
- FC-4 confirmed (the seat's targets under its session scratchpad; I touched none).
- FC-5 READ, not re-made per window (W-3 in part wrong, as the seat said).
- FC-6 confirmed by M-9 (Note n-3).
- **CHECK-RULING 3 (ii)**: as worded ("slower … beyond that row's own A/A spread") it cannot separate a ~1 % run-to-run or code-layout effect from a real cost: same-source builds from another folder are byte-identical, so no cross-build control exists, and on four repeats 2 of 22 cells sit 0.1-0.2 ms beyond the pooled A/A spread on 200-570 ms rows (20 within). I did not count it as a stop. **The coordinator's to rule:** if she reads the 2 cells literally, it is a third stop reason (no fix the lane can make short of reverting the refactor of `scan_window`).
- Lane brief RULING 3 (A6 picked on its table): A6 meets (i)-(iii) and (v) by my runs; its (iv)(b) worst built increase was +821 ms in the table, +1 579 ms by mine; no other candidate was rebuilt (CHECK-RULING 6), so whether the pick would change is not known; A3 admits a superset (READ).
- ADDENDUM-1 confirmed (one entry, records only); ADDENDUM-2 (my `B` under `/private/tmp` by my own brief's section 2).

## For the owner, in plain words
- A web fetch instruction written as a JSON list or object full of brackets (200 number pairs, an object of `[0,1] [1,2] …`, 236 bracketed tokens) is now checked and answered as your settings say (`a2 U U B`), where the last version refused it as too large; a file on your exclusion list named inside it is still refused (190 of 190 measured cells).
- What stays refused: every built shape of the policy document, also when hidden inside such a list (`["x[-/a/a/…"]`: refused, 8 174 units).
- Terminal commands: nothing changed (5 127 command rows over two runs answer exactly as before).
- What a built instruction now costs on the release build: the worst I could make is checked in about half a second with the default list and about 1.4 to 1.6 seconds with a long exclusion list (before this lane it was refused at once); a plain-text instruction of the same kind already took about 0.65 seconds before this lane. It is merged only after two small tests are added (two loopholes in the new code that no test watches today).

## What was NOT checked
- `scripts/check.sh` (the coordinator's merge check); a real session; Windows.
- The whole suite on the M-1 and M-6 copies (my runs: t29, unit tests, t28; a `grep` of every test file finds no web fetch URL holding `[`, so no test can see them).
- The seat's scratch-tree figures I did not re-make: A3's and A4's tables (read only), the per-window table of Item 0 (2) row by row, the debug timings of Item 0 (4) and 7 (g) (I timed release only), the seat's 146-row file as a file (my own rows stand for it), the kana rows of R-a (my kana rows were built wrongly).
- Nothing of the closed mutant list was dropped.
- `B` (`/private/tmp/qpc-81eead`) holds the fetch-only repository, the trees and copies' sources, the clean clones, the rows, the outputs and logs: 10 GB (`du -sh`); my eleven cargo target directories there were removed by the DISK rule (STATUS); outputs' sha256 in `gate_policy_c_tests/outputs_sha256.txt`.
