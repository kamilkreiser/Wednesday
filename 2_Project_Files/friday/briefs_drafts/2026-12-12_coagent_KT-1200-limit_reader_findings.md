VERDICT: HOLDS — at ecf58203 the clause "an excluded name in the input is denied" is false for a name placed wholly past the first 1 200 characters of the input's canonical JSON (keys sorted): in both mode views such a peer read (`inbox_read` / `wait`, no `command` field, bound session, link open, no sandbox flag, absolute cwd) is ALLOWED. Read only; nothing was built or run. Unverified items are listed in section 7.

Reader findings for Friday, 2026-12-12, on the QA-KNOWN-TOOLS-3 drafter's QUESTION 1 (drafter notes, line 30) and Friday's ruling 1 (note line 139). Repo R = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`, every line below printed by `git -C R show ecf58203:<path> | awk` (or `git grep -n` at ecf58203) and copied from that output.

## 1. The cut

- `crates/coagent-policy/src/text.rs:6` `pub const MAX_CARD_FIELD: usize = 1000;`
- `crates/coagent-policy/src/action.rs:217` `pub const MAX_FREE_TEXT_CHARS: usize = crate::text::MAX_CARD_FIELD + 200;` (so 1 200)
- `action.rs:689-690` `#[cfg(not(feature = "red_free_text_100"))]` / `const FREE_TEXT_CHECK_CHARS: usize = MAX_FREE_TEXT_CHARS;`
- What is cut, for a peer read: `action.rs:318-322` builds the canonical JSON of the WHOLE tool input (`crate::hash::canonical_json(ti, &mut canonical_input);` then `Target::Raw { input: canonical_input.clone() }`). `hash.rs:25-27` sorts object keys (`let mut keys: Vec<&String> = m.keys().collect();` / `keys.sort();`), recursively (`hash.rs:35`); strings are written by `serde_json::to_string` (`hash.rs:14`, `:33`), i.e. quoted and escaped.
- The peer-read arm keeps exactly two targets, `action.rs:537` `(Kind::Service, vec![target, raw_target])` (target = `Target::Tool`, `:486-496`). So the only free text is the Raw canonical JSON: `action.rs:594-602` collects `Target::Raw { input } => Some(input.clone())` (and Query/Url, which a peer read does not have).
- THE CUT LINE: `action.rs:607` `let bounded: String = text.chars().take(FREE_TEXT_CHECK_CHARS).collect();` Unit: Rust `char` (Unicode scalar values) of the canonical JSON text, not bytes, and counted AFTER escaping (an escaped control character counts as its escape sequence's characters).
- Which scans run on the cut text: BOTH. Scan A: `action.rs:608` `for piece in shell::scan_execute(&bounded, ShellKind::Bash)`; scan B: `action.rs:619` `windows.push((bounded, ESCAPES_BLANKED));` then `:629-635` `shell::scan_free_text_unbracketed(&windows, ...)`. No scan of any kind reads the uncut text for exclusions. Each piece becomes `Target::Path { role: PathRole::InText, ... }` (`:614-617`, `:637-640`). The `fetch_prompt` window (`:571-583`) is `None` for any tool but `WebFetch` (`:572`).
- The whole (uncut) text is used only for: the input hash (`action.rs:665` `raw_input_hash: input_hash(&input.tool_name, &input.cwd, ti),`), the sandbox flag (`action.rs:671-674`, read from `ti` directly), the owner facts (`owner_mode.rs:88-92`, from `input.tool_input` and `input.cwd`), and the card's Raw field, which `text.rs:40-48` cuts further, at 1 000 characters for display.
- The scan B bound (`MAX_FREE_PIECES` 1 024, `MAX_FREE_WORK` 8 000, `action.rs:219`, `:228`) is applied to the cut window only, so text past 1 200 also cannot trigger the "too large" deny of step [4] (`engine.rs:772-775`).

## 2. Mode x tool x position -> outcome

Modes, from the code (`engine.rs:726-729`): `ModeOrigin::BothAgree` (entry `decide_with_mode`, `engine.rs:689-697`) and `ModeOrigin::Owner` (entry `decide_with_owner_allow`, `engine.rs:706-721`); plus no mode (`decide`, `engine.rs:682-684`), which the dictated sentence does not cover but is listed for completeness.
Tools: `mcp__plugin_coagent_link__inbox_read` and `mcp__plugin_coagent_link__wait` (`action.rs:518-519`), both taking the same arm and the same lines; the two tools never differ in this table.
Assumed state for every cell: excluded list holds a pattern matching the name (e.g. `**/.env*`), session bound to the mode, link open, not stopped/paused, no `dangerouslyDisableSandbox`, absolute hook cwd, no `command` field.

| Mode | Tool | (a) name inside first 1 200 | (b) name wholly beyond 1 200 | (c) name straddling char 1 200 |
|---|---|---|---|---|
| BothAgree | inbox_read / wait | DENY Excluded: `engine.rs:419-420` sets `a.excluded`, `:788-798` returns `DenyReason::Excluded` before any mode step | ALLOW: no InText piece holds the name, `a.excluded` stays false; [5] `:788` skipped; [6] none (InText `continue` at `:430-431` precedes hard deny); [7] link open `:833` skipped; [7b] `owner_list_allows` returns None (no Command target, `:1284-1287`); [7c] `refused_class` finds nothing (`:1094-1111`; `Strict::OwnPeerRead => None` at `known.rs:126`); [7d] `shell` false (`:935`), so `:944-949` `Decision::Allow { why: AllowWhy::Bypass ...}` | Only the prefix up to char 1 200 is a piece (`action.rs:607`). DENY if the prefix alone matches an exclusion, else ALLOW by the (b) path. Whether a given prefix matches: matcher `excl_hit` / `Mode::Shell { ancestor: false }` (`engine.rs:416`, `:419`) not read |
| Owner (ALLOW) | inbox_read / wait | DENY Excluded, same lines `engine.rs:419-420`, `:788-798` (step [5] is shared code, `decide_core`) | ALLOW: as (b) above to [7c]; owner facts false (`owner_mode.rs:88-92`, `engine.rs:1068`, `:1074`); [7d] owner `!shell` true, `:967-975` `Decision::Allow { why: owner_allow_why() }` | as BothAgree (c); matcher not read |
| no mode | inbox_read / wait | DENY Excluded, `engine.rs:788-798` | ASK (T3 card): `live` None (`:753`, `:860`), `:867-868` `ask(...)`; T3 from `engine.rs:592-600` (`Strict::OwnPeerRead`) | DENY if prefix matches, else ASK; matcher not read |

Not read: `excl_hit` and the pattern matcher (`rules.rs` / `glob.rs`), `shell::scan_execute` and `shell::scan_free_text_unbracketed` piece-making (I rely on `docs/POLICY.md:662` for how pieces are cut), `BypassView::applies`.

## 3. An input built by reading (not run)

Hook input: `tool_name` `mcp__plugin_coagent_link__inbox_read` (or `__wait`), `session_id` = the bound session, `cwd` absolute (e.g. `/ws`), `tool_input`:

    {"b": ".env", "a": "<1 300 times the letter x>"}

Canonical text (`hash.rs:25-37`: keys sorted by byte order, `"a"` < `"b"`, regardless of the order sent):

    {"a":"xxxx…(1 300 x)…","b":".env"}

Positions (0-based chars): `{"a":"` is chars 0-5; the x run is 6-1305; `","b":"` is 1306-1312; `.env` is 1313-1316. Key sorting is what moves `.env` behind the padding even if the agent sends `b` first; any key that sorts before `b` with a long enough value does the same, and the gate does not check the peer read's input against a schema (the arm reads only `command_field(ti)`, `action.rs:497`).

Path, line by line:
1. `action.rs:497` no `command` field -> `:514`; `:518-526` `arm_strict = Some(Strict::OwnPeerRead)`; `:537` targets `[Tool, Raw]`.
2. `action.rs:555-563`: kind Service, `arm_strict` set -> `strict = Some(OwnPeerRead)`.
3. `action.rs:607`: `bounded` = chars 0-1199 = `{"a":"` + 1 194 x. `.env` is not in it.
4. `:608-619`: scan A and scan B run on `bounded` only: pieces are the x word and its JSON frame; no piece is `.env`. One long one-component piece: far under 8 000 units, so `b.over` false (`:661`), `oversize` None (`:642-661`; InText excluded from the TOO_LONG arm at `:656`).
5. `:671-674`: no flag -> `sandbox_disabled` false.
6. `engine.rs:772` [4] no oversize. `assess`: InText pieces do not hit the exclusion (`:419`), `continue` (`:430-431`); Tool and Raw raise T2, no reason (`:571-573`); `Kind::Service` T2 (`:583`); `Strict::OwnPeerRead` raises T3 with `reason()` None (`:592-600`, `known.rs:126`).
7. `engine.rs:788` [5] `excluded` false; `:812` [6] none; `:833` [7] link open; `:855` [7b] None (`:1284-1287`).
8. `:860-861` mode live -> `mode_steps`; `:925` `refused_class` -> None (credential/critical/mode/sandbox/share/unknown-tool/remote/teammate/worktree/privilege reasons all absent; `may_read_excluded`, `gate_read`, `later_run` false; no Command words; `unresolved` false because InText is excluded at `:1082`; `non_web_fetch` false because kind is Service, `:1088`).
9. BothAgree: `:941-949` ALLOW (Bypass). Owner: `:967-975` ALLOW (owner origin).
With the two keys swapped in name (`{"a": ".env", "b": "<1 300 x>"}`), `.env` sits at chars 6-9 and step 7 returns DENY Excluded in both views: the position, not the content, decides.

## 4. POLICY.md section 8 at the head

`docs/POLICY.md:651` `## 8. Bounds, time and the no-panic guarantee (gate M6)`. The free-text row is one line, `docs/POLICY.md:662`. Its own words on the limit (quoted from that line):
- opening cell: "free text checked against the exclusions | the 1 000 characters a card can show + 200, read twice (POLICY-B)"
- on glued names: "a name glued to other punctuation (a full stop, question mark, exclamation mark or ellipsis after an exactly listed name, brackets, stars, underscores, tildes, curly quotes, a long dash, `#`, `+`, `%`, a zero-width character) or inside Chinese or Japanese text without blanks is not a piece of its own and is not checked"
- closing words: "Text after the first 1 200 characters of a field: not checked against the exclusions |"
§3 also states it for one tool only, `docs/POLICY.md:162` (the `WebFetch` row): "its prompt's first 1 200 characters checked against the exclusions by the second free-text scan (§8), not shown on the card; the rest of the prompt not checked", and for a non-string prompt "the first 1 200 characters of its canonical JSON (keys and escapes included)".
Note: §8 says "of a field"; for the peer reads the window is the first 1 200 characters of the canonical JSON of the whole input (one Raw text), not of each field (section 1).

## 5. The five places at ecf58203

`git -C R grep -n -F -e 'excluded name in the input is denied' ecf58203` printed exactly five lines (`git grep ... | wc -l` 5):
1. `docs/POLICY.md:165` (§3 row): "... allowed in both mode views for a bound session unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; ..."
2. `docs/POLICY.md:268` (§3a, sentence 266-271): "`dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the"
3. `docs/POLICY.md:876` (§11, bullet 873-881): "excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value"
4. `crates/coagent-policy/src/known.rs:109` (doc of `Strict::OwnPeerRead`, 104-112): "/// `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the"
5. `BACKLOG.md:2481` (the N5 correction line): "... in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; ..."

Is the limit stated in the same paragraph or nearby?
- 1, §3 row 165: no. The nearest statement is the `WebFetch` row, `docs/POLICY.md:162`, three rows up, and it speaks of the fetch prompt only. Count of `1 200` in lines 150-305 of POLICY.md: 1 (that is line 162).
- 2, §3a 262-273: no (printed 262-276; no limit words).
- 3, §11 (lines 831 to end): no. `grep -o -i -c '1 200'` over §11: 0; positive control `excluded name` over the same text: 1. §11's bullet at 855-859 says free-text words are "checked against exclusions only", without the window.
- 4, `known.rs`: no. `grep -o -i -c -e '1 200' -e 'MAX_FREE' -e 'excluded name'` over the file: 1, which is the control line 109, so the two limit patterns: 0.
- 5, `BACKLOG.md:2481`: no. The limit is written at `BACKLOG.md:1882` and `:1886` (POLICY-B entries), about 600 lines earlier.
POLICY.md states the window only at 162 (fetch prompt) and 662 (§8) (`git grep -n` for `1 200`, `1200`, `1,200` over POLICY.md printed those two lines only).

## 6. Other clauses of the dictated sentence

- "a `dangerouslyDisableSandbox` of JSON `true` is refused" (both views): NOT affected. Read from the parsed input, uncut: `action.rs:671-674` `.get("dangerouslyDisableSandbox").and_then(Value::as_bool).unwrap_or(false)`; `engine.rs:606-607` raises `SandboxBypass`; `:1098` refuses. Position in the input is irrelevant.
- Owner ALLOW: "present with a value that is neither JSON `true` nor JSON `false`" refused: NOT affected; `owner_mode.rs:88-91` reads `input.tool_input.get(...)`, uncut.
- "a hook working directory that is not absolute" refused in the owner's ALLOW: NOT affected; `owner_mode.rs:92` reads `input.cwd`, not the input text.
- "while the both-agree view allows those two": NOT affected by the cut.
- "allowed in both mode views for a bound session [with the link open]": NOT affected.
- The same excluded-name clause is ALSO narrower inside the window, for a reason other than the cut: §8 (`docs/POLICY.md:662`) states that a name glued to punctuation (e.g. `.env.` ending a sentence in a string value, or `(.env)`) "is not a piece of its own and is not checked". By §8's own words (scan piece-making not read in code by me) such a name inside the first 1 200 characters is not denied either, and the peer read is allowed in a mode view by the same path as section 3. The drafter's notes (line 30) name this too.
- Straddle: a name cut at char 1 200 is checked as its prefix only (section 2, column c).

## 7. What I did not verify

Nothing was built, run or measured. Not read: the exclusion matcher (`excl_hit`, `rules::spellings`, `glob.rs`, `patterns.rs` `default_exclusions`), `shell::scan_execute` and `shell::scan_free_text_unbracketed` (how pieces are cut; I rely on §8's words for glued names), `lexical_only`, `BypassView::applies`, `owner_allow_why`, `serde_json`'s escaping (library, not in R). Whether `**/.env*` or any default exclusion is in the state of a real session is not read. The x-padding piece's exact work units are estimated from the `action.rs:220-223` doc, not computed. The table's allow cells assume no other ground (sandbox flag, relative cwd, closed link) applies.

## 8. PROPOSAL (for a drafter and a second reader; not a ruling)

Smallest change, in §8's own words and §3's (`docs/POLICY.md:162`, `:662`): in each of the five places replace
"an excluded name in the input is denied"
with
"an excluded name in the first 1 200 characters of the input's canonical JSON (keys and escapes included) is denied (§8; text after them is not checked against the exclusions)"
(in `known.rs` cite `docs/POLICY.md §8`). Optional, if Friday wants the glued-name limit covered too (section 6): add after "is denied" the words "when it is a piece of its own (§8)".

Count of places that would change: 5 (`docs/POLICY.md:165`, `:268`, `:876`, `crates/coagent-policy/src/known.rs:109`, `BACKLOG.md:2481`). Caution for the drafter: the round's own rules treat a non-appended BACKLOG byte as N1 (drafter notes line 32), so the fifth place is probably fixed by a NEW appended correction line naming line 2481's words rather than an edit of 2481; that would make 4 edited places plus 1 appended line. The rewraps of §3a (262-273), §11 (873-881) and the `known.rs` block (104-112) shift line numbers; `t12_docs`, `t25::docs_name_the_owner_origin`, `t21::the_word_list_and_the_steps_are_documented` pin phrases in these files (ADDENDUM-4 line 170) and would need re-checking.
