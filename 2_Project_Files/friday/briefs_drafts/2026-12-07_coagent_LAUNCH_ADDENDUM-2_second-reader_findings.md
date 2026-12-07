BLOCKERS 1, FIXES 7, NOTES 10
cargo check: ran: `cargo check --all-targets --locked --offline` (desktop crate, Rust 1.100.0, final tree 7627a106) exit 0, no warning, no error; clippy and tests NOT run
trees: merge 9f22eacf658be8853ecd710651be650def07c43d, tray item 7627a1061609672a0e1ce4176cf3fb8fd59547c3 (both equal to the order's; the two sha256 equal too)

## FOR FRIDAY
- BLOCKER 1 (a required proof narrowed). PART C step 3 scans only the tray commit's added lines and the two commit messages. The brief, section 3, asks for a byte scan of every added or changed file before READY. The merge also writes new text into five files (HL_DOC, LAUNCH_CLAUSE, the renumbered red controls), and none of that is scanned. I read those lines and they hold no name. REPLACE 9 makes the scan cover the added lines of `diff <M> HEAD`.
- FIX 1 (your rulings). REPLACE 1 to 4 turn the four brackets into your rulings. R2 and R5 are confirmed. R3 and R4 are carried to the NEXT addendum, done before the landing; this round the seat records them and changes nothing.
- FIX 2. REPLACE 5 adds the "NOT in this order" part you asked for. This round ends at a ready line for a CHECK of the merge and the tray item, and no landing follows until the next addendum (R3, R4) is done.
- FIX 3. Five STOP lines carry no question mark: A2's "still not: `STOP Q<n>`", the sha check and REFUSED in A3, B1, and `STOP Q-DISK`. REPLACE 6 adds one rule that gives each its question.
- FIX 4. Line 28 allows no network but `ls-remote` and the push, while A2 allows ONE `fetch`. REPLACE 7 names the fetch. (M is already in the project's object store: `cat-file -t` printed `commit` in my clone of it.)
- FIX 5. B3 says `git grep -c start_claude HEAD -- …tray.rs` "prints 5". It prints `HEAD:apps/desktop/src-tauri/src/tray.rs:5` (RAN). PART C treats a figure the seat cannot account for as a STOP, so REPLACE 8 quotes the real output.
- FIX 7. Line 17, the rule "stop on a bracket left in", quotes the bracket text `[Rn is the drafter's proposal …]` itself. Once the four brackets are gone, a literal seat would still find that text and stop. REPLACE 11 rewords line 17 without the bracket.
- FIX 6. C5 gives no push command. REPLACE 10 gives the exact one, with a refspec for `launch` alone, and a STOP line if the push is refused.
- R4, a fact for the record (put into REPLACE 3). Main's `sv_page_commands_ask_through_the_check` reads only `commands.rs` and `tray.rs` (`sv_stranger_never_running.rs:857-875`). It passes on the merge because the two LAUNCH commands reach the client inside `launch/mod.rs:142-143`, outside what it reads. It is not evidence that R4 is done.
- The resolution itself (R2): nothing lost or doubled. Both `APP_COMMANDS` arrays hold the same 12 names in the same order as `generate_handler!`, and as the 12 `pub async fn` and 12 `#[tauri::command]` in `commands.rs` (RAN). Step 7 keeps each side's rule as written. `plugin/`, `service/` and `launch/` share no prefix, so no exemption is wider than its folder. All red controls are kept, with their planted texts unchanged.
- The tray item (R5): it sits right after `&open` in both menus. The arm is `"start_claude" => show_main(app, Some("start-claude"))`, as RULING 14 says. The start_session arm is byte-equal (`cmp` rc 0). No test pins the menu's items or count (grep of tests/ for labels and ids: none).
- Item H. The guard lane (3266ab97, descended from M) changes 4 paths against M. None of them is among the 31 paths that `launch` changes against M after both programs (`grep -x -F` rc 1), and neither program opens any of them. One timing point: if the guard lands on main before the seat runs A1, `ls-remote` prints a sha other than M and the seat stops with STOP Q7 by design. Send this order first, or expect that stop.
- Disk. `/private/tmp` now shows 8 GB free, which is the seat's floor (it was 9 before my check). My check target holds 651 MB at `/private/tmp/claude-501/s/996942386714/scratchpad/launch2/tgt`, and my rules forbid me to remove it. The seat may meet `STOP Q-DISK` at C1.
- Not checked: clippy, fmt through cargo (`rustfmt --check` on the six files: rc 0), any test run, Windows, the seat's worktree state, and whether the seat's own shell hooks accept a heredoc holding the words `remove_file` and `remove_dir_all`.

## REPLACE BLOCKS (against the DRAFT as it is now; no program changes, so the sha256 values and both tree ids stay)

### REPLACE 1 (R2: Friday confirms)
<<<OLD
 [R2 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
 Confirmed by Friday.
NEW>>>

### REPLACE 2 (R3: Friday's ruling)
<<<OLD
stays open for a next order. [R3 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
stays open. Friday's ruling: the switch is NOT dropped. It comes as your NEXT addendum and is done BEFORE `launch` lands, so main is not left with two settings readers. In this round you record, READ, the sentence of main's `settings.rs:5-6` that is untrue on your branch until then (PART C step 4), and change nothing for it.
NEW>>>

### REPLACE 3 (R4: Friday's ruling)
<<<OLD
No change this round; Friday weighs it with R3's round. [R4 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
No change this round. Friday's ruling: NOT dropped. The same next addendum as R3 routes it through main's one check (`Service::page_ask`, `service/mod.rs:317-326` at `M`), or shows in writing why it must not be routed there, before the landing. In this round you record it in STATUS under NOT DONE, with this READ, and change nothing: main's source test `sv_page_commands_ask_through_the_check` reads only `commands.rs` and `tray.rs` (`tests/sv_stranger_never_running.rs:857-875`), so it passes on your branch because your two commands reach the client in `launch/mod.rs:142-143`, outside what it reads.
NEW>>>

### REPLACE 4 (R5: Friday confirms)
<<<OLD
 [R5 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
 Confirmed by Friday (RULING 14: right after "Open CoAgent").
NEW>>>

### REPLACE 5 (the NOT-in-this-order part, Friday's words)
<<<OLD
## STOP shapes
OLD>>>
<<<NEW
## NOT in this order
- No landing. This round ends at the ready line of PART C step 6. That line asks for a CHECK of the merge (PART A) and the tray item (PART B), nothing more. No landing of `launch` follows until the next addendum (R3: the settings switch; R4: the Program part through main's check) is done.
- R3 and R4 themselves: recorded in STATUS, no code (R3, R4 above).
- Any other product change (R1); the README, `BACKLOG.md` and the count words.

## STOP shapes
NEW>>>

### REPLACE 6 (every STOP line carries its question)
<<<OLD
Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?`
OLD>>>
<<<NEW
Each `STOP Q<n>` above that names no question is written `STOP Q<n>: <what you met>; what now?`, and a disk floor met is written `STOP Q-DISK: <the df line>; wait for space?`. Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?`
NEW>>>

### REPLACE 7 (the one fetch of PART A step 2)
<<<OLD
no network but the `ls-remote` and the push of PART C,
OLD>>>
<<<NEW
no network but the `ls-remote` lines, the one `fetch` PART A step 2 allows, and the push of PART C,
NEW>>>

### REPLACE 8 (the real output of git grep -c)
<<<OLD
tray.rs` prints 5 and at `M`
OLD>>>
<<<NEW
tray.rs` prints `HEAD:apps/desktop/src-tauri/src/tray.rs:5` and at `M`
NEW>>>

### REPLACE 9 (the byte scan covers the merge's new lines)
<<<OLD
3. Byte scan (brief section 3) over the tray commit's added lines and both commit messages,
OLD>>>
<<<NEW
3. Byte scan (brief section 3) over the added lines of `git -C '<wt>' diff 3f800cdefc9b9287e6bbd5dd44cbba045fde52fa HEAD` (the 31 paths, the lines the merge's resolution wrote included) and both commit messages,
NEW>>>

### REPLACE 10 (the exact push)
<<<OLD
5. Push `launch` (a fast-forward of origin's `H`; no force; main is not pushed).
OLD>>>
<<<NEW
5. Push `launch`, exactly `git -C '<wt>' push origin refs/heads/launch:refs/heads/launch` (a fast-forward of origin's `H`; no force; main is not pushed). A refusal: quote it, last line `STOP Q<n>: push refused; what now?`.
NEW>>>

### REPLACE 11 (line 17 itself held the bracket text the seat stops on)
<<<OLD
- A bracket `[Rn is the drafter's proposal …]` still in this file when you read it: that ruling is not confirmed.
OLD>>>
<<<NEW
- R2 to R5 above each carry Friday's ruling. One that still ends in a square-bracket note of the drafter's instead is not confirmed.
NEW>>>

## NOTES
1. Old words that neither program changes (each was already in main's or both sides' text; not this round's): the `as_client_has_six_commands` header says "red controls 9 to 15" while main has 9 to 16, so 16 is named nowhere between the SERVICES clause and LAUNCH's "17 to 24". Its step-7 comment names PLUGIN-RENDER and SERVICES but not LAUNCH's exemption (H had no such comment either). `as_handler_list_is_closed` lines 5-6 still say "a ninth entry" and "a ninth `#[tauri::command]`" (both sides). The `commands.rs` module doc says "one per client request, nothing else". None is changed by this order, and none is asked of the seat.
2. `shutdown`: at H it was in REFUSED (quoted anywhere, comments included). Main moved it into WIRE (code only, once, in the mapping) and added a ban on it in `ui/`. That is main's own rule. The LAUNCH code holds no `shutdown` and no `Request::Shutdown` (git grep, RAN).
3. The red-control lines of `as_client_has_six_commands` print in the order 1-16, 17-20, 23, 24, 21, 22: the lane's order is kept. The seat's quote of "1 to 24" will show that order.
4. Section 6 (c), the fresh `git archive` run, is overtaken on purpose (order line 24). The check should make its own fresh run of the merged tree.
5. Tray, REASONED: a second press of the item while the page already shows `#start-claude` navigates to the same fragment, which may fire no `hashchange`, so the panel's check need not re-run. This is lane behaviour, not a merge effect, and main's `end-session` item shares it.
6. FOR SERVICES (C4): `mac_args` passes `--gate-dir` `l.coagent` (`service/daemon.rs:157-159` at M). That this is the same folder as the lane's `<CoAgent>` (the parent of `plugin_dir`) is REASONED, not read.
7. The merge's conflict markers match the program's pattern only with git's default conflict style: no `merge.conflictstyle` is set globally or in the project repo (RAN). With diff3 markers the program could keep base text; the seat's tree-id check in A4 would then catch it.
8. My `cargo check` used `--offline` and `COAGENT_TOOLS` pointed at the project's `tools/` (env.sh finds none from a /private/tmp clone).
9. The 17 tree ids of C2 are equal at M and at the final tree (RAN). The program-start grep gives `launch/mod.rs` 5, `launch/version.rs` 4, and service/ 6+3+1+1+3+1 = 15 (RAN). The interpreter grep prints nothing (rc 1).
10. Main's `sv_seam_is_test_only` and `pk_*` source walks: the LAUNCH files name no `Config {`, `Listen`, `LISTEN`, `listen` or the identifier (git grep, RAN). No packaging list names `ui/` files.

## CHECKED
- A [RAN]: own clone `/private/tmp/claude-501/s/996942386714/scratchpad/launch2/repo`. `checkout -b launch H`, then `merge --no-ff --no-edit M`: 5 conflicted files, exactly the order's. Programs cut out of the order by their fences (`cut.py`, the text between the fence lines plus the heredoc's final newline): sha256 `a8db3fa9…1299` and `316812d8…dcdb`, both equal to the order's. resolve.py printed the five `resolved` lines with 1, 1, 2, 7, 1 blocks; tree `9f22eacf…`; numstat against M 16 0 / 3 0 / 76 2 / 6 3 / 27 2. tray_item.py printed `tray item written: 6 edits`; blob `aba8cc8d…`; numstat `31 6`; tree `7627a106…`. Path lists: H..merge 78, equal to MB..M; M..merge 30, equal to MB..H (`comm -3` empty); merge-base = 6358137e.
- B [RAN + READ]: the five files' diffs against M and H, read whole. The arrays were checked by a script against `generate_handler!` and `commands.rs`: 12 names each, no repeats, the same set and order. Step 7 at the merged tree was read whole. Lane controls 17-24 and main controls 9-16: each planted text is the same as on its own side, and each still breaks the joined rule by reading (a planted line outside `launch/` and `service/` meets the unchanged ban; inside `launch/`, remove_dir_all, remove_file("x"), tauri_plugin_shell and a second allowed removal still fail; `launcher/` and `launch_x.rs` do not match `launch/`). By reading only, not run: the `Request::Shutdown` and `"shutdown"` controls (main, unchanged code paths).
- C [RAN + READ]: tray.rs at M (`:1-7`, `:25-28`, `:93`, `:104-111`, `:126-131`, `:152-153`, `:164-175`, `:171`) and after; the `cmp` of the arm rc 0; grep of tests/, ui/ and service/ for the labels and ids (`Open CoAgent`, `open_main`, `with_items`, `start_session`, `state_line`, `quit_app`, `file_log`, `show_main`, `MenuItem`, `start_claude`, `start-claude`): no pin on the menu. The `sv_` page check reads `fn live(` and `.call(`/`.ask(` in tray.rs: the item adds neither.
- D [RAN]: `df -g /private/tmp` 9 and `heavy_runs.sh` 1 before the run; one `cargo check --all-targets --locked --offline` exit 0 (log `/private/tmp/claude-501/s/996942386714/scratchpad/launch2/check.log`); `rustfmt --check` on the six files rc 0.
- E [READ]: every command of PARTS A to C. All are `git -C '<wt>'` or absolute paths into B; no step writes main; the push is FIX 6; the STOP lines are FIX 3 and BLOCKER 1's proof. The success path ends with the head's full SHA alone on a line, then `READY FOR QA LAUNCH`. The brief's section 6 (a), (b), (d) and (e) are present; (c) is overtaken on purpose (NOTE 4); (d) is narrowed (BLOCKER 1).
- F [READ], citations opened: brief lines 7, 145, 147, 151, 185, 189, 201, 205, 215-216, 222, 279; ADDENDUM-1 B2, B3; STATUS 106-114 (the 8 places) and 179 (UNPROTECTED); tray.rs at M as in C; `ui/claude.js:53`, `:64` at H; `ui/app.js` line 2 (the only line main changed); `service/daemon.rs:142-143`, `:157-160`; `settings.rs:5-6`; `service/mod.rs:317-326`; `launch/mod.rs:142-143` at H; `sv_stranger_never_running.rs:65-67`, `:857-875`; README `:97-115` at M (the scratch bound of 32 bytes: `B/it-a2` is 28). Every one holds as the order cites it.
- G [RAN grep + READ]: the absolute words outside the programs (lines 1, 8, 17, 20, 28, 32, 34, 188, 194-196, 272-296) are instructions, quotes of code, or measured (BACKLOG unchanged by the lane, five files conflict, the six files edited: each RAN). No clock time typed by hand. `{{LSREMOTE_TIME}}` appears once (line 3). The file name and the pointer line hold none of the nine words.
- H [RAN]: `git diff --name-only M 3266ab97` gives the 4 paths named; M is an ancestor of 3266ab97; there is no overlap with the 31 LAUNCH paths.
