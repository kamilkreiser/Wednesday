BLOCKERS 3, FIXES 7, NOTES 6

# PC-UNINSTALL-GUARD-2 brief draft: second reader's findings (2026-12-07)

Read: the brief draft (102 lines) and FOR-FRIDAY (59 lines), whole. Sources at `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` by `git show <full sha>:<path>` into my scratch folder, then the Read tool: pk, hk, rc, mn, dn_help.rs, learn_pin.rs, BACKLOG.md, scripts/env.sh, scripts/check.sh, apps/desktop/Cargo.toml, rust-toolchain.toml, relay red-controls/run.py. Also V1, V2, WO-G1 READ, WO-G2 READ, the old brief, the old STATUS (grep only), the WO-G1 order (step 2a, the clippy line), decisions.json (the two owner cards), `/private/tmp/mc-ug1/check.log`.

## BLOCKERS

**B1. W7 rests on a false sentence (U4 = yes).** Friday's clean-clone check of the last lane DID run `learn_pin`: `/private/tmp/mc-ug1/head.txt` = `branch=pc-uninstall-guard head=fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 ... check.sh exit 0`; check.log:140 `==> 3/4 test: cargo test --workspace --locked`; check.log:2994 `Running tests/learn_pin.rs (...)`, :3001 `test result: ok. 3 passed; 0 failed`. Control grep in the same log: :1932 `Running tests/redirect_check.rs`, :2964 `Running tests/hygiene.rs`. So "it was run by no step of the last lane" is untrue, and W7's run is not needed.

