AFTER-BLIND FILE for the QA-KNOWN-TOOLS-3 check (from Friday, 2026-12-12, sent `<HH:MM>` AEDT). Its brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QA-KNOWN-TOOLS-3_check_brief.md`. Do NOT read before your BLIND LIST is in your STATUS. Write in STATUS, by `date`, the clock time you first opened this file.

Everything below is a reading, a claim or a question; none is a finding until your check shows it. Marks: [RAN] = run by this file's drafter on 2026-12-12 between 13:56 and 14:15 AEDT with git read verbs, `ls`, `stat`, `df`, `uptime`, or Python (`-B -I`) over `git show` output and over files named, with the control named; [READ path:n] = read at source by the drafter; [V2:n] = line n of the second verdict `<v2>` (a CLAIM of that check); [V1:n] = line n of `<v1>`; [S:n] = line n of the lane's STATUS `<ls>` (a CLAIM); [A4:n] = line n of the fix order `<a4>`; [DR] = this file's drafter's reasoning, unrun. A figure marked "copied, not re-made" was taken from the file named and re-made by no one for this file. No writer of this file built, ran a test, or ran a project script. Paths are under `crates/coagent-policy/` at `N` unless named.

## 0. Head facts [RAN unless marked]
- `git ls-remote origin refs/heads/known-tools refs/heads/main` at 13:56:55 and again at 14:03:59: `known-tools` = `N`, `main` = `MN` both times. The lane's own read after its push (13:55:20–13:55:25) gave the same two [S:612-615].
- `git log --first-parent --format='%H %P %ad %cd' --date=iso H..N`, three commits (author date = committer date): `X4` = `d552acab558fe7800a35e7795241eada37ee174a`, parents `H` then `MN`, 11:45:01; `W` = `1efb5e1c0e5af890f0ab0b11199e84c26ee46bb9`, 11:46:50; `T` = `N` = `ecf58203a9d887c7226af1b61e6eb6aed490c6a5`, 11:47:10. `git rev-list --count H..N` (all parents) = 22 (the 19 of `M..MN` and the three). There is no layout commit.
- `X4^{tree}` = `099c7ff88dd33cb1fa4b0a0819df0ed8bc417b1b`: the tree the second check derived for its scratch merge with `MN` [V2:188] and whose daemon suite it ran [V2:190]. `N^{tree}` = `1b362f5623762de6db38675da0d6d72c5202cb93`.
- Path lists by `git diff --name-only`, compared by `cmp` (silent each): `H..X4` (30 lines) = `M..MN` (30); `MN..X4` (13) = `M..H` (13); `MN..N` (13) = `M..H`. `git diff --numstat X4 N`: `BACKLOG.md` 11/0, `src/known.rs` 5/1, `tests/t30_own_inbox_tools.rs` 16/3, `docs/POLICY.md` 13/7.
- Blob-equal at `H` and `N` (`rev-parse`, by program; control `src/known.rs` differs: `4bfaa5ad…` → `a4beaac2f9dda2e29db4d12e2b973e967ec59d62`): `src/action.rs` `36a2a6ad…`, `src/engine.rs` `7aa6a6da…`, `src/bypass.rs` `09d85582…`, `src/owner_mode.rs` `d94da072…`, `src/glob.rs` `b3d13ae7…`, `red-controls.sh` `74782dae…`, crate `Cargo.toml` `2a96be76…`, root `Cargo.toml` `874bdf74…`, `Cargo.lock` `bc4b0a86…`, `rust-toolchain.toml` `63202c6f…`. `git diff --stat H N -- crates/coagent-policy/src`: `known.rs` alone, 5+ 1−.
- Protected sha256 (`<lb>:117-134`, 18 rows extracted by program): at `N` 17 equal to `<lb>`'s table; `t21_bypass_refusals.rs` differs from the table and is equal at `H` and `N` (control: the empty input's hash appears 0 times in the table).
- `BACKLOG.md` (Python over `git show`): `MN` 462 494 B; `H` 446 245 B; `M` 431 842 B; `X4` 476 897 B / 2 480 lines, git blob `8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67`, and `X4`'s file = `MN`'s file + `H`'s bytes after `M`'s file (True); `W` 479 055 B / 2 486; `N` 480 131 B / 2 491, blob `a3051b3e0509b7f15f430a17e042f7fa943bc02c`. `X4`'s file a byte prefix of `W`'s, `W`'s of `N`'s (control: `N` with one byte flipped inside the base part is not). Block B (`W` after `X4`): 2 158 B, 6 lines, git id `16cd5ff22b85e80345a029e67761f4e30969a9b9`; block C (`N` after `W`): 1 076 B, 5 lines, `11223a00838f4b98acd052c6011f3a0cf63711c9` (= the figures of [A4:157], [A4:234]). Marker lines (`<<<<<<<`, `=======` alone, `>>>>>>>`): 0 in `X4` and `N` (control: one planted line counted 1).
- Other blobs at `N`: `docs/POLICY.md` `b99b018fcc3b7b5ac4a1deb43bda56129fcd1997` (983 lines); `tests/t30_own_inbox_tools.rs` `61cbdba582b7b2ac72de64cc8ee6ba5b44382de6` (916 lines; 9 `#[test]`).
- `red-controls.sh` at `N`: 88 rows (`/usr/bin/grep -c -e '^  "red_'` over `git show`; control: `CONTROLS=(` counted 1).
- Disk and load: 14:00:20 `/System/Volumes/Data` (holds `/private/tmp`) 89 GiB free, `/Volumes/Laptop-DEV` 32 GiB; load 6.83, 7.73 (14:04), 7.54 (14:04:55); 12 CPUs. `/private/tmp`: no name begins `qk3n` (control `^qkt2`: 1); the lane's `/private/tmp/kt4-235877` is present.

