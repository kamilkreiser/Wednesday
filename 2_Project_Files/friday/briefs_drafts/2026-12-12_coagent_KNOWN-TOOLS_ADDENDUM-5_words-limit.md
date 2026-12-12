From Friday, 2026-12-12. Seat KNOWN-TOOLS only. ADDENDUM-5 to your brief: words only, the limit of the excluded-name clause your ADDENDUM-4 words carry, and the windows of §8's bounds row. READ WHOLE. Where this addendum and earlier ones differ, this addendum wins.

Your brief is `2026-12-11_coagent_KNOWN-TOOLS_brief.md`; this file sits beside it in Friday's `briefs_drafts`. You answer in your STATUS file and only there: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_KNOWN_TOOLS.md`. Write under a new heading `## ADDENDUM-5 (words only: the excluded-name clause gains its 1 200-character limit; §8 names its windows)` at its end; its first line is the output of `date` when you open this file; then this file's `wc -l -c`. While you work the last line is `IN PROGRESS: ADDENDUM-5 <step>`. First re-read WHOLE your brief, ADDENDUM-1 to -4, this file and your STATUS, and say in STATUS that you did (again after any compaction). Your brief's OWNED and FORBIDDEN lists (section 5), rules (section 7), ADDENDUM-2's load-slot rule and ADDENDUM-4's toolchain form and floors bind you, except where this order changes a named line. Where this order is wrong about the code or git, the code and git win and you say so in STATUS.

Tags: [RAN: …] = the drafter ran that read (git read verbs on the repository, and `python3 -B -I` over `git show` output; never a build, a test or a write in the repository). [DR] = the drafter's reasoning, not run: confirm it. Nobody built or ran anything of this order. A figure marked **expected, unmeasured** was not run by anyone: a different figure there is a correction you write in STATUS, never a STOP.

Names. `N4` = `ecf58203a9d887c7226af1b61e6eb6aed490c6a5` (your head, READY under ADDENDUM-4). `MN` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (the main you took in under ADDENDUM-4). `git ls-remote origin refs/heads/main refs/heads/known-tools` printed `7034b233cfd781eec5802c97550e67fd95d0bacb` for main and `ecf58203a9d887c7226af1b61e6eb6aed490c6a5` for `known-tools` at 15:00:04 [RAN by Friday]. `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools'`. `<tools>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools'`. `<kt5>` = a NEW folder `/private/tmp/kt5-<6 hex>`. `W5` = the one commit this round makes. SHAs in full in commands; in zsh write `"${N4}:path"` with braces.

**Where this order departs from your brief and its addenda (each binds over the line it names):** (1) No merge-in: if origin main is not `MN` when you start, write its sha in STATUS and go on; take nothing in. (2) The base for scope and for `BACKLOG.md`'s byte prefix is `N4`. (3) Scratch is `<kt5>`; `<kt4>`, `9e10aa` and `4b5453` stay as they are (read and copy from them, write nothing into them). (4) ADDENDUM-4's "How every cargo run is made" binds every cargo start of this round, its void-log rule included, with `<kt5>` for `<kt4>`. (5) The red script, the daemon suite, `--list`, the mutants and ADDENDUM-4's Item A and C are NOT run: this round changes no line under `src/` but four doc-comment lines of `known.rs` (Scope proves it). (6) The BACKLOG line's text carries the date 2026-12-12 as written, on any day, so the hash proofs hold.

**STOP labels.** Your brief and ADDENDUM-1 to -4 use Q1 to Q14 and no higher [RAN: `/usr/bin/grep -o -i -E 'Q1[5-9]'` over ADDENDUM-4 and your STATUS: no hit; control `Q1[1-4]` over ADDENDUM-4: 79 hits]. This order adds two, and nothing else: **Q15** = an item cannot be done as written (a size or hash other than named, twice; a count other than named, or its control silent, once; a path outside Scope; a run void twice; a disk below a floor; a push refused); **Q16** = a test red, `fmt --check` or clippy reporting, at `W5`. The cause on the line above each STOP line. Each label fires once for each cause; the same cause met again after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, fetch, reset, abort or force; remove nothing; wait.