### REPLACE 1
<<<OLD
**W7. One run of `learn_pin` (it was run by no step of the last lane).** `crates/coagent-relay/tests/learn_pin.rs` came to main with lane PAIR-CODE. Run it once at your head (literal below); quote its `Running` line and `test result:` line. No edit to it. A failure: quote it whole, `STOP Q<n>: learn_pin fails at <head>: <line>; what now?`.
OLD>>>
<<<NEW
**W7. `learn_pin`: nothing to do.** `crates/coagent-relay/tests/learn_pin.rs` came to main with lane PAIR-CODE. Friday's clean-clone check of the last lane at `fcfe303` (`scripts/check.sh`, its step `cargo test --workspace --locked`) ran it: `Running tests/learn_pin.rs`, then `test result: ok. 3 passed`. Do not run it and do not edit it; in STATUS write `W7: no work (run by Friday's check at fcfe303)`.
NEW>>>
WHY: /private/tmp/mc-ug1/check.log:2994 and :3001 (head.txt names fcfe303, branch pc-uninstall-guard); scripts/check.sh:14 runs `cargo test --workspace --locked`.

### REPLACE 2
<<<OLD
(quote `id -u`).
  - `learn_pin` (W7): same shape, `cargo test --locked -p coagent-relay --manifest-path "<wt>/Cargo.toml" --test learn_pin`.
OLD>>>
<<<NEW
(quote `id -u`).
NEW>>>
WHY: follows REPLACE 1; no learn_pin run is ordered any more.

**B2. The mutants would be made from the base.** The Mutants line copies `git -C '<wt>' archive HEAD`, but the only commit order is in "Commits and push", after the work. A seat doing W3 in order (control 26 written, not committed) gets a copy of `{{BASE}}`, which has no control 26 and no new D-1 assert: the W3 mutant run is then green and proves nothing, the W6 mutant fails at `says_error` (rc:372 -> rc:172), not at the new assert. Both mutants are also told to use the same folder `'B/mut'`, and the copy at `/private/tmp/...` has no `tools` folder above it, so its own `scripts/env.sh` would find no toolchain (env.sh:7-16, :24).

### REPLACE 3
<<<OLD
- Mutants (W3, W6): each in its own copy: `mkdir 'B/mut'`, then `git -C '<wt>' archive HEAD | tar -x -C 'B/mut'`, then `ls` of the file to change; make the ONE edit with your editing tool in the copy only; quote `diff` of the copy's file against `<wt>`'s (one line); run with `--manifest-path` into the copy and an empty target of its own. The worktree is never the one edited. Leave the copies; list them.
OLD>>>
<<<NEW
- Mutants (W3, W6): only after the commit that holds W1-W6 (`git archive HEAD` copies what is committed, nothing else; quote `git -C '<wt>' status --short` printing nothing first). Each in its own copy: `mkdir 'B/mut3'` (W3) or `mkdir 'B/mut6'` (W6), then `git -C '<wt>' archive HEAD | tar -x -C 'B/mut3'` (or `'B/mut6'`), then `ls` of the file to change; make the ONE edit with your editing tool in the copy only; quote `diff` of the copy's file against `<wt>`'s (one line); run the same literal with `--manifest-path` into the copy and an empty target of its own (`B/tm3`, `B/tm6`), still sourcing `<wt>/scripts/env.sh` (the copy has no `tools` folder above it). The worktree is never the one edited. Leave the copies; list them.
NEW>>>
WHY: brief lines 90 and 94; env.sh:7-16 looks for `tools/cargo/bin/cargo` in the ancestors of the sourced file's checkout.

**B3. W1's after-proof names the base.** "After your change it lists none" follows a command that greps `{{BASE}}`, which keeps listing five; a seat that reruns it as written sees five and stops or reports a failure.

### REPLACE 4
<<<OLD
`git -C '<repo>' grep -n -i 'awaiting the owner' {{BASE}}` must list exactly five lines: `hk:156`, `pk:20`, `pk:58`, `pk:61`, `pk:544`. After your change it lists none.
OLD>>>
<<<NEW
`git -C '<repo>' grep -n -i 'awaiting the owner' {{BASE}}` must list exactly five lines: `hk:156`, `pk:20`, `pk:58`, `pk:61`, `pk:544`. After your commit, `git -C '<wt>' grep -n -i 'awaiting the owner' HEAD` lists none (exit 1); the same command on `{{BASE}}` still lists the five, as its control.
NEW>>>
WHY: brief line 36; my `git grep -n -i 'awaiting the owner' fcfe303...` printed exactly those five (pk:20, 58, 61, 544; hk:156).

## FIXES

### REPLACE 5
<<<OLD
Its bite is shown by a mutant of the test: in a scratch copy (below), `pk:453` without `.trim_end()`; control 26 must then fail with `did not fire`. Quote it.
OLD>>>
<<<NEW
Its bite is shown by a mutant of the test: in a scratch copy (below), the G6 line (`pk:453` at `fcfe303`; at your head it sits lower, after G5b and G7: find it by its text `l.trim_end().ends_with('\\')`) without `.trim_end()`; control 26 must then fail with `RED CONTROL 26 (...) did not fire`, after controls 1-25 fired. Quote it.
NEW>>>
WHY: the mutant is made from the head, where W2 and W4 have added lines above pk:453; control 24 (exact `\`) still fires under the mutant, as V2:62 (B2) showed.

### REPLACE 6
<<<OLD
Add a small guard value, made right after `rc:359`, whose `Drop` sets mode 0o700 on `sub` and ignores an error.
OLD>>>
<<<NEW
Add a small guard value, made right after `rc:359` and bound to a name such as `_restore` (never to `_`, which drops it at once), whose `Drop` sets mode 0o700 on `sub` and ignores an error.
NEW>>>
WHY: `let _ = Guard(..)` drops at the end of that statement, so the guard would restore nothing on a panic at rc:142-146; nothing in the green run would show it.

### REPLACE 7
<<<OLD
- Red control 28: an added macro holding `RMDir "/r" "$CoAgentHome\plugin"`, asserting `recursive removals are`.
OLD>>>
<<<NEW
- Red control 28: an added macro holding `RMDir "/r" "$CoAgentHome\plugin"`, asserting `recursive removals are`. In Rust source the backslash and the quotes must be escaped (`\\plugin`, `\"`) or the text put in a raw string: a bare `\p` in a normal string does not compile. The same holds for control 25 (`\"$TEMP\"`) and control 26 (`\\` then a space).
NEW>>>
WHY: controls 19 (pk:606) and 12 use normal `format!` strings with no backslash; control 24 (pk:645) shows the escaped form `"    ; x \\\n"`.

