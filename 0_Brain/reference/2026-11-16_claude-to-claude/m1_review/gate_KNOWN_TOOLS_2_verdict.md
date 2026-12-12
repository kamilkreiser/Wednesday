VERDICT: NO GO — head 88fd7ba855d8a0b8364c385ab66a68178a434e87

## BLUF
1. **The first check's NO GO finding (F-1) is closed:** a `Grep` file filter such as `/.env`, `./.env` or `.env/` now gets the same answer as `.env` in every state I ran (0 of 90 states off for each of its seven spellings; 0 answers looser; nothing else moved).
2. **One new NO GO reason (N5), words only, no code fault:** five places say the two peer-read tools are refused in *both* modes for "a relative working directory". In the both-agree mode they are allowed. F-3 is therefore not closed. F-4, F-5 and N-2 are closed. Four mutants were killed; four others survive (one Major against the lane's tests).
3. **Suites at `H`:** red script 88 of 88 red, normal build green; policy suite 316 passed, 0 failed; daemon suite 395 passed, 0 failed, 2 ignored.
4. **`gb_c_another_sessions_witness_is_not_consumed`:** not reproduced in 17 samples, so its cause is not shown. The code offers a clock effect: the test compares a whole-seconds counter between two reads.
5. **Scope and merge:** the round is inside its five files; the merge-in holds `main` and the lane only. With `main` at `1d4f136d` (10:41:02) the one conflict is `BACKLOG.md`, resolved by program, and the merged tree passes the daemon suite exactly as `H` does (395 passed, 0 failed, 2 ignored).

**What has to change:** the sentence in five places (closed fix list below). Its words came, letter for letter, from the fix order.

## Section 0 facts
| fact | value |
|---|---|
| `H` / `H0` / `D` / `M` | `88fd7ba8…` / `75805f2e…` / `82617aee…` / `fc59c31c…` |
| `X` (the one two-parent commit) | `8d4b3194f895f41025558b38c8c613a5346ca4af`, parents `H0` then `M` |
| `ls-remote` 08:42:21 | `known-tools` = `H`; `main` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= `MN`) |
| `ls-remote` 10:41:02 | `main` = the same (= `MG`) |
| ancestry | `H0`→`H` 0; `M`→`H` 0; control `H`→`MN` 1 (the lane has not landed) |
| lane's last two lines | `Head SHA: 88fd7ba8…` / `READY FOR QA KNOWN-TOOLS` |
| longest daemon socket path | 75 bytes (limit 103) |
| toolchain | `rustc 1.100.0 (0ef1bc386 2026-11-09)`, 12 CPUs |

Full text in `STATUS_QA_KNOWN_TOOLS_2.md`. No STOP was raised.

## BLIND LIST, both times and the two comparison lists (copied from STATUS by program)

### BLIND LIST (written Sat 12 Dec 2026 08:48:38 AEDT)

**File list of `git diff X H`** (my command: `git -C <repo> diff --numstat X H`; 5 paths):
```
2	0	BACKLOG.md
17	3	crates/coagent-policy/src/action.rs
1	1	crates/coagent-policy/src/known.rs
23	6	crates/coagent-policy/tests/t30_own_inbox_tools.rs
10	8	docs/POLICY.md
```
Each OWNED by `<lb>` section 5: `BACKLOG.md` (OWNED: "and `BACKLOG.md` (appended only, both sides kept at a merge)"); `crates/coagent-policy/src/action.rs` and `src/known.rs` (OWNED: "`crates/coagent-policy/**` … this brief's closed list: `src/known.rs`, `src/action.rs`"); `crates/coagent-policy/tests/t30_own_inbox_tools.rs` (OWNED: "new `tests/t30_own_inbox_tools.rs`"); `docs/POLICY.md` (OWNED: "`docs/POLICY.md`"). OUTSIDE: none by `<lb>`. (D) lays it against `<a2>`'s Scope after the blind part.

