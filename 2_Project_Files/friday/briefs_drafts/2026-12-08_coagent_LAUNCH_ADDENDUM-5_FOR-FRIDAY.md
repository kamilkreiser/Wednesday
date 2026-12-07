For Friday: the drafter's note on LAUNCH ADDENDUM-5 (`…_ADDENDUM-5_verdict-fixes_DRAFT.md`, 2026-12-08 ~07:20 AEDT).

WHAT I READ, AND HOW
- Verdict lines 1-411 (Read); ADDENDUM-4 whole and ADDENDUM-3 whole (Read).
- `<repo>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`: `git show 68cd610:<path>` of `launch/plan.rs`, `launch/mod.rs`, `ui/claude.js`, `tests/ln_mac_script.rs`, `tests/ln_check_states.rs`, `tests/ln_support/mod.rs` (copied to my scratchpad, then Read; my one write outside the two outputs); `git ls-tree` for the 13 `ln_*.rs` names; `git grep` at 68cd610 for MAC_REMOVE, PLAN_WAITS_TEXT, "Ready to start", `combine(`, `mac_script(`, `remove_`, claude.js readers; `git diff --name-only M2 H4` (30); `git ls-remote origin launch main` at ~07:19 (launch 68cd610…, main 3266ab9…, as you read); worktree `rev-parse HEAD` = 68cd610, `status --porcelain` 0 lines; `df -g` (/private/tmp 170 GiB, Laptop-DEV 19 GiB).
- STATUS_LAUNCH.md: lines 147, 179, 449, 828 (sed), `## ` headings, `STOP Q` (last used Q6, so Q7 is next).
- [RAN] the four inserted shell lines alone via `/usr/bin/python3 -I -c` → `/bin/sh -c` (here `/private/var/select/sh` → bash), env given in memory, no file written: newline in an ANTHROPIC_ name → exit 1 + line; `ANTHROPIC_OK`, a value with newlines, and `QA_X\nANTHROPIC_HIDDEN` → exit 0.

VERDICT VS CODE AT 68cd610
- Every line number the verdict cites matched: plan.rs:16-19, :209; mod.rs:337, :446, :577, :20-23; claude.js:2, :49, :58-65; STATUS :147, :179, :449, :828.
- One wrinkle: "nothing is removed" is not on one line. `:16` ends "nothing is" and `:17` starts "removed." The order says so, and its proof greps `removed\. Two presses`.
- The verdict's L-m1 fix says "`plan_part` shows PLAN_WAITS_TEXT". But `plan_part` (`:408-452`) never sees the other parts' `ok`. I placed the rule in `combine` (`:113-129`), the one place that has all five parts and that `ln_check_states` tests directly.
- `ln_mac_start_standin` builds its expected bytes with `mac_script` itself (`:71`, `:106`), so it follows the new MAC_REMOVE without an edit. Only `ln_mac_script`'s own copy, `REMOVE`, needs changing.

WHERE I ADVISE AGAINST A RULING (the order follows them as written)
- R4 as worded hides the Plan part's own refusals while another part is blocked. Example: "The start file cannot be written: …", for a launch folder that is a link. A refused start's text (`blocked_lines`) then gains PLAN_WAITS_TEXT, and `check`'s fallback (`:495`) shows it too. Safe, and nothing is lost for good: the reason shows once the other four are OK. The narrower rule replaces the part only when it is OK, so only "Ready to start." changes. Your call; see Q1.
- R1 necessarily adds one new shown sentence, in the Terminal window. That sits beside R5's "no new shown sentences (L-m2)". I wrote it plain, ASCII, with no quote character. The app still says the window was opened, because it cannot see the file's exit.
- R3: with fix (ii), STATUS :147 becomes true at the new head but was false at H4 and earlier. R3 asks for no line unless we fall back to (i). I would still add one dated line (Q3).

OPEN QUESTIONS (with recommendations)
1. R4: literal (any other part blocked → waits text) or narrow (only an OK Plan part is replaced)? Rec: literal, as drafted; it fails closed and is simpler.
2. The refusal sentence: "CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove." Rec: accept; a later words lane may reword it. It is pinned once in MAC_REMOVE and once in the test.
3. Add a dated STATUS line saying :147 was false at H4 and is true from this head? Rec: yes, one line.
4. R6 says ONE suite run. R1 and R4 need red-first, so I ordered four targeted `cargo test --test <T>` runs (scratch `B/it-a5r`, target `B/app`) before the suite. Rec: confirm that they do not count against "one run".
5. Three commits (A refusal, B plan waits, C words), or one? Rec: three, as ADDENDUM-3 did.
6. Placeholders to fill at issue: `<HH:MM>`, `<main sha>`, `<launch sha>` in the order's second paragraph.

NOT VERIFIED BY ME
- Nothing was compiled, formatted, clippy'd or tested. Not checked: that the Rust escapes of the new MAC_REMOVE come out as the file text shown; that `Command::env` accepts a key holding `\n` (std should; not run); that rustfmt leaves the changed code alone.
- The four lines ran only as a bare `sh -c` snippet. Not run: inside a launch file, in Terminal, under a login profile, or with /bin/sh selected as dash or zsh.
- That no `ln_no_skip_option` word or other pinned scan trips on the new text: no WORDS entry appears in it (read, not run).
- That the suite stays 57/86. Reasoned: no `#[test]` is added.