## 1. The second check's findings, what the fix order asked, what the lane says it did
| # | finding [V2] | grade | the order asked [A4] | the lane says [S] | re-attack in this check |
|---|---|---|---|---|---|
| N5 | five places say both mode views refuse "a sandbox flag, a relative working directory, an excluded name"; the both-agree view allows a relative cwd and any flag but JSON `true` [V2:5, :172-182, :217-219] | NO GO | Item B: one sentence in five places, words dictated [A4:66-157]; R-A no code [A4:21] | applied byte for byte; docs tests green; counts `old 0 new 3/1/1` [S:438-453] | brief (W) with (P): the sentence clause by clause, mode by mode |
| Major | `t30` (i) pins no rule of the fallback: Y-G, Y-D, Y-W, MY-3 survive [V2:110-113, :223-226] | Major | Item C: four rows, each proven red by hand, no red row [A4:172-276] | four rows; each mutant K at 856/881 [S:455-502] | brief (M): the four re-applied from `<e2>`, `t30` (i) alone then the whole suite; MY-2, the slice, yours |
| F-3 | (now the N5) | — | closed by Item B [A4:314] | — | (W) |
| daemon | `gb_c_…` not reproduced in 17 samples [V2:141-153] | Note | block B entry, no daemon edit (forbidden crate) [A4:146-155] | appended [S:445] | (W) the entry's claims; (S) T3 |
| merge | conflict `BACKLOG.md` only with `MN`; blob `8b7b25a3…`, tree `099c7ff8…` [V2:186-190] | — | Item A [A4:23-55] | MB, `X4` as named [S:413-436] | brief (X) |
| F-2, N-1, N-3 … N-7, C-1 … C-7 | [V2:199, :204] | — | out (R-D) [A4:21, :312-319] | not done [S:607] | none |

The second check's readiness line: "A re-check needs the five sentences against the table in (W), `t12_docs` and `t25`, and the scope; the PEER rows need not run again if no code changes" [V2:244]. `<a4>` "FOR THE RE-CHECK BRIEF" [A4:326-332] binds this pair; its four items are the brief's (W)/(P), (M), (X)/(S) T3/(G), and (D)/(E).