**BL-1 (item 1: the fallback, `src/action.rs:728-746` at H).** `split_pattern` (`src/glob.rs:345-369`) refuses: a backslash anywhere (`:346`); `[ ] { }` anywhere (`:349`); more than 32 `/`-components (`:353`); an empty component, i.e. a leading, trailing or doubled `/`, and the empty glob (`:357`); a `.` or `..` component (`:360`); `**` inside a longer component (`:363`). The fallback (`action.rs:733-739`) reads, from the right, the first `/`-part that is not empty, `.` or `..`; returns None if that part holds `\ [ ] { }`; then the same credential test as the Ok branch (`component_match` of the `Root::Anywhere` CREDENTIALS, `patterns.rs:169-177`: `.env*`, `id_rsa*`, `id_ed25519*`, `id_ecdsa*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `.npmrc`, case folded). Per refusal what it reads: backslash/brace/bracket in an EARLIER part (`a\b/.env`, `{src,lib}/.env`, `[ab]/id_rsa`) -> the clean last part; in the LAST part (`a\.env`, `.env{,.local}`, `.e[n]v`) -> None (guard); >32 parts -> the last part; empty/`.`/`..` parts -> skipped; `**` in a component (`.env**`, `x**/id_rsa`) -> that part as written (`.env**` matches `.env*`); `""` -> None. t30 (i) rows at H that go through the fallback: `/.env`, `./.env`, `a/../.env`, `a//.env`, `.env/`, `/x/.env`, `../.env` (`t30:793-799`); the fallback reads `.env` from each; every other row (`.env*`, `.env`, `.env.local`, `**/.env*`, `src/.env`, `.ENV`, `*.pem`, `id_rsa` and the OTHER_GLOBS `*`, `*.rs`, `*.env`, `env*`) goes through the Ok branch; `{.env,x}` and `.e[n]v*` go through the fallback and stop at the guard. Broken forms and whether (i) sees them: (a) read the FIRST qualifying part (`split` for `rsplit`): SEEN (`a/../.env` -> `a`, `/x/.env` -> `x`); (b) no skip at all (`rsplit('/').next()`): SEEN (`.env/` -> empty); (c) skip only empty parts, not `.`/`..`: NOT SEEN (no row ends in `/.` or `/..`; `.env/.`, `id_rsa/..` would differ); (d) the guard removed or narrowed (one of `\ ] }` dropped): NOT SEEN by the CREDENTIAL rows (none holds one in its last part) and NOT SEEN by OTHER_GLOBS (`{.env,x}`, `.e[n]v*` match no credential pattern even unguarded); `.env{,.local}`, `.env]`, `a\.key` would differ (stricter); (e) Err -> None (fallback removed): SEEN (all seven); (f) the Err branch skipping the credential test (any last part read): NOT SEEN by (i) (the Err-branch OTHER rows stop at the guard). Observation: my (P) rows of each spelling; my mutants (BL-8). Cell (P), (M).

**BL-2 (item 2: what can differ from X).** By reading, `glob_credential_name` is called only from the `Grep` arm (`action.rs:373`, the one call site; `git grep`), only for a STRING `glob` (`str_field`), and the Ok branch is byte-equal to X's (`.ok()?.pop()?` = `Ok(mut parts) => parts.pop()?`). So an answer may differ from X ONLY for a Grep whose string `glob` the splitter refuses AND whose fallback part matches a credential pattern: the round's class; it adds one `PathRole::Read` target `<root>/<part>` (raise-only by the engine's max over targets, `engine.rs` assess). Ways it could be looser or outside the class: a new Read target could turn an earlier refusal class into Credential (same rank, text change), or a deny into an ask if the engine took the FIRST target's answer (it does not, by reading; to be shown by (P)); a non-Grep tool, a Grep without `glob`, a non-string `glob` and every Ok-branch glob must be EQUAL to X. Observation: (P) rows for absent/non-string glob and every refusal kind, comparer LOOSER/outside-class report; (F1) cells. Cell (P), (F1).

**BL-3 (item 3: t30 (i) `:837-841`).** In a mode view with the link Open, a CREDENTIAL row must be `owner_refused_as(d, Credential)` (`owner_common/mod.rs:118`: exact `RefusedInAllow{reason}` text == `RefusedClass::Credential.text()`) or `refused_as` (`bypass_common/mod.rs:75`: exact `BypassRefused{reason}` text). Accepts only that exact text; refuses an allow, an ask, a deny of another kind, and any other class's text. Credential is FIRST in `RefusedClass::ALL` (`bypass.rs`), so a row carrying any other class too still reports Credential; it could pass while "the refusal is not the credential class" only if the credential reason came from a target other than the glob's (e.g. the search root itself) - the OTHER rows (`t30:865-881`, the same search without glob) exclude that for the fixture's root. Before the round it was `code(&d).starts_with("refused:")` (any class). Observation: N-2's control (Credential -> CriticalSpelling in both lines must go red at `:843` on a mode view). Cell (C).

**BL-4 (item 4: moved strict asserts).** (a) `own_peer_reads_ask_every_time_with_no_view`: the strict assert moved from before the decisions to `t30:208`. Under `red_own_peer_read_below_t3` (`action.rs:530`: no mark, past the choke point, T2 with a session option) the first failing line should be `t30:205` (the `red_card_no_reason` panic, "not the red card: tier=T2 …") on the first input `{}` - a check of the decision. It could pass at H with a wrong mark only if the decision stays the red card with no reason line: then `:208` still catches a mark other than OwnPeerRead. (c) `a_command_field_makes_either_call_a_terminal_command`: strict asserts moved to `:430-437`. Under `red_own_peer_read_strict_on_command` (`action.rs:503`) zshrc stays a hard deny (step 6), npm test stays T3 with no view, and the first failing line should be `t30:422` (`!is_allow(&d)`, "npm test owner StillAsk at Console: Allow …") - a decision check. It could pass at H with a wrong mark only if no mode allows the call: then `:436` catches it. Observation: cell (C) by-hand rows, first `panicked at`.

**BL-5 (item 5: words).** Changed sentences: `docs/POLICY.md:165` (§3 row), `:266-270` (§3a), `:870-875` (§11), `src/known.rs:108` (doc), two appended `BACKLOG.md` lines. The added refusal list "(a sandbox flag, a relative working directory, an excluded name)" is said of BOTH mode views. By reading: owner view refuses any `dangerouslyDisableSandbox` but JSON `false` (`owner_mode.rs:88-91`, `engine.rs:1068`, slot `:1098`) and a non-absolute hook cwd (`owner_mode.rs:92`, `engine.rs:1074`, slot UnresolvedTarget); the both-agree view refuses ONLY a JSON `true` flag (`action.rs:672-675` `sandbox_disabled`, `engine.rs:606-607` -> Reason::SandboxBypass) and does NOT see a relative cwd for a call with no own path target (`engine.rs` `unresolved` skips Tool/Raw/InText targets; `owner_cwd` is owner-only). An excluded name in the input: step [5] `Deny(Excluded)` in every view if the input's free-text words (InText targets) hold it. So the sentence may be WIDER than the code for the both-agree view (relative cwd; a flag `"yes"`, `1`, `null`). BACKLOG F-1 note: "these seven spellings get the answers `.env` gets (`t30` rows (i), measured)", "`{src,lib}/.env` is read the same way (measured once, not pinned)", and the still-open list. Observation: (P) rows for each refusal × view; (W) table. Cell (W), (P).

**BL-6 (item 6: the merge).** `git diff --name-only H0 X` = 11 paths: `BACKLOG.md`, `crates/coagent-crypto/{build.rs, src/channel_map.rs, src/lib.rs, src/pairing.rs, src/pake.rs, tests/ph_noise_peer.rs, tests/ph_pake.rs}`, `crates/coagent-proto/src/handshake.rs`, `docs/CRYPTO-GLUE.md`, `scripts/red-controls-pair.sh`; the daemon depends on `coagent-proto` and `coagent-crypto` (`crates/coagent-daemon/Cargo.toml` at H), both changed by main. Proof X = main + lane: parents; name-list equalities; blob equalities; BACKLOG prefix + suffix; no conflict markers; and X's tree id derived by me WITHOUT writing to `<repo>`: M's `ls-tree -r` with the lane's blobs (H0's) laid over, `BACKLOG.md`'s blob id by `git hash-object --stdin` (no `-w`) of the built file, tree objects hashed in Python in git's format; control: the same hashing of M's and H0's own `ls-tree -r` reproduces `M^{tree}` and `H0^{tree}`. MN past M (`git diff --name-only M MN`): `apps/desktop/**` (outside the root workspace), `crates/coagent-cli/**` (the `coagent` binary: the daemon tests spawn `coagent relay`), `crates/coagent-relay/**` (a daemon dependency and the relay server), `BACKLOG.md`. So the daemon suite does NOT stand for the merged tree: (G) builds and runs it. Cell (X), (G).

**BL-7 (item 7: `gb_c_another_sessions_witness_is_not_consumed`, `gb_call_bound.rs:207-236` at H) = my (O) plan.** It compares the WHOLE `run.status(h)["session"]` object before and after one `inbox_read` (`:219`, `:224`), while the file's own `counts()` helper (`:71-75`) says the session's "clock fields … move on their own". The session JSON (`crates/coagent-daemon/src/engine.rs:1503-1560` at H) holds `not_connected_since`, `last_proven_frame_s`, `oldest_unacked_s` (`Instant::elapsed().as_secs()`, `:1540-1542`), and `connected`, `peer_present`, `reconnects`, `epoch`, `resyncs`, `stale_frames` that move with the link. Causes and what tells them apart: (C1) an elapsed-seconds field crossing a second boundary (or a fresh proven frame resetting it) between the two status reads - the failing line is `:224` and only those keys differ (step 2's key diff); more likely under load (a longer window); appears at H, H0 and M alike. (C2) a reconnect/peer-presence change under load - `:224` with `connected`/`reconnects`/`epoch` keys. (C3) the hook's decision (the policy crate, the lane's change: INBOX_READ now `OwnPeerRead`, no reason line) - the failing line would be `:216`/`:217` (`decision() == "ask"`), H only. (C4) the witness slot TTL lapsing under load - the opposite read `:227` (`ok` false). (C5) delivery or pairing too slow (`setup`, 30 s) - a `wait_until` panic. (C6) main's crypto/proto change (`H0..X`) - reds at M and H, never H0. (C7) a leftover process or port of another test/run - `pgrep` and the run folder. (C8) the gate's own witness/taint file timing (`gate.json`) - `:220`. Plan: five runs of the whole `gb_call_bound` binary per tree in order H, H0, M (x5), load read before, `uptime` after, `finished in` seconds, pgrep after; every red: key diff by program, run folder kept, `*.stderr` tails. Reading: whether `git diff M H -- crates/coagent-policy` is on the path: yes only through the hook's decision on INBOX_READ (`:216-217`). Step 4 only if red: a copy of H whose `:224` comparison leaves out the field my diff names.

**BL-8 (item 8: my mutants, at most 3; the AFTER-BLIND's mandatory ones count toward 3 and may displace these).**
- **MY-1** (from BL-1 (c)): `crates/coagent-policy/src/action.rs`, anchor `.find(|c| !c.is_empty() && *c != "." && *c != "..")?;` -> `.find(|c| !c.is_empty())?;` (`.` and `..` no longer skipped). Expected: no lane test red (SURVIVES) - no t30 row ends in `/.` or `/..`; `.env/..` gets X's answer.
- **MY-2** (from BL-1 (d)): same file, anchor `if part.contains(['\\', '[', ']', '{', '}']) {` -> `if part.contains(['[', ']', '{', '}']) {` (a backslash in the last part no longer stops the fallback). Expected: SURVIVES (no t30 row holds a backslash); `a\.key`, `.env\` get a read target (stricter).
- **MY-3** (from BL-1 (f)/BL-2): same file, the Err branch returns its part without the credential test: anchor `            part.to_string()\n        }\n    };` -> `            return Some(part.to_string());\n        }\n    };` Expected: SURVIVES at t30 (Err-branch OTHER rows stop at the guard); a refused glob like `/src` gains a Read target (outside the class).

Blind list complete: Sat 12 Dec 2026 08:48:42 AEDT
AFTER-BLIND first opened: Sat 12 Dec 2026 08:48:43 AEDT

### After the blind part: read WHOLE (08:48:43 to 08:49:57 by `date`)
Read: the AFTER-BLIND; `<a2>`; `<a3>`; `<v1>` (219 lines); `<ls>` from `## ADDENDUM-2 (main taken in; the fix round after the NO GO)` (line 176) to its end (393); `git log --first-parent --format='%H%n%B' H0..H` (5 messages); the second readers' findings on `<a2>` and `<a3>`; the first check's AFTER-BLIND; from `<e1>`: `P/qkt_probe_v3.rs` (sha256 `e552b32e3b6573019c8d25e07d9a1fabe178cd5c3004454fec2fa4cba86b7a0b`, = the AFTER-BLIND's figure), `M/x1.diff`, `M/x7.diff`, `M/x8.diff`, `F/frun.sh`; `F/kt_diff.rs` sha256 `4a9567f0ea181fe776eb4b5eedb057cd3d419976b568243748d599b7510ff0df` (= the AFTER-BLIND's figure; read in (F1)). The lane's words are CLAIMS.

