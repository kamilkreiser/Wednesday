STATE: DONE Sat 12 Dec 2026 16:07:25 AEDT

# APP-LOCK brief: second reader's findings

FINAL: `cp -n` of the DRAFT at 16:02:50, then edited in place. `wc -l -c` FINAL: 168 lines, 30 309 bytes (DRAFT 162 / 26 565).
ls-remote 16:02:57 AEDT: `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main`; no `app-lock` line. Main as briefed; no app-lock branch.

## Friday's answers against the FINAL
- Q-A: was partly applied (the DRAFT had STOP Q3 but did not name the likely answer to the seat). Repaired: 4.3 and RULED R1 now say it.
- Q-B: applied (4.7; RULED R2).
- Q-C: applied (4.4 allowed kinds (3); RULED R3).
- Q-D: differed. The DRAFT ran deny with no conditions and did not say fmt was out. Repaired: 4.5 deny is conditional (`cargo-deny` listed in tools, `--offline` in its help, otherwise NOT RUN, never an install or a STOP). There is a fmt line. RULED R4.
- Q-E: applied (4.5 `<tree>` = `<wt>`; RULED R5).

## Checks
(a) Was a Major, now repaired. The 4.1 cells had a gap: exit not 0 with the line present and `Compiling` present was in no row. The "no Compiling" clause is now dropped from the fault row. Three rows now: shown (go on), exit 0 (STOP Q2), other cause (STOP Q2). They do not overlap.
(b) Was a Major, now repaired. The diff named no ref (`git diff --numstat` bare), so it now names `7034b233…`. The +5 −0 figure is now marked "Expected, UNMEASURED", and a different count of allowed kinds is a correction, not a STOP. The allowed kinds are listed as exactly three. Every `+`/`-` line is now classified in STATUS.
(c) Majors, now repaired:
- 4.3 had no pass row, and there was no rule against using the network. Both added.
- 4.5 had no row for a test that is red once and then green alone. Split into three rows.
- "Lane does NOT fix" was missing for an unrelated failure. Added to the Q4 row and section 2.
- The void-build rerun went into the same target, so it would always be void again. Now it goes into a new `<apl>/app2`.
- The build pass row overlapped the void row. It now needs the `Compiling` line.
- 4.6 had no row for a `cargo tauri --version` mismatch, and the NOT RUN cell overlapped Q5. Rows reordered.
- 4.8/F1 had no pass row and no root-blob check. Added.
- The 4.0 rustc/node STOP said "cut nothing" after the worktree was cut. Reworded.
(d) Was a Major, now repaired. The scope check used `--name-only`. It is now `--stat`: two paths and `2 files changed`, plus `rev-parse HEAD:Cargo.lock` = `ea46eba924903eaa4a40ab3c12b7163ae798b31b` [RAN]. The control was re-made as a `--stat` last line: `65 files changed, 152 insertions(+), 9742 deletions(-)` [RAN]. The prefix check is now Python `bytes.startswith`, never `cmp -n`. 4.7 also had a Blocker-grade defect: the BACKLOG Symptom quoted cargo's message whole, and that message holds the `/Volumes/…` worktree path. The names scan would then STOP Q6. Repaired: the path is quoted cut to `apps/desktop/Cargo.lock`.
(e) OK, with one Minor. `package-mac.sh` sits at `apps/desktop/scripts/package-mac.sh` (ls-tree + grep -i). Line 106 = `pin_out="$(COAGENT_TAURI_CLI_SRC="${cli_src[0]}" cargo test --locked --manifest-path "$app/Cargo.toml" \`, continued at :107 `--test pk_bundler_pin -- --nocapture 2>&1)"`. Also confirmed: :94 `cargo tauri --version`, :111 `grep '^pinned: '`, :218 `cargo tauri build … -- --locked`. Minor: the brief's command had `--locked` before `--manifest-path`, which breaks its own start-form rule. Reordered, with the script's order noted. The script is never run, and nothing is signed or installed. The NOT RUN row now names signing material.
(f) Ran these (read verbs only; they print as the brief says unless noted):
- ls-remote.
- `ls` worktrees (no app-lock).
- STATUS_APP_LOCK count 0. The control APP_NOTES printed **1**, not the DRAFT's 2; corrected.
- `/usr/bin/openssl rand -hex 3`.
- `/usr/bin/which node` → `/opt/homebrew/bin/node`.
- python3.12 -V 3.12.15; `/usr/bin/python3` 3.9.6.
- shasum of the two settings files → 2 lines.
- `df -g` → 31 / 67.
- heavy_runs.sh → 0.
- uptime 4.32.
- registry src → one folder, one `tauri-cli-2.13.0`.
- kit `bin/cargo-tauri` present; `.crates.toml` holds `tauri-cli 2.13.0`.
- `ls tools/cargo/bin` lists `cargo-deny`.
- README :99-101, :106, :107, :108, :110, :111-112, :114-116, :119-120 all re-made.
- `scripts/env.sh` keeps a set `CARGO_TARGET_DIR` (:21) and sets CARGO_HOME from COAGENT_TOOLS (:20).
- Lock counts: scanner 0, daemon 1. `:671`, `:681`.
- Line numbers re-made: roster is **:736-745** and combine `[[package]]` **:747**. The DRAFT said :735-744 and :746, off by one; corrected. Root scanner block :358-361.
- Blob `33ff7ae…` equal at 23b11ba and 7034b233.
- 89d2e8b date. The manifest diff is the one line.
- F1 root control `38 files changed, 6570 insertions(+), 75 deletions(-)`.
- BACKLOG 2473 lines, 468523 bytes.
- The anchor ` "coagent-roster",` occurs 3 times in the app lock (:631, :646, :681). The brief pins it to the daemon's list at :681, so it is unambiguous.
COPIED, NOT RUN: every cargo/rustup command (4.0 rustc -V, 4.1, 4.3, 4.5 ×5 + deny help, 4.6 ×2), `worktree add`, mkdir/ln/cp, commit/push, the names scan, the helpers. Not re-made: the rustc version string `rustc 1.100.0 (0ef1bc386 2026-11-09)` and "no CI" (both copied).
(g) OK. Process listing by `grep -F '<apl>/'` only, with TERM by pid, never pkill or pgrep. Measured: `ps | grep -c -F '/private/tmp/apl-'` printed 2 = the grep plus its parent shell line, so the exception now names the shell line too. `ls /private/tmp | grep -c '^apl'` 0 at 16:03:43, control `'^an'` 5. Targets are under `/private/tmp/apl-…`, with floors 8/2 GiB. The slot rule matches ADDENDUM-3 (two uptime reads 20 s apart, below 8.00). Test scratch is 26 bytes, under 32; the folder is 10 characters, under 16.
(h) Was a Minor, now repaired. Added: no push to any branch but `app-lock`, no `git stash`, no install of any tool, no write under `/Users/`. Present already: never cd, no window or model run, no deploy, publication, signing or spend. The STATUS name and place match the model. On the last lines: the model's exact form (APP-NOTES brief :241, ADDENDUM-3 :398-400, STATUS_APP_NOTES :351-352) is the **full SHA alone on a line**, then `READY FOR QA <LANE>`. It is NOT `Head SHA: <sha>`. The brief follows the model, unchanged. 20-minute IN PROGRESS lines are present.
(i) OK. The file names in the FINAL hold 0 gate words (control `push.log` 1). Was a Minor, now repaired: the Prompts rule now names the addendum form `_coagent_APP-LOCK_ADDENDUM-<n>` … `.md`.
(j) Was a Minor, now repaired. Section 2 now says other lanes take the fix through their merge-in and the seat touches no other branch, worktree or STATUS. The check and the landing were already there.
(k) Cut: section 8 "FOR THE COORDINATOR TO RULE" (it was ruled, so its rules moved into RULED R1-R5) and the NOT READ list (the seat needs none of it). NOT ESTABLISHED is down to one paragraph. The net length still grew 6 lines because of the outcome rows.

