Second reader, OWNER-PIPE-D ADDENDUM-1 (base 1d4f136), 2026-12-12. R = coagent `2_Project_Files`; O = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c; N = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac. Read whole: candidate (26 lines), drafter notes (53), brief (296). Read verbs only in R; no fetch.

## Result
Majors: 0. Minors: 6. No disagreement with the drafter on any figure I re-made. FINAL: 26 lines, `@@LSREMOTE-LINE@@` exactly once (grep -o -c = 1).

## a. Reads re-made independently (all agree with the drafter)
1. [RAN] `merge-base --is-ancestor O N` rc 0; `rev-list --count O..N` = 32.
2. [RAN] `diff --stat=200 O N`: 59 files, 9482+/150-.
3. [RAN] 24 protected files, `show N:<p> | shasum -a 256`: every prefix equals brief section 4 (Cargo.toml 6c9a3906… through unix.rs 4307c723…).
4. [RAN] Every file the lane EDITS, at N (sha256 / lines / numstat O..N / commits O..N touching it): main.rs 24a4e736…c01c / 391 / none / 0; lib.rs 2a23d5ea…a1f9 / 45 / none / 0; build.rs 8a69966b…4c66 / 457 / none / 0; red-controls-daemon.sh aa2ac6c7…dfaf5 / 358 / none / 0; docs/DAEMON.md 425f56aa…8ed9 / 1226 / none / 0; docs/M0-OUTCOMES.md 3e88464b…c659 / 460 / none / 0; BACKLOG.md ca7ddf72e0ff6371debd09a5e8a2f75be32608b20d5d209011c6a418ea2a9be6 / 2446 lines, 462494 bytes / 179+ 0- / 13. Control of the same form: docs/CRYPTO-GLUE.md 21+ 3-.
5. [RAN] BACKLOG prefix: `show N:BACKLOG.md | head -n 2267 | shasum -a 256` = 86ac4394…54ec3 = O's whole-file sha; O is 426922 bytes.
6. [RAN] BACKLOG cited lines at N `sed -n 2240,2258p`: ":2242 [ ] SERVICES: a daemon that reports another pid in its status answer is not caught" (to :2246) and ":2252 [ ] SERVICES: a started daemon that stops answering…" with "or its socket name removed with nothing in its place" (to :2256). Same as the brief.
7. [RAN] The twelve Item-0 paths, `diff O N -- … | wc -c` = 0.
8. [RAN] `diff --name-only O N --` crates/coagent-daemon, -ipc, -hook, -mcp, -policy, docs/DAEMON.md, docs/M0-OUTCOMES.md, the red script, scripts/windows, scripts/check.sh, rust-toolchain.toml, Cargo.toml, Cargo.lock, apps/desktop/src-tauri/src/service, CLARIFICATIONS.md, spikes, preview: 0 lines; control of the same form (daemon + BACKLOG.md + apps/desktop/src-tauri/src): 10.
9. [RAN] Created paths: `ls-tree -r --name-only N -- crates/coagent-daemon | grep -i -c -E 'src/owner\.rs|tests/op_'` = 0, control (`tests/dn_|src/engine\.rs`) = 9; whole tree for `owner.rs` / `op_*.rs` / `op_support`: no line, control `wz_*.rs` = 7.
10. [RAN] `log O..N` subjects: WIZARD (23b11ba … 82617ae), LINK-UI (13c431e … 179f738, 00afbf1), PAIR-HARDEN (16aae6d … fc59c31), RELAY-NOTES (d6113dd … ec3e8ac, 1d4f136). All four in N, as the candidate says.
11. [RAN] Appended BACKLOG text (:2268-2446) grepped for coagent-daemon|owner|daemon.sock|peer_cred|stdout: 18 hits, every one "the owner" (the person) by eye over the printed context; none names the daemon crate or the channel. The rand_core entry (:2270) agrees with Item 6's "[CF] rand_core warning at every base"; root Cargo.toml unchanged.

## b. Citations compared
The brief's whole-file figures: 24 sha256 (equal), 7 reference sha/line counts (six equal, BACKLOG changed and covered), build.rs 457 / red script 358 / ROWS 217 / eight variables / row counts by variable / W-7 and W-8 hit lists (files blob-equal, so equal), BACKLOG 2267 (twice: section 1 line 47 and section 4 line 193). No test count is given as a number in the brief.