## 2. The fix order's rulings and departures
- R-A (N5 in the words only, no code), R-B (the Major's four rows in the round, each proven by hand), R-C (`MN` taken in first), R-D (everything else out) [A4:21].
- Departures (1) to (10) [A4:15]; those that bear on this check: (6) the four rows get NO red feature and no red-script row (block C records it), so the red script's row count stays 88 and no whole run shows these rows' red; (7) no differential, no raise-only probe, no two-head comparison this round (no `src` line but one doc comment changed; your (D) shows it); (9) the daemon's five-run rule replaced one green run alone (the second check's finding 6 against the coordinator [V2:236]).
- STOP labels Q11 to Q14 are the LANE's [A4:17]; the lane raised none [S:608].

## 3. The sentence, clause by clause, with the code at `N` [READ at `N`; every line number re-made by `grep -n` over `git show`]
**Where it stands at `N`:** `docs/POLICY.md:165` (§3 row, one line, 687 columns), `:267-273` (§3a), `:874-881` (§11), `src/known.rs:107-112`, `BACKLOG.md:2481` (block B's first line). Python, whitespace and `///` folded: `unless the call is refused or denied on another ground` counts 3 / 1 / 1 in `POLICY.md` / `known.rs` / `BACKLOG.md`; the old list `another refusal applies (a sandbox flag, a relative working directory, an excluded name)` counts 0 / 0 / 1 (`BACKLOG.md:2480`, the older correction, append-only, which block B corrects) [RAN].
**The clauses and the line that decides each** (the drafter's split; yours may differ):
1. "allowed in both mode views for a bound session [with the link open]" — the mark `Strict::OwnPeerRead` is set for the two exact names with no string `command` field (`action.rs:514-527`); `refused_class` finds no class for them (`engine.rs:1040-1112`); the bound condition is `OwnerAllow::applies` (`owner_mode.rs:58-61`, byte-exact membership) for the owner, and the both-agree view's own binding (not read by the drafter). Measured by the first and second checks [V1:42], [V2:176-180].
2. "in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused" — `classify` reads the TOP-LEVEL key as a JSON bool only (`action.rs:671-674`); `assess` raises a set flag to T3 with `SandboxBypass` (`engine.rs:606-607`); `refused_class`'s slot (`engine.rs:1098`).
3. "and an excluded name in the input is denied" — the raw input is the tool input's canonical JSON (`action.rs:318-322`; keys sorted by byte order, `src/hash.rs:2`, `:26-27`); its FIRST `FREE_TEXT_CHECK_CHARS` characters (`action.rs:607`; `MAX_FREE_TEXT_CHARS` = `text::MAX_CARD_FIELD` (1 000, `src/text.rs:6`) + 200, `action.rs:217`, `:689-690`) are scanned twice into `InText` targets (`action.rs:594-641`, at most `MAX_FREE_PIECES` = 1 024 pieces of scan B, over its bound denied as too large, `:661`); an `InText` target matching an exclusion sets `excluded` (`engine.rs:416-420`); step [5] returns `Deny { Excluded }` before any mode step (`engine.rs:782-799`).
4. "in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false` … [is] refused too" — `owner_input_facts` reads the TOP-LEVEL key, any value but JSON `false` (`owner_mode.rs:88-91`); read by `refused_class` for owner facts only (`engine.rs:1068`, slot `:1098`).
5. "and a hook working directory that is not absolute" — `Path::is_absolute` of the hook's `cwd` (`owner_mode.rs:92`); owner facts only (`engine.rs:1074`, slot `:1109`). §10 rule 42 (`docs/POLICY.md:826` at `N`) lists `rel`, `./x`, `""`, `~/x`.
6. "(§10 rules 40 and 42)" — `docs/POLICY.md:818` (rule 40) and `:826` (rule 42) at `N`.
7. "while the both-agree view allows those two" — the both-agree view passes no owner facts (`engine.rs:922`, `ModeOrigin::BothAgree(_) => None`); its `unresolved` test reads only `Target::Path` targets whose role is not `Mentioned`/`InText` (`engine.rs:1080-1088`), and the peer reads' targets are a `Tool`, the `Raw` input and `InText` pieces (`action.rs:486-496`, `:537`, `:614-640`): so nothing there reads the working directory or a non-bool flag [DR from those lines]. The second check measured both shell settings allowed for `"yes"`, `1`, `null`, `"false"` and `rel`, empty, `./x` [V2:174-178] (copied, not re-made; code unchanged since).
**The second check's measured table** [V2:174-180]: flag `true` refused / refused; flag `"yes"`, `1`, `null`, `"false"` refused (owner) / allowed (both-agree); cwd `rel`, empty, `./x` refused / allowed; an excluded file name denied / denied; stopped or paused denied / denied.

## 4. The mutants: texts, anchors and expected reds
- **The four survivors, from `<e2>/bin/mk_mut.py`** (sha256 of the file `a65e8ff1601f7708e0e3cba1ab81aebd0336cc64a1e57b6ea141d86bb5a7cfd3`; it is listed in `<e2>/MANIFEST.sha256`) [RAN: parsed with `ast`, nothing executed; counted against `git show "${N}:crates/coagent-policy/src/action.rs"`, which is blob-equal to `H`'s]: 

| pair (mutant) | old text sha256 (12) | new text sha256 (12) | old count at `N` | after the edit: old / new |
|---|---|---|---|---|
| `y2` (Y-W: the guard reads the whole `glob`) | `0ac76bebba0b` | `e39647dbce02` | 1 | 0 / 1 |
| `y1` (Y-D: `.` and `..` not skipped) | `826e76ce2035` | `4f755f661a8a` | 1 | 0 / 1 |
| `yg` (Y-G: the three guard lines removed; new text empty) | `1027cdd46bda` | `e3b0c44298fc` (empty) | 1 | 0 / — |
| `y3` (MY-3: the Err branch returns its part with no credential test) | `6a681ada835c` | `9e3230c6a24f` | 1 | 0 / 1 |

  Control: an absent anchor counts 0. Each new text carries a `/* QKT … */` comment of the second check's; it changes no behaviour.
- **Expected first red of `t30` (i) alone** [DR from the loops' order at `N` (`t30:827-895`: link `Open` first; the credential rows in array order, every view and surface; then the excluded loop; then the other rows), with the lane's claims beside]:
  - Y-W: `t30_own_inbox_tools.rs:856`, message beginning `T30-I: Grep glob {src,lib}/.env Open no view at Console: Ask { card: Card { tier: T0` [lane: `856:21`, the same [S:498]].
  - Y-D: `:856`, `T30-I: Grep glob .env/.. Open no view at Console: Ask { card: Card { tier: T0` [S:499].
  - Y-G: `:881`, `T30-I targets: glob .env{,.local}` (the rows `{.env,x}` and `.e[n]v*` before it match no credential pattern even unguarded) [S:500].
  - MY-3: `:881`, `T30-I targets: glob /src/main.rs` (the brace and bracket rows before it still stop at the guard) [S:501].
  - `REACH T30-I` at `N` unmutated: 1 008 [DR: per link 17 × 3 × 5 + 15 × 3 × 5 + 8 × 3 = 504, two links; the lane's C1 log line `REACH T30-I: 1008 decisions` [S:475]]. Line numbers at `N` [RAN `grep -n`]: `assert!(ok, "T30-I: Grep glob …` at 856, `"T30-I targets: glob {g}"` at 881, `for g in &CREDENTIAL_GLOBS[..15] {` at 864.
  - The whole suite under each: no other test red [DR: no other test file holds a `Grep` `glob` the splitter refuses; NOT ESTABLISHED by a `git grep` of every test file].
- **MY-2** [V2:56]: anchor `            if part.contains(['\\', '[', ']', '{', '}']) {` (count 1 at `N`) → `            if part.contains(['[', ']', '{', '}']) {`. Expected: SURVIVES [DR: no row of `t30` holds a backslash; `".env\\"` and `"x\\y/.env"` count 0 in `t30` [RAN]]; inputs it moves (stricter): `.env\`, `x\.pem`, `id_rsa\x` gain a read target.
- **The slice**: `for g in &CREDENTIAL_GLOBS[..15] {` (count 1; `[..13]` count 0 [RAN]) → `[..13]`. Expected: every test green, `REACH T30-I: 948` [DR: 1 008 − 2 × 2 × 3 × 5]; it shows that the two new credential rows' presence in the excluded loop is pinned by no assertion (REACH is printed, not asserted).
- **Candidates for your own** (the drafter's, from the inputs no row holds; each [DR], each on the previous round's fallback, so RULED 2 (d) grades a survivor unless its probe moves one of the four new rows' globs):
  - Z-a, `.` no longer skipped, `..` still skipped: `.find(|c| !c.is_empty() && *c != "." && *c != "..")?;` → `.find(|c| !c.is_empty() && *c != "..")?;`. No row ends in `/.` (`".env/."` counts 0 [RAN]): expected to survive; `.env/.` loses its target.
  - Z-b, `{` dropped from the guard alone: `['\\', '[', ']', '{', '}']` → `['\\', '[', ']', '}']`. `.env{,.local}` still holds `}`: expected to survive; `.env{` gains a target.
  - Z-c, `[` dropped alone: expected to survive; `.env[` gains a target.
  - A mutant moving one of the four rows' own answers would instead be killed: Y-W, Y-D, Y-G and MY-3 are the four the rows were written for.

## 5. Expected figures, each with its source (lay yours beside them; none is evidence)
| figure | value | source | re-made by this file's drafter? |
|---|---|---|---|
| paths of `git diff X4 N` | 4 | section 0 | yes [RAN] |
| `MN..N` = `M..H` | 13 paths | section 0 | yes [RAN] |
| `X4` parents / tree | `H`, `MN` / `099c7ff8…` | section 0; [V2:188] | yes [RAN] |
| `BACKLOG.md` blobs / sizes | section 0 | section 0; [A4:54, :157, :234] | yes [RAN] |
| protected sha256 | 17 equal to `<lb>`, `t21` equal at `H` and `N` | section 0 | yes [RAN] |
| red rows at `N` | 88 | section 0 | the row count yes [RAN]; that each is `RED OK`: copied, not re-made ([V2:135]; the lane [S:537]) |
| policy suite at `N` (red script's normal build) | 39 result lines, 316 passed, 0 failed, 0 ignored | [V2:136] at `H`; the lane at `N` [S:540] | copied, not re-made (`t30` changed rows inside existing tests only: +0 tests [DR]) |
| `--list` at `N` | the 316 names of `<e2>/S/list_h.txt` (316 `: test` lines; sha256 `db7116e0ccd5fbd6acf9d2645b054d66375d5a8e62b72e00cceef631f9749474`), 315 distinct (`unbound_session_is_ordinary` in two binaries [S:556]) | `<e2>` | the count of `: test` lines in `list_h.txt` yes [RAN]; the list at `N` copied from the lane, not re-made |
| `t30` at `N` | 9 passed; `REACH T30-I: 1008` | section 4 | the arithmetic yes; the run no |
| daemon suite at `N` | 86 result lines, 395 passed, 0 failed, 2 ignored | [V2:190] on tree `099c7ff8…` (`<e2>/G/daemon_ga.log`, sha256 `133cf62cd9deb333d4f3f3ee1f41ea4ae847179b8caa5ac730c4f1de94ed1ccb`, 86 `test result` lines [RAN count]); the lane at `N` [S:567] | the line count yes; the totals copied, not re-made |
| why `daemon_ga.log` is the base for (T3) | `X4`'s tree is that run's tree; `X4..N` changes the policy crate's docs, tests and one doc comment, `BACKLOG.md` and `docs/POLICY.md`, nothing the daemon compiles but `known.rs`'s comment | section 0 | [DR] |
| `red_decide_slow` | red at 56.07 ms [V2:139], 59.88 ms [S:541] against 50 ms | — | copied, not re-made |
| longest daemon socket path | 63 bytes [DR: the second check's 75 bytes with a 31-byte tools path [V2:21], less 12] | — | NOT re-made: compute it (brief section 3) |
| (G) | if `main` is still `MN`: `N` holds it (`merge-base --is-ancestor MN N` rc 0 [RAN]): a fast-forward, nothing to build | section 0 | the ancestry yes |

## 6. The lane's record of the round (for cell (E)) [RAN: `stat -f '%SB | %Sm' -t '%H:%M:%S'` of each log in `<lsw4>/logs/`; counts by `/usr/bin/grep -c -i` with the fixed strings named]
| step [S] | log | born / changed | `rustc 1.100.0 (0ef1bc386 2026-11-09)` | `Compiling coagent-policy v0.0.1` | `exit=` |
|---|---|---|---|---|---|
| B docs tests [S:448-451] | `b_t12`, `b_t25`, `b_t21` | 11:46:29/:43, :43/:44, :44/:45 | 1 each | 1 each | 0 each |
| C fmt [S:459] | `c_fmt` | 11:47:00 / 11:47:01 | 1 | 0 | 0 |
| C1 [S:473-484] | `c1` | 11:53:41 / 11:53:53 | 1 | 1 | 0 |
| C2 yw / yd / yg / my3 [S:497-502] | `c2_yw` … `c2_my3` | 11:54:13/:24, 12:00:04/:09, :29/:34, :54/:59 | 1 each | 1 each | 101 each |
| (b) red script [S:527-543] | `red`, and `<lsw4>/red-normal.log` | 12:24:10 / 13:14:47; normal log 12:44:48 / 13:14:47 | 1 | 0 in `red.log` (the script's inner build) | 0 |
| (b2) [S:546-557] | `b2_w`, `b2_x4` | 13:20:27/:41, 13:21:02/:19 | 1 each | 1 each | 0 each |
| (c) [S:559-570] | `d_bins`, `d` | 13:21:39/:50, 13:22:10 / 13:52:59 | 1 each | 1 / 0 (same target) | 0 each |
| (d) [S:572-580] | `d_fmt`, `clippy` | 13:52:59 / 13:53:06, 13:53:27 / :33 | 1 each | 0 / 0 (clippy checks) | 0 each |

Readings [DR]: `W` (11:46:50) after the docs tests, `T` (11:47:10) after `c_fmt`, and C1 to C2 (11:53 to 12:01) after `T`, as `<a4>` ordered ("the proofs below run on `git archive` copies of `T`, so `T` comes first" [A4:234]); each build into an empty target took 5 to 12 seconds by `stat` (the second check's builds were of the same order [V2:89]); the daemon build of 117 crates in 11 s [S:563]. Not read by the drafter: the logs' contents beyond the counts above; the `Compiling` lines' tree paths; `red-normal.log`'s counts; the lane's `void.py`. The lane's own notes: its folder name `/private/tmp/kt4-235877` is 23 bytes, not the order's 19 [S:400] (the order's figure could not hold for any 6-hex name: `/private/tmp/kt4-` is 17 bytes [DR]); one `cd /dev/null` slip [S:518]; a `tee` line in `pgrep` after C2 [S:472].

## 7. This drafter's suspected weak points (confirm or reject each)
1. **"an excluded name in the input is denied", for a name the scan does not reach** [DR from section 3 clause 3]. The scan reads the first 1 200 characters of the input's canonical JSON, keys sorted. So `{"a": "<1 300 letters>", "b": ".env"}` (or a name past the window in a nested string, or after a long key) is, by reading, NOT denied with `**/.env*` excluded; in a mode view, bound, link open, it would be ALLOWED. `docs/POLICY.md:662` (§8's table) states the window for "free text checked against the exclusions" ("Text after the first 1 200 characters of a field: not checked against the exclusions") and that a name glued to other punctuation is not a piece; the five places do not repeat either limit, and §3's row for the two names says their target is "the full input". The first check found no input of these names that reached an oversize bound [V1:52]; neither earlier check put an excluded name past the window. Your (P) settles it; the brief's RULED 3 (a) and its line "A limit the same document states elsewhere does not save a clause" grade it. The words are `<a4>`'s, letter for letter [A4:66]: a finding, if any, is also against the coordinator.
2. **The flag's position.** Both readers of the flag read the top-level key only (`action.rs:671-674`, `owner_mode.rs:88-91`); a nested `{"x": {"dangerouslyDisableSandbox": true}}` is not a flag the host acts on [DR]. Whether "a `dangerouslyDisableSandbox` of JSON `true`" reads as covering it: (W) decides, by RULED 3.
3. **Other refusals the sentence does not name** for a bound call with the link open: stopped and paused (denied in both views [V2:180]); the free text over scan B's bound (denied as too large, `action.rs:661`); none of them makes the sentence claim more protection [DR]; the sentence's list after "on another ground:" may read as complete: RULED 3 (d) at most.
4. **The four rows hold one spelling each** [RAN counts in `t30`: `".env/."` 0, `".env\\"` 0, `".env{"` 0, `".env["` 0, `"x\\y/.env"` 0, `"a/{b,c}/.env"` 0, `default_exclusions` 0; the two row arrays READ whole at `t30:786-818`]: the guard is seen from the "none" side by `.env{,.local}` only (both braces), the skip by `.env/..` only, the whole-glob guard by `{src,lib}/.env` (a brace in the FIRST part) only; a relative `cwd`, a `path` field, the default exclusion list and other credential names through the fallback are in no row. Section 4's MY-2, Z-a, Z-b, Z-c each survive by reading.
5. **The `OTHER_GLOBS` rows compare `code(d)` and `a.targets`** (`t30:878-893`): `code` holds the decision kind, an ask's tier and reasons, a refusal's text (`t30:137-150`); a mutant that changes a card's target list without changing the action's targets is not possible here (the card's targets come from the action) [DR].
6. **The daemon entry (block B)** [RAN over `<lsw2>/closing/c_M_test.log`, a key-by-key comparison by program of the `left:`/`right:` objects at `:394-395`, control: a planted change reported]: 48 keys each; the one difference is `last_proven_frame_s` `Number(1)` against `Number(0)`; `panicked at crates/coagent-daemon/tests/gb_call_bound.rs:221:5` (`:392`); `test result: FAILED. 9 passed; 1 failed` (`:402`). The three fields named are `crates/coagent-daemon/src/engine.rs:1543-1545` at `N` (`elapsed().as_secs()` each); `counts()` (`gb_call_bound.rs:71-75`) leaves them out by its own doc. "not reproduced in 17 runs of the independent check on four trees": the second check's samples 6 + 5 + 5 + 1 on `H`, `H0`, `M` and the merged tree [V2:141-147]. "green when re-run alone": the lane's claim from the previous round, not read.
7. **The commit message of `T`** ("four rows that pin the rules of the glob fallback") is wider than the rows (point 4); commit messages are graded (b) to (e) only (brief RULED 3).
8. **The round's other new words:** block C says each row "was shown red under one mutant … and green without it" (the lane's C1/C2 logs; your (M) re-shows it); "no `cfg` variant and no row of the red script names them" (`red-controls.sh` blob-equal at `H` and `N`, section 0); `t30:807-808`'s comment ("`.env{,.local}` holds a brace in its last part, so it gets no target (a limit, recorded in BACKLOG)": the F-1 note's still-open list at `BACKLOG.md` names it [READ]; "`/src/main.rs` is refused by the pattern splitter and its last part names no credential file": `src/glob.rs` refuses a leading `/` (an empty first part) [V2:40]).

## 8. What `main` means for cell (G) [RAN at 14:03:59]
`main` = `MN`; `N` holds it (`merge-base --is-ancestor MN N` rc 0; `N MN` rc 1). If `main` has not moved at your read, (G) step 2's first row applies: a fast-forward, nothing to build. If it has moved, none of the figures here applies: derive your own; `<a4>` Final said "no second merge in this round" [A4:322], so a moved `main` is (G)'s business, not the lane's.

## 9. Findings against the coordinator, seeded (confirm, reject or add)
- If weak point 1 holds: the sentence `<a4>` dictated for five places [A4:66] repeats the N5 shape: a refusal list said without the limit the code has (the second check's finding 1 against the coordinator [V2:231], again).
- `<a4>` departure (6) and block C: the four rows get no red row, so the red script cannot show them red; only this check's (M) does.
- `<a4>`'s names line [A4:7]: the lane's scratch folder "19 bytes" cannot hold for a `kt4-` + 6-hex name (23 bytes) [S:400].
- `<a4>` "FOR THE RE-CHECK BRIEF" item 2 calls the slice narrowing a mutant; it edits the test, not the product, so it can only show what REACH counts, not kill or survive (brief RULED 2 (b)).
- `<a4>` Item C's commit message, written by the order ("four rows that pin the rules of the glob fallback" [A4:223]), says more than the rows hold (weak point 7).

## 10. Weigh and report (each its own paragraph in the verdict)
- **(a) N5.** Each clause of the sentence in each view, against your (P) rows and the code line; weak points 1 to 3; whether the second check's NO GO reason is closed.
- **(b) The Major.** Y-W, Y-D, Y-G, MY-3: killed or not, at which line, by which glob; the whole suite under each; MY-2, the slice, yours; the inputs still held by no row.
- **(c) The merge-in and the scope.** `X4` holds `main` and the lane and nothing else; `X4..N` inside its four files.
- **(d) The suites and the daemon.** Your figures beside section 5's; `gb_c_…` if it went red.
- **(e) The lane's record.** Your run table beside section 6.
- **(f) Merge readiness**, with the `main` you read.

## RULED BY THE COORDINATOR
DRAFT: the drafter's proposals, for Friday to rule; binding once sent (the sent time is in this file's first line). Where two rows could fit one result, the row that NAMES the mutant applies, and only it.
1. **Y-W, Y-D, Y-G, MY-3:** the brief's RULED 2 (a); the expected line and glob are section 4's. A first red of (i) on another of the four new globs, at a check of the same property: killed, a Note against section 4.
2. **MY-2 and the slice:** the brief's RULED 2 (b). **Z-a, Z-b, Z-c, or any of your own:** the brief's RULED 2 (c) and (d).
3. **Weak point 1:** graded by the brief's RULED 3 (a) if a run of yours shows the input allowed in a mode view; §8's statement of the window does not change the grade [DRAFT: Friday's ruling on the drafter's QUESTION 1].
4. **The lane's record** (section 6): the brief's RULED 6; the folder name's length, the `cd` slip and the `tee` line are Notes at most.
5. **Cell (G):** the brief's RULED 7.

## NOT READ / NOT ESTABLISHED (this file's drafter)
NOT READ: `<lsw4>`'s logs beyond the `stat` times and the four counts of section 6; `<lsw4>/void.py`, `scope/`, `scan/`; `<e2>` beyond `bin/mk_mut.py`, `M/mut_make.out`, the listings of `S/`, `G/`, `O/`, `C/`, and the counts and hashes of `S/list_h.txt` and `G/daemon_ga.log`; `src/glob.rs`; `src/patterns.rs` (the nine `Anywhere` credential patterns are the second pair's AFTER-BLIND's list [V2:40]); `engine.rs` outside `:410-425`, `:600-610`, `:775-800`, `:920-935`, `:1037-1112`; `t30` outside `:1-75`, `:137-150`, `:780-916`; `crates/coagent-daemon/tests/common/mod.rs` and `p1p_support/mod.rs` (the socket forms); `bypass_common`, `owner_common`; the Grep arm's handling of a relative `cwd` beyond `action.rs:362-384`; `docs/POLICY.md` beyond `:160-166`, `:264-274`, `:662`, `:818-830`, `:868-882` and `grep` hits.
NOT ESTABLISHED (all [DR], unrun): every expected red and survivor of section 4; that an excluded name past the window is allowed in a mode view (weak point 1); that the whole suite under each of the four is otherwise green; the socket length; every count copied in section 5; what a relative `cwd` does to a `Grep` with a credential `glob`; whether `main` moves before (G).