### REPLACE 8
<<<OLD
(the PC stand-in finds the question's lines by position).
OLD>>>
<<<NEW
(the PC stand-in finds the question's lines by their text, then expects them at 0-based positions 161 and 171 and stops on anything else: WO-G1 order, step 2a).
NEW>>>
WHY: WO-G1 order line 35 finds `a` by `StartsWith('MessageBox MB_YESNO')` and `b` by `-ceq 'coagent_keep_data:'`; line 36 expects `a=161 b=171`, "Anything else: STOP". The rule (204 lines, code lines in place) is right; the reason was not.

### REPLACE 9
<<<OLD
(below: `STOP Q<n>`)
OLD>>>
<<<NEW
(below: `STOP Q<n>: heavy runs <k>, free <n> GB on <volume>; wait or go on?`)
NEW>>>
WHY: every other stop line in the brief is a question; this one had no text.

### REPLACE 10
<<<OLD
Run no command that removes anything; leave your scratch folders in place and list them in STATUS.
OLD>>>
<<<NEW
Run no command that removes anything, and no git command that resets, cleans, stashes, checks out, fetches or merges (the worktree add, your commits and your one push are your only git writes); leave your scratch folders in place and list them in STATUS. Write every sha out in full, and never put `$VAR:path` in a zsh command (zsh reads `:a`, `:p` and the like as modifiers).
NEW>>>
WHY: my own first `git show $H:apps/...` read `$H:a` as a modifier and wrote empty files; FOR-FRIDAY:59 records the same slip by the drafter. The old brief's seat rules (no merge, own push) are kept.

### REPLACE 11
<<<OLD
Whether the link box's words fit a link ABOVE the data folder is a question for the owner, not for you.
OLD>>>
<<<NEW
The link box's words for a link ABOVE the data folder are with the owner (card general-c2c-uninstall-link-above-folder-words-1207, open); you change no word of either box and no code for that case. The rest of a Windows run of main (the daemon test targets that need `tests/common`, the relay tests, the app build, a real installer and its boxes) is PC work too.
NEW>>>
WHY: Friday's C2 ruling (only that the words are with the owner; decisions.json shows the card `open`); FOR-FRIDAY item 4 (what WO-G2 left, FOR-FRIDAY:12 and :54) was named nowhere in the brief.

## NOTES
- N1. Pin-test expected lines (brief line 86) list the rules for controls 12-24 only. For 1-11 the seat can use V2:32: 1-3 `hooks.nsh holds`; 4 `poll bound is`; 5 `the data question is not behind the owner-run guard`; 6, 7 `CoAgentOwnerRun is`; 8 `$CoAgentOwner is set outside CoAgentOwnerRun`; 9-11 `...its two writes and its one read`. No change needed; "as at fcfe303" covers it.
- N2. "Nothing else in `pk` changes" (line 64) sits after the W2-W5 list and does not name W1's five comment edits; read in context it is clear.
- N3. Line 1 holds `DRAFT: READ WHOLE FIRST.`; the sent brief should say `READ WHOLE FIRST.` (the program that fills `{{BASE}}` may already do this).
- N4. W8's entry: each fact holds (WO-G1 READ:139, :142, :88; the clippy literal is WO-G1 order line 30 word for word; WO-G2 READ:95; BACKLOG:1060 title verbatim; dn_help.rs:11 `mod common;`). BACKLOG.md at fcfe303 ends in a newline (2136 lines), so an append is clean.
- N5. CR2-3's new assert repeats rc:172 by design; the W6 mutant (mn:336 `3` -> `0`) makes rows 11, 12 and the outside-the-profile test fail as well, as the brief says.
- N6. The only brace slot is `{{BASE}}`; `${IfThen}`, `${|}`, `{e}` are code. Angle-bracket slots (`<repo>`, `<wt>`, `<coagent>`, `B`, `M`, `Q<n>` and the STOP fillers) are all defined or self-evident.

## CHECKED AND HOLDS
- hk at fcfe303: `wc -l` 204. Lines 155-157 as the brief quotes; the new 155 is the old 155 plus ` as`; 156-157 replace in place, none ends in `\`, plain ASCII, no NEVER word (pk:128-142) and no `.claude`. Code lines 158-204 unmoved. KL at hk:168 and KE at hk:171 equal pk:60 and pk:62. `grep -c -i -E '!define|!undef|\$\$'` on hk = 0 (control `!macro` = 16).
- pk at fcfe303: header 1-27; pk:20, 58-59, 61, 544 as quoted; old loop 309-320; G5a 321-340; recursive rule 354-363 with the `/r` word test at 357; G4 429-438; G5 439-450; G6 451-455 with `trim_end()` at 453; anchors 551/553; controls vec 556-650; control 19 at 604-608; control 24 at 641-649; `Red controls 12-24` at 550.
- G5b at base: code lines containing `readenvstr` = hk:43 only; containing `strcpy $coagenthome` = hk:47 only (hk:43 is `readenvstr $coagenthome`, hk:177 is `strcpy $coagentout`). No existing control 1-24 adds such a line (13, 22, 23 name `$CoAgentHome` but not after `strcpy`).
- Red traces on the base file (rules in pk order): control 25 passes NEVER, the exact loop (`strcpy  ` lower case, not counted), G5a (first token `${ifthen}`), recursive, owner, G1-G5 (no `$coagentdata`, no `$coagentguard`), G6 (ends `${|}`): so `did not fire`, matching V2:61 B1. With G5b after G5a it fails there first. Control 26: comment line, so `code()` drops it; G6 fires on `trim_end()`; under the mutant it passes. Control 27: `!define cg coagentguard` has no `$coagentguard`; passes all base rules (V1:58 D-7); G7 before G6 catches it. Control 28: token `"/r"` is not `/r`; passes all base rules (V1:59 D-8); after the change `recursive` = [the one, the new] and fires `recursive removals are`. The stated run order (25, then 27, then 28, then green) follows.
- 28 `fired` lines: 8 (controls 1-8) + 3 (9-11) + 13 (12-24) + 4 = 28.
- rc at fcfe303: 15 `#[test]` (matches `ok. 15 passed`, V2:34); rc:142, 145-146, 172, 359, 361, 370, 372 as cited. mn:325-346: Timeout 338-341, Disconnected 342-345, `3` at 336.
- Verdict cites: V2:61 (B1 green at f576d97), V2:62 (B2), V2:75 (LR2-1), V2:79-81 (CR2-1..3); V1:58-59 (D-7, D-8 survive at 030241f), V1:105, :107, :111-112, :115, :121-123.
- Owner cards (decisions.json): `general-c2c-uninstall-folder-left-message-1207` status `ruled`, choice `a` ("The fuller sentences", = KL and KE as held); `general-c2c-uninstall-link-above-folder-words-1207` status `open`.
- Old STATUS: `AWAITING` at lines 53, 56, 63; last line `MERGED PC-UNINSTALL-GUARD` (C3 = a holds as written, brief line 43).
- Rulings: C1 (no `main.rs`/`datadir.rs` work; lines 31, 97), C3 (line 43), C4 (W8 points at the existing entry by its title), C5 (W2 sketch) match. C2 fixed by REPLACE 11.
- Scope: CLOSED list and the scope grep with its control are right; NOT IN SCOPE keeps the old brief's bans (no build, makensis, PC, other lanes, merge, force); stop lines are questions except the one REPLACE 9 fixes; the ready line is the same at lines 1 and 102.
- Workspaces: apps/desktop/Cargo.toml is its own workspace (member `src-tauri`), excluded from the root; rust-toolchain.toml channel `1.100.0`, so `RUSTUP_TOOLCHAIN=1.100.0` matches. No script outside the .rs files names `pk_nsis_hooks` or `redirect_check` (`git grep` at fcfe303), so no outside count breaks.
- No workspace clippy lints beyond `[workspace.lints.cargo] unused_dependencies = "allow"`, so a Drop guard struct inside the test fn is not refused by clippy.

## FOR FRIDAY
- W7: with REPLACE 1 the round orders no `learn_pin` run. If you still want one at the new head (main moved since fcfe303), keep the old W7 and runs line and fix only its first sentence to "it was run once, by Friday's check at fcfe303".
- B2's fix makes the mutants wait for the commit; if you want W3's mutant proof before any commit, the seat would instead copy the worktree's files (not `archive`), which the brief does not provide for.
- FOR-FRIDAY item 4 (Windows coverage left after WO-G2) now has one sentence in "What stays for later"; the PC order itself is yours.