**Corrections to my blind list from what I then read:** BL-7 gave the compared lines as `:219`/`:224`: by `grep -n` at H they are `:216` (`let before = …`) and `:221` (the `assert_eq!`) - corrected. Nothing else of the plan changes but this: the lane's red at M names `last_proven_frame_s` 1 vs 0 (a CLAIM), consistent with my cause C1.

**Items the AFTER-BLIND holds that my blind list did not:** (1) Y-W, the whole-glob guard (`glob.contains` for `part.contains`), and its target `{src,lib}/.env`, `x\y/.env` (BL-1 named neither); (2) Y-G (the guard removed whole) and Y-F (Err -> None) as mutants to run (BL-1 named Y-F's form as SEEN, Y-G's as a narrowing); (3) X-1, X-7, X-8 re-applied; (4) weak point 4: `t30` never uses the DEFAULT exclusion list (only `**/.env*`); (5) weak point 6: the lane's `cmp -n` literal, the load-slot slip at 9.09/10.07, two `cd`; (6) weak point 7: `main` moved twice; (7) the `ExactInput { hash: "sha256:…" }` form of the hash in a card's options or an approval (my comparer must mask it too); (8) the lane's red line `:221` and its field.
**Mine that the AFTER-BLIND does not hold:** (1) BL-1's other refusals reaching the fallback: `**` inside a part (`.env**`, `x**/id_rsa`), more than 32 parts, the empty glob, and other credential names than `.env` (`*.key`, `id_ed25519*`, `.npmrc`) through the fallback; (2) BL-5's both-agree flag forms: a `dangerouslyDisableSandbox` of `"yes"`, `1`, `null` is NOT refused in the both-agree view by reading (`classify` reads only a JSON `true`, `action.rs:672-675`) while the round's words say "a sandbox flag"; (3) MY-2 (backslash dropped from the guard) and MY-3 (the Err branch skips the credential test); (4) BL-7's other moving status fields (`connected`, `reconnects`, `epoch`, `peer_present`, `oldest_unacked_s`, `not_connected_since`); (5) BL-6's own tree derivation of `X` with controls.