## c. Partition
Creates: none exists at N. Edits: only BACKLOG.md touched by the 32 commits (13, append). By the brief's text, build.rs and the red script are shared with SCANNER-WIRE and DAEMON-LEFTOVERS, docs/DAEMON.md with both (OP-9), BACKLOG/M0-OUTCOMES with every lane. Extra read in B: KNOWN-TOOLS's brief forbids docs/DAEMON.md (its :112) and AUDIT-NOTES's brief only cites the red script (its :11); no further overlap found by that grep.

## Findings
Minor 1. The brief's second BACKLOG figure, section 1 (brief :47, "BACKLOG at `d3f9f3f` (2267 lines …)"), is not named by the candidate. It is tagged "at d3f9f3f" so it stays true, which is why this is Minor and not Major; named in the FINAL so the seat does not read 2267 against its 2446.
Minor 2. Two sentences applied to a non-zero twelve-path diff: candidate section 2 bullet 2 ("Any other figure: the brief's own rules apply", i.e. the brief's Note-and-continue for build.rs lists, red rows, DAEMON.md outside §7/§8) and candidate section 4 (STOP Q1 for a cited line that reads differently). Repaired: between two fixed commits any other figure means the addendum is wrong; the FINAL says it replaces the brief's Note rule for that diff and STOPs Q1.
Minor 3. No sentence applied when the BACKLOG figure differs from section 3's, or when a lane-created path already exists (section 4 excluded section 3's two rows; nothing covered created paths). Repaired: FINAL section 4's one sentence covers cited lines, section 3's figures, section 2's replaced figures and created paths, and says it alone governs them.
Minor 4. Step 3 covered "any other SHA" only; an `ls-remote` error, empty output or a failed fetch met no sentence. Repaired ("anything else (another SHA, an error, nothing), or `git fetch origin` fails"). Step 3 also did not say where the STOP line goes; now "in STATUS, as its last line".
Minor 5. Claim wider than read: "every file the brief cites is byte-identical" includes files outside R (vendored tokio, STATUS files, sister briefs). Narrowed to "every file of the product repository", with one sentence saying the rest was not re-read.
Minor 6. PARALLEL SEATS listed only the still-open lanes and did not state MEASURE-3 / APP-NOTES / WIN-SECURITY / CONVERSATION / PEER; replaced by Friday's ruling 4 paragraph, stated as replacing the brief's statuses only (ground lists stand). The unchanged-path list was widened to what I ran (scripts/windows, rust-toolchain.toml, the app's service folder).

## Rulings applied
1 (STOP on another main): applied; safe. Label `STOP Q1` fits the brief's Q1 ("the cut") and its bound (Q1 once; a repeat after an addendum is `STOP Q1 AGAIN`, brief section 6); step 3 stops before Item 0, so it and section 4's Q1 cannot both fire in one run. 2 (Item-0 diff keeps O): applied, said explicitly; safe (diff is 0 either way). 3: applied. 4: applied as one paragraph. 5: token kept once (line 4). None unsafe.

## What I changed
Section 1 steps 1 and 3; section 2 bullets 2, 3, 4 and 5 (ruling 4); section 3 row 2 (sha named); section 4's sentence. Nothing else.

## NOT checked
Files outside R (vendored tokio, STATUS_WIN_FOLLOWUP.md, notes 35/35b, the sister briefs beyond two greps). Remote main at issue time (no ls-remote run by me; Friday fills the token). Whether the open lanes' branches already touch this lane's files (worktrees not read). Whether `win_rules`, `win_datadir`, `win_guest` test targets exist (daemon crate blob-equal, so whatever held at O holds at N). The ROWS count and variable list re-counted only through file equality (sha256 equal), not by a new count.

## Questions for Friday
1. Brief :296 ("the block names every red variable present at your base and the three sister variables the second read lists") and Item 10 ("plus whichever of the sister lanes' variables has landed at your base"; later ones by merge-in addendum) differ now that SW and DL are absent at N. Does the new `COAGENT_RED_OP` block's exclusion assert name SW, DL and CV anyway? Recommended: yes, :296 is the later ruling and naming an absent variable costs nothing; one line in this addendum if you agree (I did not add it: it is a ruling, not a repair).
2. Minor 1's line about brief :47: keep it in the FINAL? Recommended: keep (one sentence, prevents a false STOP).
3. Section 4's widened sentence makes every mismatch a `STOP Q1`, including figures the seat may only meet at section 8 (the BACKLOG prefix). Accept? Recommended: yes; at a fixed base no mismatch is expected, so any one is a misread to settle before edits.

The seat can act on the FINAL as it stands once Friday fills `@@LSREMOTE-LINE@@`.