Not repaired (Note): 4.0 step 5's settings checksums have no outcome row for a mismatch. Proposed: Friday adds "a mismatch: STOP Q1 with both lines" if wanted.

## ADDED BY THE READER (sentences that set a rule)
1. "Other lanes take this fix through their own merge-in of main after it lands; you touch no branch, worktree or STATUS but your own."
2. "If a locked command fails for a cause other than the lock, that is a STOP with its first error: nobody has built the app at `<B>`, and this lane does NOT fix anything but the lock."
3. "The root lock is untouched: `git -C '<wt>' rev-parse HEAD:Cargo.lock` prints `ea46eba924903eaa4a40ab3c12b7163ae798b31b` (its blob at `<B>` [RAN])." (with the scope check now `--stat` … "its last line begins `2 files changed`")
4. "If the command fails (for example a crate missing from the cache) or leaves the lock unchanged, write `STOP Q3` and wait: never a run without `--offline` and never a network fetch of your own accord. The answer the coordinator will most likely give to an unchanged lock is one un-locked `cargo build --offline` of the app; run it only when an addendum says so."
5. "In STATUS, write every `+` and `-` line of that diff (headers aside) with its kind from the list of allowed kinds below, by the helper's print or by hand; a line with no kind is section 4.9's STOP row."
6. "A different count whose every line is of an allowed kind is written in STATUS as a correction of this figure, not a STOP"
7. "Allowed kinds, exactly three: (1) a line of the added `coagent-scanner` package block; (2) the one added line ` "coagent-scanner",` in `coagent-daemon`'s dependency list; (3) a line of a package block ADDED for a third-party crate at the version the root lock holds for it, listed in STATUS with both versions (none expected: the scanner has no dependency). Anything else (a removed line, a changed version of any crate the old lock held, an added crate at another version) is section 4.9's STOP row."
8. deny: "ONLY offline with what the tools folder holds: `ls '<apl>/tools/cargo/bin'` must list `cargo-deny` (it did at 16:03 [RAN]), and `cargo deny --help` (in the start form, in the log) must list an `--offline` option. Then the four runs … `cargo deny --offline --manifest-path '<wt>/apps/desktop/Cargo.toml' -t <target> check licenses` … If `cargo-deny` is not listed, `--offline` is not, or a run reaches for the network, write the deny runs in STATUS as NOT RUN with the reason and go on: never an install, never a STOP for it."
9. "`cargo fmt` (`:107`) is NOT run: no source changes."
10. Void build: "run it once more into a new empty target `<apl>/app2`, used from then on for clippy, test and the pin run; void twice: `STOP Q4`"
11. 4.7: "with the worktree's folder cut so the path reads `apps/desktop/Cargo.lock` (no `/Volumes/` or `/Users/` in a committed file)"; and "Python `bytes.startswith`, never `cmp -n`".
12. Rows: "| 4.3 | the command exits 0 and the status prints exactly ` M apps/desktop/Cargo.lock` | Go to 4.4. |"; "| 4.5 | the test run is red | Run each failing test target once more alone, in its own log; the outcome is one of the next two rows. |"; "| 4.5 | every target red in the test run is green when run alone | Write both runs' `test result:` and `panicked at` lines in STATUS as a red-once, and go on as if passed (the check decides). |"; the Q4 row "… change nothing to make it pass, and commit nothing."; "| 4.6 | `pinver.log` prints anything else, or `pin.log` has exit not 0 or no `pinned: ` line | … `STOP Q5` …"; "| 4.8 / F1 | every F1 check as named, the push accepted and the read-back's `app-lock` the head | Write F1 in STATUS and its last two lines. |"; the root-blob clause in the Q6 row.
13. "**Never:** a push to main or to any branch but `app-lock`, … a `git stash`, … an install of any tool (no `cargo install`, no `rustup` toolchain or component, no `brew`); a write under `/Users/`;"
14. RULED BY THE COORDINATOR R1-R5 (Friday's own Q-A to Q-E answers, laid in as rules).

## QUESTIONS (proposed answers; I did not wait)
- QR1. The red-once-then-green-alone row lets the seat go on. Proposed: yes (Friday's order made only "red again" a STOP).
- QR2. `cargo deny --offline`: I have not seen whether this cargo-deny has that flag. The `--help` gate decides, and its absence means NOT RUN. Proposed: accept.
- QR3. The last lines form: model (SHA alone) vs Friday's `Head SHA: <sha>`. Proposed: the model's form, as the FINAL has it.

## Issue
Issue as `2026-12-12_coagent_APP-LOCK_brief.md`. One token to fill at issue: the PARALLEL SEATS section's "(the coordinator fills it; …)", 1 occurrence. RULED is filled. No other fill tokens (TODO/TBD/`<fill` count 0). The FINAL's line 1 header and 3 ("Base read by the drafter") can stay.