**My mutant set (at most 3):** Y-D (= my MY-1, the same edit: counts once), Y-W (mandatory), MY-3 (mine). MY-2 is dropped by the cap. Anchors at H counted 1 each by Python `str.count` on `Q/h/crates/coagent-policy/src/action.rs`: Y-D's `.find(…)` 1; Y-W's guard line 1; MY-3's `part.to_string()\n        }\n    };` 1; X-1's `let (kind, mut t) = unknown_shell(c, cwd_path, env, norm);` 1; X-7/X-8's `.any(|p| crate::glob::component_match(p.glob, &last, true))` 1.

## (D) Scope: OK, no N1
| check | result | control |
|---|---|---|
| `git diff X H` | 5 paths, all in the order's Scope | the same filter over `D..H0` prints 8 outside |
| hunks | every removed line accounted for by items 2 to 6; item 4's two lines byte-equal | — |
| `BACKLOG.md` | `X`'s file (444 529 B) a byte prefix of `H`'s (446 245 B); 2 lines appended | flipped byte reported |
| as it will land | `M..H` = `D..H0`, 13 paths; the 8 untouched ones blob-equal at `H0` and `H` | dropped name reported |
| 18 protected sha256 | 17 equal; `t21` differs by exactly its four allowed removed lines | changed hash reported |
| blobs and trees that must not move | all equal | `action.rs` reported |
| `unsafe` / `pub` in added lines | 0 | planted line found |

