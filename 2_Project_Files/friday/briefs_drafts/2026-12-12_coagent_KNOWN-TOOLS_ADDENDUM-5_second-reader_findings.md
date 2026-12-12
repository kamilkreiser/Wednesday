# KNOWN-TOOLS ADDENDUM-5: second reader's findings

Second reader for Friday, 2026-12-12 (`date` reads: start 14:43:58, ls-remote 14:48:12, FINAL 14:50:00, this file 14:52:32). Lane worktree `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools'`: `rev-parse HEAD` = `ecf58203a9d887c7226af1b61e6eb6aed490c6a5` (N4), branch `known-tools`; every code line below was printed from the worktree files at that head (no diff against HEAD in the worktree) or by `git show "${N4}:<path>"`. Read only: nothing built, no test run, no git write verb. Simulations in scratch `/private/tmp/claude-501/s/468708566208/scratchpad/kt5/` (`check1.py`, `check2.py`, `check3.py`, `make_final.py`, `sim/`).

Output: `2026-12-12_coagent_KNOWN-TOOLS_ADDENDUM-5_words-limit_FINAL.md` (194 lines, 32 046 bytes), generated from the DRAFT by `make_final.py` (each replacement asserted to occur once; the heredoc bodies of the FINAL compared with the simulated files: equal).

**Told by Friday (message received during the read, before the FINAL was written):** origin main moved at 14:48:48 from `1d4f136d…` to `7034b233cfd781eec5802c97550e67fd95d0bacb` (SCANNER-WIRE). My own `ls-remote` at 14:48:12 still printed main `1d4f136d…`, known-tools `ecf58203…`. The order states main's SHA as a fact only as `MN`, "the main you took in under ADDENDUM-4" (a historical fact, true) and in the Scope control's `diff MN N4` (historical commits, still valid). The order has NO merge-in (departure (1): main not `MN` → written down, go on; start row of the table says the same). So nothing changed for the move; the ls-remote token stays a token.

## Findings

### Blocker
- **B-1. The draft leaves §8 saying "of a field" while the five places cite §8** (DRAFT :175 "§8 (`:662`) is not touched"). Friday's answer 2 makes it Item B. The drafter's pair (notes :66) was itself wider/narrower than the code: (a) it omits `Monitor`'s WebSocket `ws.url`, a third field window (`action.rs:413-421`, pushed as `Target::Url`, read at `:599`, cut at `:607`); (b) unscoped, "Text after the first 1 200 characters of the input's canonical JSON: not checked against the exclusions" is false for a call whose `command` field is also read as a command (`mcp__` with `command` `:500-512`, `other_or_command` `:286-291`): a name in that command past character 1 200 is still checked as a command word (`engine.rs:415-428`, `Mentioned`). Repair: Item B written with "a window", "by these scans", and the windows listed tool by tool with code lines (table below). In FINAL.