## Why
ADDENDUM-4 dictated, for five places, the clause "an excluded name in the input is denied". At `N4` the exclusion scans read only the first 1 200 characters of the input's canonical JSON, so a name wholly past them is not denied: in both mode views such a peer read, bound and with the link open, is allowed. The coordinator's fault, not yours. **The coordinator's ruling:** a third check is not spent on a fault already read; this round is words only: the clause in the five places gains the limit, in §8's own words; §8's bounds row, which the clause cites and which says the limit is "of a field", names its windows (Item B); no line under `src/` changes but the doc comment ADDENDUM-4 touched; then READY at a new head, and the third check is re-anchored on it.

**What the code decides at `N4`** [RAN: each line printed by `git show "${N4}:<path>"`; re-read by the second reader at `N4`]. Both tools `…__inbox_read` and `…__wait` take one arm (`crates/coagent-policy/src/action.rs:518-519`; targets `[Tool, Raw]`, `:537`).
- The free text of a peer read is the canonical JSON of the WHOLE input (`action.rs:318-322`, `:594-602`): object keys sorted by byte order, recursively (`src/hash.rs:2`, `:26-27`, `:35`), strings written by `serde_json::to_string`, escapes included (`hash.rs:14`, `:33`).
- The cut: `action.rs:607` `let bounded: String = text.chars().take(FREE_TEXT_CHECK_CHARS).collect();`, `FREE_TEXT_CHECK_CHARS` = `MAX_FREE_TEXT_CHARS` = `MAX_CARD_FIELD + 200` = 1 200 (`action.rs:689-690`, `:217`; `src/text.rs:6`). Rust `char`s of the whole input's text, not of a field.
- Both scans read the cut text only: scan A `action.rs:608`, scan B `:619`, `:629-635`; each piece becomes an `InText` path target (`:614-617`, `:637-640`); `assess` sets `excluded` for one that matches (`src/engine.rs:419-420`); step [5] denies before any mode step (`engine.rs:788-798`); over scan B's bound the call is denied as too large first (`engine.rs:772-775`). Against the exclusions nothing reads the uncut input: it feeds the hash (`action.rs:665`), the command-field test (`:497`), the sandbox flag (`:671-674`), the owner facts (`owner_mode.rs:88-92`) and the card's display (`engine.rs:1582`).
- What a piece is: scan A drops quotes and backslashes and splits at blanks, control characters and `;&|<>()`$={},:` (`src/shell/mod.rs:167`, `:178-189`); scan B splits at blanks first with JSON escapes read as blanks (`shell/mod.rs:465-483`, `:559-567`). §8 (`docs/POLICY.md:662`) names this "a word of its own". A piece is matched by `first_hit` (`rules.rs:308-330`; free text in `Mode::Shell` with no ancestor, or exact when globby, `engine.rs:411-419`): its raw spelling against each pattern's `**/<part below its root>` and its lexical spelling against the pattern (`rules.rs:255-259`, `:320-327`, `:332-334`), component by component (`glob.rs:179-231`), `*` any run of characters inside one component (`glob.rs:146-170`). An "excluded name" below is a piece it matches.

| the name's place in the canonical JSON | both-agree | owner's ALLOW | decided at |
|---|---|---|---|
| a word of its own, wholly in the first 1 200 characters | denied | denied | `engine.rs:419-420`, `:788-798` |
| wholly after them | allowed | allowed | `action.rs:607`; no piece |
| across the 1 200th character | denied if the part inside, as a piece, matches, else allowed | same | `action.rs:607`; `rules.rs:308-330`; `glob.rs:179-231` |
| glued to punctuation, inside | not claimed: the glued piece is checked as written (`.env.` is a piece, `.` not being in `SPLIT`), so `**/.env*` denies it and `**/.env` does not; `(` and `)` are in `SPLIT`, so `(.env)` gives the piece `.env` | same | `shell/mod.rs:167`, `:182`; `glob.rs:146-170` |

The new words claim the first row and the second, and nothing of the third and fourth beyond "the text after those characters is not checked", which holds for them.

**The new clause** (one wording for all five places; the citation adapted to the file, as ADDENDUM-4 did; no "never", "every", "only", "always" or "all" in it [RAN: regex]): "an excluded name written as a word of its own (§8) in the first 1 200 characters of the input's canonical JSON (keys sorted by byte order; keys and escapes included) is denied, and the text after those characters is not checked against the exclusions". In `known.rs` and BACKLOG, `(docs/POLICY.md §8)` for `(§8)`.

## Item A. The five places (one commit, `W5`, with Item B)
**The five places at `N4`** [RAN: `git grep -n -F -e 'excluded name in the input is denied' ecf58203…` printed exactly `BACKLOG.md:2481`, `crates/coagent-policy/src/known.rs:109`, `docs/POLICY.md:165`, `:268`, `:876`; no test file holds the phrase]. Each OLD text below was taken from the file at `N4` by program, by line range, and counted 1 in its file by Python `bytes.count` (one final newline stripped, as the helper does); each NEW counted 0 [RAN]:
1. `docs/POLICY.md:165` (§3 row, one line; stays one line, 898 columns; the file's widest is 2 350).
2. `docs/POLICY.md:268-273` (§3a, from the claim's line to the paragraph's end, rewrapped: 6 lines become 8, widths 111, 111, 108, 113, 109, 112, 111, 41; the paragraph's widest at `N4` is 113; no new line begins with `| \``, so `t12_docs`' count of §3a rows stays 24 [RAN: simulated]).
3. `docs/POLICY.md:875-881` (§11; the clause begins with "an" at the end of `:875`; 7 lines become 9, widths 109, 115, 112, 113, 116, 110, 114, 116, 58; the bullet's widest at `N4` is 116; "a tool the gate has not been taught" stays on one line: 5 in the file before and after [RAN: simulated]).
4. `crates/coagent-policy/src/known.rs:109-112` (the doc of `Strict::OwnPeerRead`; `:109` is a `///` line [RAN]; 4 lines become 6, widths 111, 108, 111, 111, 104, 90; the block's widest at `N4` is 113). Every changed line of the file begins `    /// ` [RAN: simulated, 10 changed lines].
5. `BACKLOG.md:2481` (append-only, so not edited: brief section 5 "appended only"; a byte of BACKLOG not appended is a scope breach, N1, in the checks' grading): line D below corrects it.

## Item B (same commit). §8's closing words name the windows
`docs/POLICY.md:662` (§8's bounds row, one line) ends "Text after the first 1 200 characters of a field: not checked against the exclusions |". At `N4` the window is a field for three texts and the whole input's canonical JSON for the rest [RAN, second reader: `git show "${N4}:crates/coagent-policy/src/action.rs"`]: free text is the `Raw`, `Query` and `Url` targets (`action.rs:594-602`), each cut at `:607`. The `Raw` target is the canonical JSON of the whole input (`:318-322`); it is a target of `ExitPlanMode` (`:442`), our own `share`/`send` (`:471`), an `mcp__` tool with or without a `command` field (`:511`, `:537`), and, through `other_or_command` (`:286-293`), of `ExitWorktree` (`:449`), `Agent`/`Task` (`:460`) and any other name (`:549`): the §3 rows that name "the full input" (`POLICY.md:165-167`, `:169-173`). `WebSearch`'s query is the same canonical JSON (`:433-437`). A `Url` is `WebFetch`'s `url` (`:429-431`) or a `Monitor` watch's `ws.url` (`:413-421`). `WebFetch`'s prompt is a window of scan B (`:571-583`, `:623`; §3 `:162`). No other line makes a `Raw`, `Query` or `Url` target (`grep` over `src/` at `N4`: constructed at `action.rs:320`, `:418`, `:431`, `:435` and nowhere else). `Read`, `NotebookRead`, `LS`, `Glob`, `Grep`, the edit tools, `Bash`, `PowerShell` and `Monitor`'s `command` have no window (`:330-412`): the row's limit does not speak of them. "by these scans" keeps the sentence off a `command` field that an arm also reads as a command (`:500-512`, `:286-291`). The new words (the line stays one line, 2 350 → 2 661 characters; no "never", "every", "only", "always" or "all" of their own [RAN: regex]):
"Text after the first 1 200 characters of a window: not checked against the exclusions by these scans. A window is the canonical JSON of the whole input (keys sorted by byte order; keys and escapes included) for `WebSearch`, `ExitPlanMode`, our own `share` and `send`, and a tool whose §3 row names the full input; the URL of `WebFetch` or of a `Monitor` WebSocket watch; `WebFetch`'s prompt (§3) |"
Pair `p5_*` below; old counted 1 in the file at `N4`, new 0 [RAN, second reader]. Line D below names it.

**How.** Write the ten text files and the helper with ONE command, every line between the `~~~` lines byte for byte (taken from this file by program, by line numbers you print first; `<kt5>` written out):
~~~
cat > <kt5>/words/p1_old <<'KT5_P_END'
| `mcp__plugin_coagent_link__inbox_read` / `__wait` (our own peer reads, no string `command` field) | service, **strict: T3** with no mode, no reason line (`OwnPeerRead`, §3a); allowed in both mode views for a bound session unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the both-agree view allows those two | server + tool and the full input |
KT5_P_END
cat > <kt5>/words/p1_new <<'KT5_P_END'
| `mcp__plugin_coagent_link__inbox_read` / `__wait` (our own peer reads, no string `command` field) | service, **strict: T3** with no mode, no reason line (`OwnPeerRead`, §3a); allowed in both mode views for a bound session unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name written as a word of its own (§8) in the first 1 200 characters of the input's canonical JSON (keys sorted by byte order; keys and escapes included) is denied, and the text after those characters is not checked against the exclusions; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the both-agree view allows those two | server + tool and the full input |
KT5_P_END
cat > <kt5>/words/p2_old <<'KT5_P_END'
`dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the
owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON
`false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the
both-agree view allows those two. Whether APPROVE may offer "allow for this session" for them is the owner's
decision, built later (BACKLOG). With a string `command` field either name is a terminal command (§3). Any
other name under our prefix is strict until it is built and given its own line.
KT5_P_END
cat > <kt5>/words/p2_new <<'KT5_P_END'
`dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name written as a word of its own (§8) in
the first 1 200 characters of the input's canonical JSON (keys sorted by byte order; keys and escapes included)
is denied, and the text after those characters is not checked against the exclusions; in the owner's ALLOW a
`dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working
directory that is not absolute, are refused too (§10 rules 40 and 42), while the both-agree view allows those
two. Whether APPROVE may offer "allow for this session" for them is the owner's decision, built later (BACKLOG).
With a string `command` field either name is a terminal command (§3). Any other name under our prefix is strict
until it is built and given its own line.
KT5_P_END
cat > <kt5>/words/p3_old <<'KT5_P_END'
  denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an
  excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value
  that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too
  (§10 rules 40 and 42), while the both-agree view allows those two; with no mode they ask every time on the red
  card as before, without the line "a tool the gate has not been taught" (`t30`, rows (a)); after the link closed
  with the session tainted they ask in every view (`t30`, rows (f)). Nothing outside this crate builds an
  `OwnerAllow`, so the daemon does not yet reach the owner's ALLOW (lane DAEMON-MODE).
KT5_P_END
cat > <kt5>/words/p3_new <<'KT5_P_END'
  denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an
  excluded name written as a word of its own (§8) in the first 1 200 characters of the input's canonical JSON (keys
  sorted by byte order; keys and escapes included) is denied, and the text after those characters is not checked
  against the exclusions; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither
  JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and
  42), while the both-agree view allows those two; with no mode they ask every time on the red card as before,
  without the line "a tool the gate has not been taught" (`t30`, rows (a)); after the link closed with the session
  tainted they ask in every view (`t30`, rows (f)). Nothing outside this crate builds an `OwnerAllow`, so the daemon
  does not yet reach the owner's ALLOW (lane DAEMON-MODE).
KT5_P_END
cat > <kt5>/words/p4_old <<'KT5_P_END'
    /// `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the
    /// owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON
    /// `false`, and a hook working directory that is not absolute, are refused too (docs/POLICY.md §10, rules 40
    /// and 42), while the both-agree view allows those two.
KT5_P_END
cat > <kt5>/words/p4_new <<'KT5_P_END'
    /// `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name written as a word of its own
    /// (docs/POLICY.md §8) in the first 1 200 characters of the input's canonical JSON (keys sorted by byte
    /// order; keys and escapes included) is denied, and the text after those characters is not checked against
    /// the exclusions; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither
    /// JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too
    /// (docs/POLICY.md §10, rules 40 and 42), while the both-agree view allows those two.
KT5_P_END
cat > <kt5>/words/p5_old <<'KT5_P_END'
Text after the first 1 200 characters of a field: not checked against the exclusions |
KT5_P_END
cat > <kt5>/words/p5_new <<'KT5_P_END'
Text after the first 1 200 characters of a window: not checked against the exclusions by these scans. A window is the canonical JSON of the whole input (keys sorted by byte order; keys and escapes included) for `WebSearch`, `ExitPlanMode`, our own `share` and `send`, and a tool whose §3 row names the full input; the URL of `WebFetch` or of a `Monitor` WebSocket watch; `WebFetch`'s prompt (§3) |
KT5_P_END
cat > <kt5>/kt5_swap.py <<'KT5_SWAP_END'
import sys
target, old_file, new_file = sys.argv[1:4]
def text(p):
    b = open(p, 'rb').read()
    return b[:-1] if b.endswith(b'\n') else b
old, new = text(old_file), text(new_file)
src = open(target, 'rb').read()
print('before old', src.count(old), 'new', src.count(new))
if src.count(old) != 1:
    print('NOT APPLIED')
    sys.exit(1)
dst = src.replace(old, new, 1)
open(target, 'wb').write(dst)
print('after old', dst.count(old), 'new', dst.count(new), 'bytes', len(src), len(dst))
KT5_SWAP_END
~~~
(First: `ls /private/tmp`, quoted, your `<kt5>` name not in it; `mkdir <kt5>` (no `-p`), then `mkdir <kt5>/logs <kt5>/words <kt5>/c <kt5>/tt <kt5>/tmpd`. Quote `git -C '<wt>' ls-remote origin main known-tools`, `git -C '<wt>' rev-parse HEAD`, `git -C '<wt>' rev-parse --abbrev-ref HEAD`, `git --no-optional-locks -C '<wt>' status --porcelain`: `HEAD` and origin `known-tools` not `N4`, the branch not `known-tools`, or a porcelain line: `STOP Q15: <what differs>`. Main not `MN`: write it down, go on, departure (1).)

Proofs of the files, quoted: `wc -c` of `p1_old` … `p5_new` in that order: 690, 902, 615, 827, 758, 974, 400, 643, 87, 400 [RAN: the drafter's generator; p5 and the rest re-run by the second reader from this file's text]. Unlike: write them once more; unlike again: `STOP Q15`. Then `python3 -B -I <kt5>/kt5_swap.py '<wt>/docs/POLICY.md' <kt5>/words/p1_old <kt5>/words/p1_new`, the same with `p2_*`, then `p3_*`, then `p5_*`, then `'<wt>/crates/coagent-policy/src/known.rs'` with `p4_*`. Each prints `before old 1 new 0` and `after old 0 new 1`; bytes `88416 88628`, `88628 88840`, `88840 89056`, `89056 89369`, `12802 13045` [RAN: simulated on `N4`'s blobs]. Then `git -C '<wt>' hash-object docs/POLICY.md` prints `7527e1e7b7d5c66a3631041400cc27f81e00d326` (987 lines, 89 369 bytes) and `git -C '<wt>' hash-object crates/coagent-policy/src/known.rs` prints `cd7c63c76a6644f48690be09ee710f51fdf0d2fa` (171 lines, 13 045 bytes) [RAN: simulated; control: the same function gives `git rev-parse` of `N4:docs/POLICY.md` `b99b018f…` and `N4:…/known.rs` `a4beaac2…`]. Any unlike: restore that file from `N4` (`git -C '<wt>' show "${N4}:<path>" > '<wt>/<path>'`), apply once more; unlike again: `STOP Q15`.

**The BACKLOG append (line D, the correction of `:2481`).** Append with ONE command, every line between the `~~~` lines byte for byte:
~~~
cat >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools/BACKLOG.md' <<'KT5_LINE_D_END'
- Correction (KNOWN-TOOLS fix round 3, 2026-12-12; words, by the coordinator's ruling), on the correction above that begins "Correction (KNOWN-TOOLS fix round 2, 2026-12-12; the independent check's N5": its words "an excluded name in the input is denied" are wider than the gate. As built, in both mode views an excluded name written as a word of its own (docs/POLICY.md §8) in the first 1 200 characters of the input's canonical JSON (keys sorted by byte order; keys and escapes included) is denied, and the text after those characters is not checked against the exclusions (docs/POLICY.md, its §3 row, §3a and §11, and the doc of `Strict::OwnPeerRead` in crates/coagent-policy/src/known.rs now say so; §8's bounds row, which said "of a field", now names its windows).
KT5_LINE_D_END
~~~
  Proofs [RAN by the second reader: `N4`'s file + this line]: `BACKLOG.md` 2 492 lines, 480 906 bytes; `git -C '<wt>' hash-object BACKLOG.md` `e5dd0ce12d2dd627417bab6bbb2bb966f036b302`; `git -C '<wt>' cat-file blob "${N4}:BACKLOG.md" > <kt5>/words/N4_BACKLOG.md`, `head -c 480131 '<wt>/BACKLOG.md' > <kt5>/words/d_head.bin`, `cmp <kt5>/words/d_head.bin <kt5>/words/N4_BACKLOG.md`: silent; `tail -c +480132` of the file to `<kt5>/words/line_d.bin`: `git hash-object --no-filters <kt5>/words/line_d.bin` `bfb55d4fc0dcd73d5f766a5be5a330fc63e32464` (775 bytes, 1 line). Unlike: restore `N4`'s blob into `BACKLOG.md`, write once more; unlike again: `STOP Q15`.

**Proof by program that the old words are gone (with its control).** Write `<kt5>/words/kt5_count.py` with ONE command:
~~~
cat > <kt5>/words/kt5_count.py <<'KT5_COUNT_END'
import re, sys
old = 'excluded name in the input is denied'
new = "in the first 1 200 characters of the input's canonical JSON (keys sorted by byte order; keys and escapes included) is denied, and the text after those characters is not checked against the exclusions"
old_b = 'characters of a field: not checked'
new_b = 'characters of a window: not checked against the exclusions by these scans'
for p in sys.argv[1:]:
    s = re.sub(r'\s+', ' ', open(p, encoding='utf-8').read().replace('///', ' '))
    print(p.rsplit('/', 1)[-1], 'old', s.count(old), 'new', s.count(new), 'old_b', s.count(old_b), 'new_b', s.count(new_b))
KT5_COUNT_END
~~~
  Control first, over `git show` copies of `N4`'s three files (`<kt5>/words/N4_POLICY.md`, `N4_known.rs`, and `N4_BACKLOG.md` above): `N4_POLICY.md old 3 new 0 old_b 1 new_b 0`, `N4_known.rs old 1 new 0 old_b 0 new_b 0`, `N4_BACKLOG.md old 1 new 0 old_b 0 new_b 0`. Then over the three worktree files: `POLICY.md old 0 new 3 old_b 0 new_b 1`, `known.rs old 0 new 1 old_b 0 new_b 0`, `BACKLOG.md old 2 new 1 old_b 0 new_b 0` (`:2481` stays as written and line D quotes it) [RAN by the second reader: this script over simulated files]. Control silent, or any other figure: `STOP Q15`.

**Tests of the words (before the commit).** No test pins the old sentence [RAN: the `git grep` above], nor §8's closing words (`git grep -i -F` of "of a field" and of "not checked against the exclusions" over `crates/coagent-policy/tests` at `N4`: no hit; control `POLICY.md` in the same run: hits) [RAN, second reader]. The three tests that read `docs/POLICY.md` are `t12_docs`, `t21_bypass_refusals` and `t25_owner_allow` (the other 40 files at `N4` name it in comments only or not at all [RAN: `grep -l`]); every string literal (6 characters or more) of the three that `N4`'s `POLICY.md` holds is still held by the new file, Item B included (t12 4, t21 75, t25 225 literals; 0 lost; the three use `contains`, and Item B adds tool names, so some counts rise) [RAN, second reader: Python; control: one `t25` phrase altered in a copy is reported lost], and the §3a row count stays 24. So nothing in the tests changes. In the cargo form, worktree, own EMPTY target `<kt5>/target-w` (its first build is heavy: slot rule): `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-policy --locked --test t12_docs`, `--test t25_owner_allow -- --exact docs_name_the_owner_origin`, `--test t21_bypass_refusals -- --exact the_word_list_and_the_steps_are_documented`, each `test result` line quoted. Expected, unmeasured (your figures under ADDENDUM-4, STATUS): 4 passed; 1 passed, 18 filtered out; 1 passed, 18 filtered out; 0 failed each. A count other than these with 0 failed: a correction in STATUS. Any failed: `STOP Q16` with the log. All green: `git -C '<wt>' add docs/POLICY.md crates/coagent-policy/src/known.rs BACKLOG.md`, then `git -C '<wt>' diff --cached --name-only` (exactly those three), then commit `W5`: `coagent-policy docs: the peer-read sentences say the excluded-name check reads the first 1 200 characters of the input (KNOWN-TOOLS fix round 3, words); §8 names its windows; BACKLOG: the correction`.

## Scope (after `W5`, by program, each with a control)
- `git -C '<wt>' diff --name-only ecf58203a9d887c7226af1b61e6eb6aed490c6a5 HEAD` is exactly `BACKLOG.md`, `crates/coagent-policy/src/known.rs`, `docs/POLICY.md`; `git -C '<wt>' rev-list --count ecf58203a9d887c7226af1b61e6eb6aed490c6a5..HEAD` prints 1; `HEAD^` is `N4`.
- `git -C '<wt>' diff -U0 ecf58203a9d887c7226af1b61e6eb6aed490c6a5 HEAD -- crates/coagent-policy/src/known.rs`: every line that begins `+` or `-` (not `+++`/`---`) begins, after that sign, with `    /// `, by a helper; its control: the same helper over `git -C '<wt>' diff -U0 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac ecf58203a9d887c7226af1b61e6eb6aed490c6a5 -- crates/coagent-policy/src/action.rs` must report a line that is not a doc comment.
- `git -C '<wt>' diff -U0 ecf58203a9d887c7226af1b61e6eb6aed490c6a5 HEAD -- docs/POLICY.md`: every hunk's old range lies within old lines 165, 268-273, 662 and 875-881, and `known.rs`'s within 109-112 (the hunk headers git prints are expected, unmeasured: git may start a hunk a line later where a first line is unchanged); helper control: the same run with 875-881 taken out of the allowed list must report that hunk.
- `N4`'s `BACKLOG.md` a byte prefix of `W5`'s (the `head -c 480131` form above).
Anything unlike or a control silent: `STOP Q15` naming it.

## Closing (heavy runs under the slot rule; each log named in STATUS)
- (a) Scope above.
- (b) The whole policy suite at `W5`, in the cargo form, worktree, target `<kt5>/target-w`: `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-policy --locked --no-fail-fast`. By program: `test result` lines, passed, failed, ignored, `panicked at`. Expected, unmeasured: 39 lines, 316 passed, 0 failed, 0 ignored (your red script's normal build at `N4`, STATUS; this round adds no test). 0 failed with another count: a correction in STATUS. Any failed: `STOP Q16` with the names.
- (c) `cargo fmt --manifest-path '<wt>/Cargo.toml' --all --check` (light): no report expected. `mkdir <kt5>/c/w5` and `git -C '<wt>' archive HEAD | tar -x -C <kt5>/c/w5`; `cargo clippy --manifest-path <kt5>/c/w5/Cargo.toml -p coagent-policy --all-targets --locked -- -D warnings`, own EMPTY target `<kt5>/c/tclippy` (heavy): clean expected (cargo's `unused workspace dependency rand_core` warning is the root manifest's, older than this round). Any report: `STOP Q16` with it (do not reflow by hand).
- (d) The byte scan of brief section 7 over the three changed paths (whole files) and `W5`'s message, with its two planted controls; a hit on a line byte-identical to one at `N4`, or on your tool's trailer: report it as such; any other hit: `STOP Q15` with file and line, not the text. The words rule over the lines this round added: the new words hold no "never", "every", "only", "always" or "all" of their own; the two "every" in §11's rewrapped lines ("ask every time", "ask in every view") are old words unchanged, and §8's row (one line, new line 664) keeps its old words before the swapped tail, its "every" among them [RAN: regex]. The old and new words quoted. Every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list; NOT DONE; STOPs.

## What each result means (void rule first; then the rows of the step, in order; exactly one applies, the first that matches)
| step | result | what you do |
|---|---|---|
| any | a void log / a load at 8.00 or more / `df` below a floor | once more, twice: `STOP Q15` / wait 5 min, write it, read again (never a STOP) / `STOP Q15` |
| start | `HEAD`, origin `known-tools`, branch and porcelain as named / any of them unlike / origin main not `MN` | Item A / `STOP Q15` / write it down, Item A |
| A files and swaps | sizes, counts, hashes as named / unlike once / unlike twice | line D / restore, once more / `STOP Q15` |
| A line D | sizes, prefix, hashes as named / unlike once / unlike twice | count / restore, once more / `STOP Q15` |
| A count | control as named and after-figures as named / control silent or a figure unlike | tests / `STOP Q15` |
| A tests | 0 failed, counts as expected / 0 failed, a count other than expected / any failed | commit `W5` / commit `W5`, a correction in STATUS / `STOP Q16` |
| Scope | as named, controls fire / anything unlike or a control silent | Closing (b) / `STOP Q15` |
| (b) | 0 failed, counts as expected / 0 failed, other counts / any failed | (c) / a correction in STATUS, (c) / `STOP Q16` |
| (c) | both clean / any report | (d) / `STOP Q16` |
| (d) | as named / a hit not explained | Final / `STOP Q15` |
| Final | push read back `W5` / refused or unlike | the READY lines / `STOP Q15` |

## What this round does NOT do
- No merge-in; nothing for the owner; no line under `src/` but `known.rs:109-112`'s doc comment; no test, red feature, red-script row or manifest line.
- In §8 (`:662`) no word changes but the row's closing sentence (Item B).
- Every item ADDENDUM-4's "What this round does NOT do" lists stays out.

## Final
Push `known-tools` only, the new commit only: `git -C '<wt>' push origin known-tools` (a fast-forward from `N4`: `W5`; no `-u`, never an amend, a rebase or a force; main is never pushed). Quote `git -C '<wt>' ls-remote origin known-tools main`. Main moved: write the sha down and go on. A push refused, or `known-tools` not `W5`: `STOP Q15`. Remove nothing (`<kt5>`, `<kt4>`, `9e10aa`, `4b5453`, the branch, the worktree). Last lines of STATUS: `Head SHA: <W5's full SHA>` alone on a line, the next line exactly

READY FOR QA KNOWN-TOOLS