## (X) The merge commit: OK, no N1
Parents `H0` then `M`. `M..X` = the lane's 13 paths, `H0..X` = main's 11. Every blob is the one its side holds. `BACKLOG.md` = `D` + main's 9 lines + the lane's 32, 0 conflict markers (control: 3 planted, 3 found). My own tree hashing (controls: it reproduces the trees of `M`, `H0` and `H`) derives `88c567a3da208ef5a24984285aece402c2643b8c`, which is `X`'s tree.

## (P) F-1 re-attacked: CLOSED (RULED 7 (e)); no N2, no N3
| run | start–end | result |
|---|---|---|
| build `Q/p0` (`X`) / `Q/p1` (`H`) | 08:54:46–:51 / 08:55:16–:21 | exit 0, each log names its own tree |
| run `X` / `H` (light) | 08:55:28–:51 / 08:55:51–08:56:07 | 12 345 rows (mine), 59 206 (first check's probe), both trees |

| comparison `H` against `X` | EQUAL | STRICTER | SAME-RANK | DIFFERENT (target rows) | LOOSER | changed outside the class |
|---|---|---|---|---|---|---|
| my probe | 8 796 | 2 067 | 1 443 | 39 | **0** | **0** |
| first check's probe | 56 273 | 1 414 | 1 484 | 35 | **0** | **0** |

- The seven F-1 spellings: at `.env`'s answer in all 90 states each. `/.env` after the link closed: was `Allow PostSessionRead`, now asks at T3. With `.env` excluded (default list or `**/.env*`): was asked at T0, now `Deny Excluded`. Owner's ALLOW: was allowed, now refused as a credential store.
- Other spellings in the class (`{src,lib}/.env`, `.env/..`, `/id_rsa`, `/server.key`, a 33-part path and others): at their last part's plain answer, 0 cells off. Five have no plain answer to compare with (`/.env\0x`, `a/x**.pem`, `x**.pem`, `.env**`, `/.env ` with a trailing space); they only became stricter or kept their rank.
- Still open, unchanged, as the docs say: `{.env,x}`, `[.]env`, `.e[n]v`, `a\.env`, `.env{,.local}`.
- All must-fire controls fired. One comparer rule (duplicate keys in the first check's probe output) was corrected once, with its own control.
- Outputs over 5 MB stay in `Q/pout/`: `v3_p0.tsv` 21 747 783 B, sha256 `9e885d8cb62724cf87c7e2e87cac0640f9e4867a7e68e5678492d529b11a272f`; `v3_p1.tsv` 21 328 630 B, sha256 `d7025271d280a3719af8586993f26066d1c5823e33060731ca06713da23e4d5f`.

## (M) Mutants: no N2; one Major against the lane's tests
| mutant | what it breaks | result | first red | grade |
|---|---|---|---|---|
| X-1 | a mode may allow a terminal command | killed | `t30:422` | (a) |
| X-7 | case folding | killed | `t30:843`, `.ENV` | (a) |
| X-8 | any last part read | killed | `t30:868`, `*` | (a) |
| Y-F | the whole fallback removed | killed | `t30:843`, `/.env` | (a) |
| Y-G | the last-part guard removed | **survives** | — | (g) |
| Y-D (= mine) | `.` and `..` no longer skipped | **survives** | — | (g) |
| Y-W | guard on the whole glob | **survives** | — | (g) |
| MY-3 (mine) | no credential test in the fallback | **survives** | — | (g) |

Runs 09:00:13 to 09:08:48, each from its own empty target; times and loads in `M/mut_runs.txt`. `t21`, `t22` and `t25` stayed green in all eight. The product at `H` is right on every (P) row, so the survivors are not N2.

## (C) The round's test changes: F-5 CLOSED, N-2 CLOSED (RULED 8 (d))
| row | run | first panic | its own property? |
|---|---|---|---|
| `red_own_peer_read_below_t3` | 10:01:26–:27 | `t30:205:41` "not the red card: Allow" | yes, the decision |
| `red_own_peer_read_strict_on_command` | 10:01:48–:49 | `t30:422:17` "npm test owner StillAsk … Allow" | yes, the decision |
| `red_grep_glob_unchecked` | 10:02:10 | `t30:843:21` `.env*` asked at T0 | yes |
| `red_own_peer_read_untaught` | 10:02:32 | `t30:265:21` refused as untaught | yes |
| N-2's control (`Q/r1`) | 09:10:04–:05 | `t30:843:21`, owner StillAsk view | yes |

**VOID once:** the first four by-hand builds compiled nothing, because the red script had already built them, so no log showed a `Compiling` line. I updated one file's modification time in `Q/c` (bytes unchanged, `cmp` silent) and ran them again; the table is the second set.

READ: `t30` (i) does not cover the default exclusion list, `{src,lib}/.env`, a search path other than the workspace, or any rule of the fallback beyond the seven spellings. (a) and (c) do not cover a relative working directory or a sandbox flag.

## (S) Suites: no finding (grade 9)
| run | start–end | result |
|---|---|---|
| (T1) fmt, clippy `-D warnings`, `--list` at `H` | 10:33:16–10:33:43 | all exit 0; 316 tests |
| (T1) `--list` at `X` | 10:34:12–10:34:30 | 316 tests; 0 removed, 0 added |
| (T2) red script, whole, once | 09:10:39–09:58:24 | 88 rows at `H0` and at `H`; 88 `RED OK`; normal build green |
| its normal build (the policy suite) | within (T2) | 39 result lines, 316 passed, 0 failed, 0 ignored, 0 panics |
| (T3) daemon suite at `H` | 10:03:14–10:32:33 | 86 result lines, 395 passed, 0 failed, 2 ignored, 0 panics |

`red_decide_slow` measured 56.07 ms against its 50 ms bound: red, but by 6 ms. `Cargo.lock` unchanged in `Q/c`. The only warning is the root manifest's unused `rand_core`, older than this round.

## (O) `gb_c_another_sessions_witness_is_not_consumed`: RULED 6 (e), a Note
| tree | samples | red |
|---|---|---|
| `H` | 6 (five in the series, one in (T3)) | 0 |
| `H0` | 5 | 0 |
| `M` | 5 | 0 |
| `H` merged with `main` | 1 (the run in (G)) | 0 |

Series 10:37:09 to 10:38:12, order `H`, `H0`, `M`; 3.31 to 4.73 s a run, 1-minute load 5.86 to 7.21, no process left behind. The cause of the lane's one red is **not shown** by these runs.

READ: the test compares the whole session object before and after (`crates/coagent-daemon/tests/gb_call_bound.rs:216`, `:221`). Three of its fields are whole seconds elapsed, worked out at each call (`crates/coagent-daemon/src/engine.rs:1543-1545`), so a second passing between the two reads changes them. The lane reports exactly that field differing (1 against 0; a claim). The lane's code touches this test only through the hook's `ask`, not through the comparison. Step 4 was not run, because nothing went red.

**BACKLOG at `1d4f136d`:** no entry records this red (three lines mention the test, its file or the field; none a failure. Control: `POLICY-MODE` found 14 times). Entry I would open: "`gb_c_another_sessions_witness_is_not_consumed` compares the whole session status, clock fields included (`gb_call_bound.rs:221`; `engine.rs:1543-1545`), so it can go red when a second passes between its two reads. Seen once at `fc59c31` in the KNOWN-TOOLS fix round (lane's log); not reproduced by the second check. Fix: compare without the three elapsed-seconds fields."

## (F1) Differential: all equal, no N3
Seed 20261212. `X` 10:38:54–10:39:40, `H` 10:40:00–10:40:47; 825 names, 4 276 800 cells each. 188 139 output lines, **0 different** (both sha256 `142c580ae2e0c43e662b8c254af0f8e43e13d5d1df66907bccc2ecff6798cdaa`, 14 176 471 B, kept in `Q/fout/`). The planted one-byte change was caught. The harness has no `glob` input, so this shows that nothing else moved; it does not test the fix.

## (W) The words: one N5
| sentence | evidence | grade |
|---|---|---|
| `docs/POLICY.md:165` (§3 row) | my PEER rows | **(a) N5** |
| `docs/POLICY.md:267-268` (§3a) | same | the same N5 |
| `docs/POLICY.md:871-872` (§11) | same | the same N5 |
| `crates/coagent-policy/src/known.rs:107-108` | same | the same N5 |
| `BACKLOG.md:2322` | same; the note it cites is right for the owner's ALLOW only | the same N5 |
| §11, the re-wrapped rest | unchanged words; no-view rows never allowed | true |
| `action.rs` doc of `glob_credential_name`; `glob_root`'s doc back in place (`:754-755`) | (P) target rows | true; F-4 closed |
| `BACKLOG.md:2321` (the F-1 note) | (P); Y-W surviving matches its "not pinned by a test" | true |
| `t30`'s new comment | read | true |
| unchanged: §3 `Grep` row (`:157`), §10 rule 5 (`:727-731`) | (P), default exclusion list included | true; a Note: `.env{,.local}` is covered only by the second half of rule 5 |

What refuses a bound call of either tool with the link open, measured at `H`:

| | owner's mode (both terminal settings) | both-agree mode (both shell settings) |
|---|---|---|
| sandbox flag `true` | refused | refused |
| sandbox flag `"yes"`, `1`, `null`, `"false"` | refused | **allowed** |
| working directory `rel`, empty, `./x` | refused | **allowed** |
| a file name the owner excluded | denied | denied |
| stopped or paused | denied | denied |

Code: `engine.rs:1068-1080` (the two owner-only checks), `:1082-1088` (looks at path targets only, and these calls have none), `action.rs:672-675` (JSON `true` only).

"never / every / only / always" in added lines: two "every", both in re-wrapped old words that hold.

## (G) Merge readiness: no finding (RULED 9)
- `main` = `1d4f136d…` at 10:41:02, 30 paths past `M`. Only `BACKLOG.md` is changed on both sides.
- Scratch merge: the three trees equal the repository's. One conflict, `BACKLOG.md`. Resolved by program as `main`'s file then the lane's 14 403 bytes; prefix and suffix proved, control fired. Blob `8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67`, merged tree `099c7ff88dd33cb1fa4b0a0819df0ed8bc417b1b`.
- The policy results stand for the merged tree: its crate, the root `Cargo.toml` and `Cargo.lock` are equal, and it depends on no other `coagent-` crate. The daemon results do not (`coagent-cli` and `coagent-relay` differ), so that suite ran there.
- Merged-tree daemon suite, 10:42:39–11:13:18: 86 result lines, 395 passed, 0 failed, 2 ignored, 0 panics. Test by test against (T3): the same 397 tests, 0 different results (control: one changed result is reported).

## (N) Names: no N7
53 added lines (every `+` line but `+++`) and the 5 first-parent commit messages, 86 needles in six spellings. Both controls fired. Hits were generic words only (the commit trailer, "docs", "tests", "server"). Id, card and credential shapes: 0. My first attempt was void (a shell loop stopped early, so only one folder name was given) and was redone.

## The first check's findings
| finding | what the order asked | what my runs show | state |
|---|---|---|---|
| F-1 (NO GO) | fix in code; seven spellings tested | (P): at `.env`'s answer everywhere | **CLOSED** |
| F-2 (Major) | nothing (ruling R-C) | not looked at; my own comparers used | OUT OF THE ROUND |
| F-3 (Minor) | add the refusal list in all places | added, but false for the both-agree mode | **NOT CLOSED** (now the N5) |
| F-4 (Minor) | move two doc lines back | moved, byte-equal | CLOSED |
| F-5 (Minor ×2) | decision checked before the mark | both rows red on the decision | CLOSED |
| N-2 (Note) | pin the credential class | control red where it must be | CLOSED |
| N-1, N-3 to N-7 | nothing | not looked at, but `red_decide_slow`'s margin (N-7) is still thin | OUT OF THE ROUND |

## The points the AFTER-BLIND asks me to weigh
- **(a) F-1.** Closed. The survivors show that the tests hold the seven spellings, not the rules behind them: a later edit could reopen `{src,lib}/.env` (Y-W) or `.env/..` (Y-D) with every test green.
- **(b) F-3 and F-4.** F-4 is closed. F-3's new words are right for the owner's mode and wrong for the both-agree mode.
- **(c) F-5 and N-2.** Closed; X-1, the same behaviour as a mutant, also dies on the decision.
- **(d) The merge-in.** It holds `main` and the lane, nothing more.
- **(e) The daemon red.** Not reproduced, cause not shown, a clock effect is the reading that fits.
- **(f) The counts.** Mine agree with the expected figures but one: the policy suite has 39 result lines, not 36. The lane's own log also holds 39.
- **(g) Merge readiness.** See (G). If `main` moves again and touches a root crate, the daemon suite must run again.
- **Its weak points 1 to 4** are confirmed (`t30` (i) holds no row for them), **5** is the N5, **6** is notes only, **7** is confirmed and handled in (G).

## Findings against the lane
**NO GO, kind N5: the refusal list is said of both mode views and is false for one.**
- Where: `docs/POLICY.md:165`, `:267-268`, `:871-872`; `crates/coagent-policy/src/known.rs:107-108`; `BACKLOG.md:2322`.
- A plain reader takes from it: "in either mode, a call from a relative working directory, or with a sandbox flag, is refused". In the both-agree mode the first is allowed, and so is any flag that is not exactly `true`.
- Reproduce (my probe tree; prints `Allow { why: Bypass … }`): `bash -c 'export COAGENT_TOOLS=/private/tmp/qkt2-88fd7ba/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=/private/tmp/qkt2-88fd7ba/home TMPDIR=/private/tmp/qkt2-88fd7ba/tmpd COAGENT_TEST_TMP=/private/tmp/qkt2-88fd7ba/tt-p1 CARGO_TARGET_DIR=/private/tmp/qkt2-88fd7ba/tp1 QKT2_OUT=/private/tmp/qkt2-88fd7ba/repro.tsv; . /private/tmp/qkt2-88fd7ba/p1/scripts/env.sh; cargo test --manifest-path /private/tmp/qkt2-88fd7ba/p1/Cargo.toml -p coagent-policy --locked --offline --test qkt2_c1 -q; grep "inbox_read.plain.rel.Open:noexcl.Console.both_live" /private/tmp/qkt2-88fd7ba/repro.tsv'`
- The lane wrote these words exactly as ordered, so this is also the coordinator's.

**Major: `t30` (i) pins no rule of the new fallback** (`crates/coagent-policy/tests/t30_own_inbox_tools.rs:786-805`, `:814-903`; code `src/action.rs:729-740`).
- Y-G, Y-D, Y-W and MY-3 survive. Y-W would reopen `{src,lib}/.env`; Y-D would reopen `.env/..`.
- Reproduce: `diff -r /private/tmp/qkt2-88fd7ba/h /private/tmp/qkt2-88fd7ba/y2`, then the (M) command in `Q/y2` with target `Q/ty2` (log `M/mut_y2.log`).
- Fix: add `{src,lib}/.env` and `.env/..` to the credential rows, and `.env{,.local}` and `/src/main.rs` to the "no added target" rows.

**Notes:** the lane's STATUS says 36 result lines where its log holds 39. It also records its own slips: an ordered proof that could not pass, one run started at load 9 to 10, two `cd`. None changes a result of mine.

## Findings against the coordinator
1. **`<a2>` item 5 and departure (7)** dictated the N5 sentence for both modes. The first verdict's fix text (F-3) had the same list without saying which mode it was for.
2. **`<a2>` item 2** sketched the fallback but ordered only rows ending in `.env`. Its own hand walk held the missing ones (`.env/..`, `{src,lib}/.env`, `/src/main.rs`).
3. **This brief, (G) steps 4 and 5:** the merge is made on branch `h`, so `git diff --name-only h HEAD` is always empty and would say "build nothing". I compared with the merge's first parent instead.
4. **`<a2>` item 1d:** its `cmp -n` proof cannot pass on this machine when the files differ in length (READ, from the lane's and the second reader's controls; not re-run by me).
5. **`<a2>`'s raise-only probe** printed a hash that depends on the run's own folder (recorded in `<a3>`). My comparer met the same field.
6. **`<a2>` Closing (c)** accepts one green run alone for a test that failed in the whole suite.
7. **`<a2>`'s merge check** named a `main` that had already moved.
8. **The AFTER-BLIND** copied the lane's "36 result lines"; the log holds 39.
9. **Landing word (iv)** is out of date; my version is below.

## Closed fix list
1. **(N5)** In the four standing places (`docs/POLICY.md:165`, `:267-268`, `:871-872`, `known.rs:107-108`), replace "(a sandbox flag, a relative working directory, an excluded name)" by words that name the mode: "(in either mode: a sandbox flag set to `true`, an excluded name; in the owner's ALLOW also any other sandbox flag but `false`, and a working directory that is not absolute)". In `BACKLOG.md`, which is append-only, add one line that corrects `:2322` the same way.

Nothing else blocks. The Major's four test rows are worth adding in the same round. A re-check needs the five sentences against the table in (W), `t12_docs` and `t25`, and the scope; the PEER rows need not run again if no code changes.

## Merge readiness
**Not ready: one words fix first.** Against `main` at `1d4f136d…`, the merge itself is clean but for `BACKLOG.md` (both sides kept). The merged tree's daemon suite is green and the policy results stand for it. If `main` moves again before landing and touches a root-workspace crate, that suite must run again.

## For the owner, in plain words
- **(i) Reading and waiting for messages.** When the mode you switch on yourself is active, your Claude can read the other side's messages and wait for them without asking. It still refuses if the call asks to leave the sandbox, comes from an unclear folder, or names a file you excluded. That mode is not switched on in the product yet.
- **(ii) With no mode on,** it asks you every time on the red question, with no "allow for this session". The line "a tool the gate has not been taught" is gone.
- **(iii) Sending is unchanged.**
- **(iv) Rewritten:** "Nothing else the gate answers changed in this fix, apart from stricter answers to a file search whose filter ends in a secrets-file name written in an unusual way (`/.env`, `./.env`, `.env/`, `{src,lib}/.env`). It now asks on the red question, or refuses when you excluded that file, as `.env` already did."
- **Still not protected:** a filter that hides the name in brackets, braces or a backslash (`[.]env`, `.env{,.local}`), a filter of just `*`, and the separate file-name search tool's own pattern.
- **What nobody has seen:** this question shown by a real Claude Code session, on any computer.

## Notes against this check
- My context was compacted during (T3), and I wrote the (T3), (T1), (O), (F1) and first (G) entries in STATUS before re-reading the brief as it requires. I then re-read everything and corrected two entries.
- I copied evidence files before reading them all. They were then reviewed and scanned; nothing had to be removed.
- One read-only `cd` in my own shell. A few ordinary text tools (`touch`, `gzip`, `tee`, `awk` and similar) that the brief's list does not name.
- Void and redone: the first by-hand builds of (C), the first names scan of (N). One comparer correction in (P).

## What was NOT checked
- A real Claude Code session; Windows, and `CLOCK$` on Windows; the desktop app.
- Everything the order left out: F-2 (`compare.py`), Notes N-1 and N-3 to N-7, C-1 to C-7.
- Anything on `main` after 10:41:02.
- (O) step 4 (no red to explain). No cell was cut.
- `scripts/check.sh`, whole-workspace tests, the daemon's and the pair's red scripts (not asked for). The merged tree's policy suite was not run: its results stand by equality.

## What `Q` holds
`/private/tmp/qkt2-88fd7ba`, 5.5 GB: the trees, targets, logs and large outputs. Its `tools/tmp/` holds key files the test daemons made; nothing was copied from it. A restart empties it. The logs and my own probe's rows are in the evidence folder; the first check's probe outputs and the (F1) outputs would have to be run again, and so would the reproduction commands' trees.