### Major
- **M-1. Line D and every POLICY figure change with Item B.** POLICY after: `7527e1e7b7d5c66a3631041400cc27f81e00d326`, 987 lines, 89 369 bytes (swap p5 `89056 89369`); line D gains "; §8's bounds row, which said "of a field", now names its windows": 775 bytes, blob `bfb55d4fc0dcd73d5f766a5be5a330fc63e32464`; BACKLOG after `e5dd0ce12d2dd627417bab6bbb2bb966f036b302`, 2 492 lines, 480 906 bytes, prefix 480 131 unchanged. Count script gains `old_b`/`new_b`. All RAN (Python blob ids, controls = `git rev-parse` of N4's three blobs: `b99b018f`, `a4beaac2`, `a3051b3e`, equal) and `git hash-object --no-filters` over the simulated files (equal). `.gitattributes` at N4 is `* text=auto eol=lf`; the files are LF, so the worktree `hash-object` should equal (REASONED).
- **M-2. "The uncut input feeds only the hash, the sandbox flag and the card's display"** (DRAFT :19) omits the owner facts (`owner_mode.rs:88-92`, reads `input.tool_input` uncut) and the command-field test (`action.rs:497`). Repair: "Against the exclusions nothing reads the uncut input: it feeds …" with both added.
- **M-3. The FOR THE RE-CHECK BRIEF section was in the order.** Friday's answer 6: a note for the next check's drafter, not the order. Cut from FINAL; moved below.

### Minor
- **m-1.** Q15's definition said "count … other than named, twice", but the count step STOPs at once (table row "A count"). Reworded: "a size or hash other than named, twice; a count other than named, or its control silent, once".
- **m-2.** Table cells (c) and (d) said the matcher/`glob.rs` were not read. I read `rules.rs:200-347` and `glob.rs:1-235` (answer 4). Cells now cite `rules.rs:308-330`, `glob.rs:179-231`, `:146-170`; still "not claimed" by the clause.
- **m-3.** Tests sentence "held as often": with Item B the tool names `WebFetch`, `ExitPlanMode`, `prompt` occur more often (t21 11, t25 23 literals with a changed count); the tests use `contains`, so the claim is reworded to "still held, 0 lost" (RAN; control: altered `35. In the owner's ALLOW,` reported lost).
- **m-4.** §11's bullet (`POLICY.md:873`) does not say "no string `command` field" as §3's row, §3a and `known.rs` do; with a command field the new "text after those characters is not checked" would not hold for that case. Pre-existing scope of the bullet; not changed (question Q-A).
- **m-5 (for §8, not this order).** §8's glue list says "brackets" are glue; `(` `)` `{` `}` are in `SPLIT` (`shell/mod.rs:167`), so `(.env)` makes the piece `.env` and is denied under `**/.env*`. Only `[ ]` glue. Record for a later lane.
- **m-6.** Width: §8's row is 2 350 characters at N4 (awk `length` prints 2 376 bytes), 2 661 after; the FINAL says "2 350 → 2 661 characters".

## Changed sentences (old → new), FINAL against DRAFT
1. Line 1 "…the excluded-name clause your ADDENDUM-4 words carry." → "…carry, and the windows of §8's bounds row."
2. STATUS heading: adds "; §8 names its windows".
3. Q15 definition (m-1).
4. Why: adds "§8's bounds row, which the clause cites and which says the limit is "of a field", names its windows (Item B);".
5. Code tag: adds "re-read by the second reader at `N4`".
6. "The uncut input feeds only …" → M-2 wording.
7. After "§8 … names this "a word of its own".": new sentences on `first_hit` and the meaning of "excluded name" (lines cited).
8. Table row (c) and row (d): matcher lines in place of "not read"; (d) states `.env.` and `(.env)` from code.
9. "## Item A. The words" → "## Item A. The five places (…, with Item B)".
10. NEW section "## Item B (same commit). §8's closing words name the windows" with the code lines and the new words.
11. "eight text files" → "ten"; p5_old/p5_new heredocs added; wc -c list adds 87, 400; swap order p1, p2, p3, p5, then p4; bytes add `89056 89369`; POLICY hash/size (M-1).
12. Line D gains its §8 clause; its proofs (M-1).
13. `kt5_count.py` gains `old_b`/`new_b`; control and after figures (M-1).
14. Tests: adds the §8 no-pin grep; "held as often" → "still held, 0 lost" (m-3).
15. Commit message adds "; §8 names its windows".
16. Scope: allowed old lines add 662.
17. Closing (d): adds §8's row keeps its old "every".
18. NOT DO: "§8 … is not touched" → "In §8 no word changes but the row's closing sentence (Item B)".
19. FOR THE RE-CHECK BRIEF section cut (M-3).

## Tokens left unfilled
- `<LS-REMOTE: … printed `<main sha>` for main and `<known-tools sha>` for `known-tools` at <hh:mm:ss> [RAN by Friday]>` (Names line). Fill at issue (answer 1). Main is now `7034b233…` per Friday.
- Line 1 carries no clock in the draft (date only, ADDENDUM-4's form, drafter Q1); none added.
- Seat placeholders (not issue tokens): `<kt5>`, `<6 hex>`, `<wt>`, `<tools>`, `<step>`, `<what differs>`, `<path>`, `<n>`, `<W5's full SHA>`.

## Check 1. Class by mode, with the deciding line

### The five-place clause (peer reads `inbox_read`/`wait`, no string `command` field)
Arm `action.rs:518-519`, `:537` targets `[Tool, Raw]`; window = canonical JSON of the whole input `:318-322` (`hash.rs:9-40`: keys sorted `:26-27` byte order by `String` `Ord`, recursive `:35`, strings by `serde_json::to_string` `:14`, `:33`); cut `:607`; scan A `:608` (`shell/mod.rs:58-104`, `:171-201`), scan B `:619`, `:629-635` (`shell/mod.rs:465-601`); B over bound → `over` (`:546`) → oversize `:661` → deny `engine.rs:772-775`.

| position | both-agree | owner's ALLOW | no mode (not claimed by the clause) |
|---|---|---|---|
| (a) word of its own inside chars 0-1199 | DENY Excluded `engine.rs:419-420`, `:788-798` (`decide_core` shared, `:689-697`) | same lines (`:706-721` → `decide_core`) | same lines (`:682-684`) |
| (a) with B over its bound | DENY TooLargeToCheck `:772-775` | same | same |
| (b) wholly at 1200+ | no piece (`:607`); [7c] `refused_class` none (`:1080-1111`; InText out of `unresolved` `:1082`; `words` at `:1108` UNREAD in body) → ALLOW `:944-949` | ALLOW `:967-976` (owner facts false, `owner_mode.rs:88-92`) | ASK `:867-868` (T3 `engine.rs:592-601`) |
| (c) straddling 1200 | prefix is the piece; DENY if `first_hit` matches it (`rules.rs:308-330`, `glob.rs:179-231`, `:146-170`), else as (b) | same | DENY or ASK |
| (d) glued, inside | piece as written (`shell/mod.rs:167`, `:182`); `.env.` matches `**/.env*` (`*` takes `.`), not `**/.env` | same | same |
| (e) key order | the sorted position decides (`hash.rs:26-27`) | same | same |
| "excluded name" | a piece `first_hit` matches: InText `Mode::Shell{ancestor:false}` or Exact if globby (`engine.rs:411-419`); raw spelling vs `**/<tail>` (`rules.rs:320-327`), lexical vs pattern (`:332-334`); grant exclusions too (`engine.rs:373-377`) | same | same |
Steps [1]-[3] (`engine.rs:755-770`) deny first in every view (still "denied").

### Item B (§8's closing words), per tool class (mode-independent: the cut is in `classify`, before any mode)
| class | window | line |
|---|---|---|
| peer reads (no command) | canonical JSON, whole input | `action.rs:537`, `:318-322` |
| other `mcp__` (no command) | same | `:537` |
| `mcp__` with `command` | same, plus command scanned as a command (outside "these scans") | `:509-512` |
| `share`/`send` | same | `:466-472` |
| `ExitPlanMode` | same | `:439-443` |
| `ExitWorktree`, `Agent`/`Task`, any other name (with or without `command`) | same (+ command as command) | `:447-461`, `:544-550`, `:286-293` |
| `WebSearch` | canonical JSON, whole input (Query) | `:433-437` |
| `WebFetch` URL | the `url` string | `:428-431` |
| `WebFetch` prompt | first 1 200 chars of the value (string) or of its canonical JSON; scan B | `:571-583`, `:589-593`, `:623` |
| `Monitor` `ws.url` | the URL string | `:413-421` |
| `Read`, `NotebookRead`, `LS`, `Glob`, `Grep`, `Edit`/`Write`/`MultiEdit`/`NotebookEdit` | none (paths) | `:330-398` |
| `Bash`, `PowerShell`, `Monitor` `command` | none (command scan) | `:399-412`; bodies `:794-880` UNREAD |
Proof no other window: `grep` over `src/` at N4: `Target::Raw/Url/Query` constructed at `action.rs:320`, `:418`, `:431`, `:435` only (control: the reads at `:597-599` and `engine.rs` hits printed).

## Check 2. Drafter vs first reader
- WebSearch: **drafter right.** `action.rs:433-437` `Target::Query { text: canonical_input.clone() }`; read at `:598`, cut `:607`. The reader did not deny it; it only covered peer reads.
- Glued `.env.`: **drafter right.** `.` is not in `SPLIT` (`shell/mod.rs:167`), scan B splits words at blanks/controls (`:559`) then the same `scan_one`; `.env.` is a piece and `glob.rs` `wild_match` (`:146-170`) lets `.env*` match it. The reader's "such a name … is not denied either" (findings :88) is wrong under `**/.env*`, and its `(.env)` example is wrong too (`(` `)` split, m-5).

## Check 3. Pairs
p1-p4 old taken by line range equal the draft's, each count 1 / new 0 (RAN); p5 old count 1, new 0, control (first 40 bytes) 1. Swaps, sizes, hashes as in M-1. BACKLOG: appended. Rule quoted, lane brief :111 "`BACKLOG.md` (appended only, both sides kept at a merge)"; :56 "(append-only; found by words)"; :156 "the base file a byte prefix of the head file (by program)". `BACKLOG.md:2481` not edited; prefix check RAN true.

## Check 4. Pinned tests
`t12_docs` (`:12-44` §3a rows from `KNOWN_TOOLS`, row count of `| \`` lines in §3a 24 → 24, the red-card sentence 1 → 1; `:47-64` pattern cells, not in any edited span; `:67-82` `\n{i}. **` steps unchanged; `:86-100` unchanged). `t21::the_word_list_and_the_steps_are_documented` (`:399-425`: §4 row from the constant, `7c`/`7d` markers 1 → 1). `t25::docs_name_the_owner_origin` (`:706-757`): all 225 held literals still held, incl. `:738` (in §8's row, before the swapped tail). No test edit needed; brief OWNED covers `docs/POLICY.md`. Other docs-mentioning tests (`q01:424`, `t14:264`, `t29`, `t30:806`) are comments; they do not read the file (git grep hit list).

## Check 5. Read-only literals run at N4
- `git ls-remote origin main known-tools` (14:48:12): main `1d4f136d…`, known-tools `ecf58203…` (as named; main has since moved, Friday).
- `rev-parse HEAD` `ecf58203…`; `--abbrev-ref HEAD` `known-tools`: as expected.
- `git grep -n -F -e 'excluded name in the input is denied' N4`: exactly `BACKLOG.md:2481`, `known.rs:109`, `POLICY.md:165`, `:268`, `:876`: as stated.
- Scope control `git diff -U0 MN N4 -- action.rs`: 101 `+`/`-` lines not doc comments: fires as required.
- `merge-base MN N4` = MN.
- Q15-Q19 over brief, ADDENDUM-1..4, STATUS: 0 each (controls Q1-Q14: 15, 0, 39, 11, 86, 10; ADDENDUM-1 has none). STATUS last lines: `Head SHA: ecf58203…` / `READY FOR QA KNOWN-TOOLS`.
- NOT RUN: `git status --porcelain` (forbidden to me), `ls /private/tmp`, `mkdir`, the heredoc command, swaps on the worktree, `hash-object` in the worktree, `cmp`/`head`/`tail` on the worktree file (after-state only; simulated instead), every cargo line, `diff N4 HEAD`/`rev-list` (need W5), push.

## Check 6. STOP labels and outcomes
Q15/Q16 unused before (above). Each table row has exclusive results; the only overlap found was Q15's "twice" vs the count row (m-1, fixed). Item B's swap falls under "A files and swaps".

## NOT CHECKED
- `refused_class`'s `words` (`engine.rs:~1040-1065`) and `has` bodies: the (b) ALLOW cells rest on the reader's trace there; the clause does not claim (b) "allowed", only the Why does.
- `classify_bash`, `classify_powershell`, `shell_execute`, `unknown_shell` bodies (`action.rs:257-275`, `:794-880`): Item B claims nothing of them.
- `patterns.rs` default exclusions; `lenient_words`/`zip_braces`/`decode_ansi_c` beyond printing; `serde_json` escaping.
- Fold edge cases of the by-key index (`rules.rs:33-79`) for non-ASCII names: REASONED consistent, not proven.
- Every test, build, fmt and clippy figure; git's `-U0` hunk headers.

## Notes for the third check's drafter (answer 6; formerly the order's last section)
- Re-anchor on `W5`; scope `N4 → W5` = `BACKLOG.md`, `known.rs`, `docs/POLICY.md`; `MN → W5` the lane's paths (main is now `7034b233…`: measure scope against MN, not origin main).
- Five places at W5 (simulated): §3 row `:165`, §3a `:260-275`, §11 `:875-885`, `known.rs:104-114`, line D `:2492`; §8's row `:664`.
- Measure, both mode views, bound, link open, `**/.env*` excluded, a peer read: (a) `.env` a word of its own inside the first 1 200 characters → deny; (b) wholly after → allow; (c) across the 1 200th character → report; (e) a key sorting first (`"a"`) with a 1 300-character value, `.env` in key `"b"` sent first → allow (sorted position). Also (d) `.env.` glued → deny under `**/.env*`, ask/allow under `**/.env`; and Item B: a `Monitor` `ws.url` and a `WebSearch` with `.env` past 1 200 characters → not excluded.
- `engine.rs`, `bypass.rs`, `owner_mode.rs`, `action.rs`, `glob.rs`, `rules.rs` blob-equal N4 → W5 (Scope).

## Questions for Friday (each with a recommendation)
- **Q-A (m-4).** §11's bullet lacks "no string `command` field". Add it to p3 (one more word group; new figures) or leave? **Recommend leave**: the bullet names the marked calls (`t30` rows), and a command-field call is a terminal command by §3; record it as a BACKLOG-free note for the third check.
- **Q-B (m-5).** §8's glue list ("brackets") vs `SPLIT` splitting `(` `)` `{` `}`. **Recommend** a later lane, not this round (words wider in the over-deny direction only).
- **Q-C.** Item B is long (one line of 2 661 characters). Shorter would drop the tool list and be wider again. **Recommend keep.**
