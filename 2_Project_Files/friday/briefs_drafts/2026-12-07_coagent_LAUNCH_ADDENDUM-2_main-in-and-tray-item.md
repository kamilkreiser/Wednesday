From Friday (the coordinator on Kam's laptop). Seat LAUNCH only. ADDENDUM-2 to your brief `2026-12-06_coagent_LAUNCH_brief.md`; it answers your `STOP Q6` (the tray item waits for SERVICES). You have no mailbox and send no mail: you report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_LAUNCH.md`) under `## ADDENDUM-2 (main 3f800cd and the tray item)`. READ WHOLE. Your pane may have compacted: first re-read whole your brief, ADDENDUM-1 (`…_LAUNCH_ADDENDUM-1_readings.md`), this file and your STATUS, and say in STATUS that you did. Read no `_DRAFT` or `_FOR-FRIDAY` file beside them.

Lane SERVICES has landed. Friday read `git ls-remote origin main` at 22:50 AEDT on Mon 7 Dec 2026: `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa`. Friday ran no step of this order; a drafter made the trial merge and the tray item in a scratch clone and gives you the two programs it used, byte for byte, below. Where this order is wrong about the code, the code wins and you say so in STATUS.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch'`. `M` = `3f800cdefc9b9287e6bbd5dd44cbba045fde52fa` (main). `H` = `2358d335d7139ec26d975473489c818c32845ce6` (your head). `MB` = `6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d` (your base, the merge base of `H` and `M`, read by the drafter with `git merge-base`). `B` = `/private/tmp/ln-be9202` (your folder). Write `M`, `H` and `MB` out in full in commands. `STOP Q<n>`: the next free n, starting at Q7 (Q6 is the last one your brief names).

## Friday's rulings for this round (binding)
- R1. This round is: the merge of `M` into `launch` (PART A), the tray item of your RULING 14 (PART B), one run of your suite on the result, and a push of `launch`. No other product change.
- R2. The conflict resolution is the drafter's program `a2_resolve.py` (PART A step 3). Confirmed by Friday. What it does, per file, so that you can check it against the conflict you see:
  - `src/lib.rs`, `src/commands.rs`: main's lines first, yours after them (your brief Item 3 (3): "after SERVICES' entries if they landed first"; your two functions stay at the end of `commands.rs`).
  - `tests/as_handler_list_is_closed.rs` and `tests/as_client_has_six_commands.rs`: `APP_COMMANDS` holds main's ten names then your two, so its type becomes `[&str; 12]` in both files. Both sides wrote `[&str; 10]`, so git keeps `10` without a conflict there; the program corrects it. The first doc line of `as_handler_list_is_closed.rs` says "twelve" and names both lanes' commands.
  - `tests/as_client_has_six_commands.rs`: main's `WIRE` (9, with `shutdown`) and `REFUSED` (5) as main has them; step 7 holds SERVICES' rule for `src-tauri/src/service/` and yours for `src-tauri/src/launch/` side by side (`let launcher` and `let service` both; SERVICES' skip, then your skip and your one-removal allowance, then the ban). Main already numbers its red controls 9 to 16, so YOURS are renumbered 9→17, 10→18, 11→19, 12→20, 13→21, 14→22, 15→23, 16→24, in the same order and with the same planted text; the header's LAUNCH clause is appended after main's and says "red controls 17 to 24 below".
  - `tests/as_web_view_rules.rs`: lane PACKAGING's red controls 4 to 10 keep their numbers; yours ("a third bundled script") becomes red control 11, placed after them, and the header's "Red control 4" becomes "Red control 11".
- R3. The settings switch of your brief's RULED point 12 ("delete yours in that merge round") is NOT made in this round. Your `src/launch/settings.rs` stays as it is; your STATUS list "AT THE MERGE ROUND" (ADDENDUM-1 B2, its 8 places) stays open. Friday's ruling: the switch is NOT dropped. It comes as your NEXT addendum and is done BEFORE `launch` lands, so main is not left with two settings readers. In this round you record, READ, the sentence of main's `settings.rs:5-6` that is untrue on your branch until then (PART C step 4), and change nothing for it.
- R4. Your Program part keeps asking the daemon through `crate::client::Client` as it does at `H` (not through main's `Service::page_ask`). No change this round. Friday's ruling: NOT dropped. The same next addendum as R3 routes it through main's one check (`Service::page_ask`, `service/mod.rs:317-326` at `M`), or shows in writing why it must not be routed there, before the landing. In this round you record it in STATUS under NOT DONE, with this READ, and change nothing: main's source test `sv_page_commands_ask_through_the_check` reads only `commands.rs` and `tray.rs` (`tests/sv_stranger_never_running.rs:857-875`), so it passes on your branch because your two commands reach the client in `launch/mod.rs:142-143`, outside what it reads.
- R5. The tray item (PART B) sits right after "Open CoAgent" in BOTH menus main builds (the Mac's, where it comes before "Start session", and the PC's). Confirmed by Friday (RULING 14: right after "Open CoAgent").
- R2 to R5 above each carry Friday's ruling. One that still ends in a square-bracket note of the drafter's instead is not confirmed. Do no step that rests on it (R2: PART A step 3 on; R5: PART B), write `STOP Q<n>: R<n> not confirmed by Friday; confirm?`, and push nothing.

## Lines of your brief and ADDENDUM-1 this order overtakes, by name
- Brief line 205 ("if `origin/main` moves, do not merge it until an addendum says so"): this is that addendum; merge `M` as PART A says, and no other main.
- Brief line 145 (RULING 11, "Red controls appended (numbered after the base's last)") and line 147 (RULING 12, the one red control of `as_web_view_rules`): numbered after MAIN's last now, as R2 says (17 to 24; 11).
- Brief line 151 (RULING 14) cites `show_main`'s doc at `tray.rs:20-22` [at 83e5387]: at `M` it is `tray.rs:25-27`; the menu items are `:93-131`, the match `:152-205`.
- Brief line 185 (Item 3 (3), the proof `git diff -U0 MB -- lib.rs` shows three `+` lines) and lines 215-216 (section 5: scope from `MB...HEAD`; tree ids equal at base and head): run against `M` in place of `MB` (main changed `crates/`, `lib.rs`, `commands.rs`, `client.rs`, `tauri.conf.json`); PART C lists the figures.
- Brief line 201 (the root build at your base, target `B/root`) and line 222 (6 (c): the suite from a fresh `git archive` copy) and Item 4 (`cargo xwin`): for this round the root programs are built from the merged tree into the new target `B/root-a2`, and the suite runs ONE time in `<wt>` (PART C). No archive copy, no red-first copy, no `cargo xwin`.
- Brief line 279 (RULED point 12, the settings switch "in that merge round"): carried, R3.
- Your STATUS "FOR SERVICES" says the launch file is UNPROTECTED "until SERVICES gates it": PART C step 4 asks you to record what main now passes, by reading; no code.
- Brief line 7 and section 6 (e): the last line stays `READY FOR QA LAUNCH`, with the head SHA on the line above.
Still binding: brief sections 3 and 4 (STOP rule, heavy runs, floors, no `cd`, no removal outside B, no network but the `ls-remote` lines, the one `fetch` PART A step 2 allows, and the push of PART C, names and redaction, owned and forbidden files) and ADDENDUM-1. This round touches, of your owned list: `lib.rs`, `commands.rs`, the three `as_*` tests named above, and `tray.rs` (RULING 14). It writes no `ln_*` test, no file under `src/launch/`, `ui/`, README or `BACKLOG.md`. You may run `python3 -I` on the two programs below from `B`; they edit only those six files of `<wt>`.

## PART A. Main into `launch`
1. Record `git -C '<wt>' ls-remote origin main launch`. Main not `M`: last line `STOP Q<n>: main is <sha>, not 3f800cd; which?`, stop. Origin's `launch` or `git -C '<wt>' rev-parse HEAD` not `H`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints a line: `STOP Q<n>: <what differs>?`.
2. `git -C '<wt>' cat-file -t 3f800cdefc9b9287e6bbd5dd44cbba045fde52fa` must print `commit` (if not: ONE `git -C '<wt>' fetch origin`, again; still not: `STOP Q<n>`). Then exactly `git -C '<wt>' merge --no-ff --no-edit 3f800cdefc9b9287e6bbd5dd44cbba045fde52fa` (no rebase, no force, not through a local `main`). FIVE files conflict, and no other: `git -C '<wt>' diff --name-only --diff-filter=U` prints exactly
   `apps/desktop/src-tauri/src/commands.rs`, `apps/desktop/src-tauri/src/lib.rs`, `apps/desktop/src-tauri/tests/as_client_has_six_commands.rs`, `apps/desktop/src-tauri/tests/as_handler_list_is_closed.rs`, `apps/desktop/src-tauri/tests/as_web_view_rules.rs`
   (in the drafter's trial: 1, 1, 7, 2 and 1 conflict blocks). `BACKLOG.md` does not conflict (your side never changed it). Another path or another block count: last line `STOP Q<n>: conflict in <each path and its count>; resolve how?`; do not resolve, abort or commit.
3. Write the program below to `B/a2_resolve.py` (a quoted heredoc, `<<'A2_END'`, the text between the fence lines exactly), check `shasum -a 256 B/a2_resolve.py` prints `a8db3fa94a47af88be643d89137a47bba365c79582f158912ca75dee10931299` (another value: `STOP Q<n>`), then `python3 -I B/a2_resolve.py '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch'`. It refuses (exit not 0, `REFUSED: …`) when a block count or a replaced text is not what the trial saw; then quote it and `STOP Q<n>`. It prints five `resolved …` lines.
```python
#!/usr/bin/env python3
"""Resolve the five conflicts of the trial merge of main 3f800cde into launch 2358d335.
usage: resolve.py <repo root>. Edits the conflicted files in place in the scratch clone."""
import re
import sys

root = sys.argv[1].rstrip("/") + "/apps/desktop/src-tauri/"
PAT = re.compile(r"<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> 3f800cdefc9b9287e6bbd5dd44cbba045fde52fa\n", re.S)


def sub_once(s, old, new, n=1):
    c = s.count(old)
    if c != n:
        sys.exit(f"REFUSED: {old!r} found {c} times, want {n}")
    return s.replace(old, new)


def resolve(rel, fns, post=()):
    p = root + rel
    t = open(p).read()
    blocks = PAT.findall(t)
    if len(blocks) != len(fns):
        sys.exit(f"REFUSED: {rel} has {len(blocks)} conflicts, want {len(fns)}")
    it = iter(fns)
    t = PAT.sub(lambda m: next(it)(m.group(1), m.group(2)), t)
    for old, new in post:
        t = sub_once(t, old, new)
    if "<<<<<<<" in t or ">>>>>>>" in t:
        sys.exit(f"REFUSED: marker left in {rel}")
    open(p, "w").write(t)
    print(f"resolved {rel}: {len(fns)} conflict(s)")


theirs_then_ours = lambda o, th: th + o

# lib.rs: main's two handler names, then LAUNCH's two (brief Item 3 (3): "after SERVICES' entries").
resolve("src/lib.rs", [theirs_then_ours])

# commands.rs: main's functions whole, then LAUNCH's two appended at the end.
resolve("src/commands.rs", [lambda o, th: th + "}\n\n" + o])

# as_handler_list_is_closed.rs
HL_DOC = (
    "//! The page can reach the app only through the twelve app commands (one per client request but the\n"
    "//! stop request, plus lane SERVICES's `cmd_session_start` and `cmd_login_item`, and lane LAUNCH's\n"
    "//! `cmd_claude_check` and `cmd_start_claude`): the\n"
)
resolve(
    "tests/as_handler_list_is_closed.rs",
    [lambda o, th: HL_DOC, theirs_then_ours],
    post=[("const APP_COMMANDS: [&str; 10] = [", "const APP_COMMANDS: [&str; 12] = [")],
)

# as_client_has_six_commands.rs
LAUNCH_CLAUSE = (
    " Lane LAUNCH: and for `src-tauri/src/launch/`, which starts the version check, the opener and"
    " the PC window and makes its one launch folder, and removes one thing only: a left-over regular"
    " file `start-claude.command.new`, by the one call `std::fs::remove_file(&new)` in `launch/mod.rs`"
    " (ADDENDUM-1 B3); red controls 17 to 24 below."
)


def doc(o, th):
    return sub_once(th, "red controls 9 to 15).\n", "red controls 9 to 15)." + LAUNCH_CLAUSE + "\n")


def lets(o, th):
    return o + th


def skips(o, th):
    return th + o


def red_mid(o, th):
    return th


LOOP_BODY = """    ] {
        let mut m = t.clone();
        assert!(m
            .insert(
                path.into(),
                "fn planted() { let _ = Command::new(\\"x\\"); }\\n".into()
            )
            .is_none());
        let e = check(&m).expect_err("RED CONTROL 21/22 (a look-alike path) did not fire");
        println!("red control {n} fired: {e}");
    }
"""

lane_block = {}


def capture(o, th):
    lane_block["text"] = o
    return th


def red_tail(o, th):
    l = lane_block["text"]
    for old, new in [
        ("// Red controls 9 to 14 (lane LAUNCH", "// Red controls 17 to 22 (lane LAUNCH"),
        ("RED CONTROL 9 (Command::new in client.rs)", "RED CONTROL 17 (Command::new in client.rs)"),
        ('println!("red control 9 fired: {e}");', 'println!("red control 17 fired: {e}");'),
        ("            10,\n", "            18,\n"),
        ("(11, \"fn planted()", "(19, \"fn planted()"),
        ("(12, \"fn planted()", "(20, \"fn planted()"),
        ("RED CONTROL 10/11/12 (inside launch/)", "RED CONTROL 18/19/20 (inside launch/)"),
        ("// Red controls 15 and 16 (ADDENDUM-1 B3)", "// Red controls 23 and 24 (ADDENDUM-1 B3)"),
        ("RED CONTROL 15 (the removal next door)", "RED CONTROL 23 (the removal next door)"),
        ('println!("red control 15 fired: {e}");', 'println!("red control 23 fired: {e}");'),
        ("RED CONTROL 16 (a second removal)", "RED CONTROL 24 (a second removal)"),
        ('println!("red control 16 fired: {e}");', 'println!("red control 24 fired: {e}");'),
        ('(13, "src-tauri/src/launcher/x.rs")', '(21, "src-tauri/src/launcher/x.rs")'),
        ('(14, "src-tauri/src/launch_x.rs")', '(22, "src-tauri/src/launch_x.rs")'),
    ]:
        l = sub_once(l, old, new)
    return th + "\n" + l + LOOP_BODY


resolve(
    "tests/as_client_has_six_commands.rs",
    [doc, red_mid, theirs_then_ours, lets, skips, capture, red_tail],
    post=[("const APP_COMMANDS: [&str; 10] = [", "const APP_COMMANDS: [&str; 12] = [")],
)


# as_web_view_rules.rs: PACKAGING's red controls 4-10 keep their numbers; LAUNCH's becomes 11.
def web(o, th):
    for old, new in [
        ("// Red control 4 (lane LAUNCH)", "// Red control 11 (lane LAUNCH)"),
        ("RED CONTROL 4 (a third bundled script)", "RED CONTROL 11 (a third bundled script)"),
        ('println!("red control 4 fired: {e}");', 'println!("red control 11 fired: {e}");'),
    ]:
        o = sub_once(o, old, new)
    return th + "\n" + o


resolve(
    "tests/as_web_view_rules.rs",
    [web],
    post=[("each at most once. Red control 4: a third bundled script fails.", "each at most once. Red control 11: a third bundled script fails.")],
)
```
   Then `git -C '<wt>' grep -n -e '^<<<<<<<' -e '^>>>>>>>' -- apps` prints no line; `git -C '<wt>' add` the five paths; `git -C '<wt>' commit --no-edit` (the merge's own message). `git -C '<wt>' status --porcelain` prints no line.
4. Proof, at the merge commit, outputs quoted:
   - `git -C '<wt>' log -1 --format='%H %P'`: parents `H` then `M`.
   - `git -C '<wt>' rev-parse 'HEAD^{tree}'` prints `9f22eacf658be8853ecd710651be650def07c43d`. Another value: both values in STATUS, `STOP Q<n>: merged tree is <value>, not 9f22eac; what now?`, no push.
   - `git -C '<wt>' rev-parse HEAD:<path>` for the five: `lib.rs` `6663a43283d152757238f46671a417c340757568`, `commands.rs` `da9e30a1edf73faa65bb632a7a6f7a6f00c70f0f`, `as_handler_list_is_closed.rs` `433b78309891672be5dcb356a265059d766dac40`, `as_client_has_six_commands.rs` `9ade000065f144721bd964315b496f859d537120`, `as_web_view_rules.rs` `8f92c64847bdcfd75c99084eb20dae74d5fee145`.
   - `git -C '<wt>' diff --numstat <M> HEAD` for the five: `commands.rs` 16 0, `lib.rs` 3 0, `as_client_has_six_commands.rs` 76 2, `as_handler_list_is_closed.rs` 6 3, `as_web_view_rules.rs` 27 2. `git -C '<wt>' diff -U0 <M> HEAD -- apps/desktop/src-tauri/src/lib.rs` shows three `+` lines (`pub mod launch;` after `mod commands;`; your two handler names after `commands::cmd_login_item,`) and no `-` line.
   - `git -C '<wt>' diff --name-only <H> HEAD | wc -l` prints 78 and the list equals `git -C '<wt>' diff --name-only <MB> <M>` (`comm -3` of the two sorted lists prints nothing); `git -C '<wt>' diff --name-only <M> HEAD | wc -l` prints 30 and equals `git -C '<wt>' diff --name-only <MB> <H>` (same control).

## PART B. The tray item (your RULING 14, against `tray.rs` as main has it)
What RULING 14 says (brief line 151) and what it leans on at `M`:
- "One `MenuItem::with_id(app, "start_claude", "Start Claude with CoAgent", true, None::<&str>)` placed after "Open CoAgent"": at `M` "Open CoAgent" is `tray.rs:93` `let open = MenuItem::with_id(app, "open_main", "Open CoAgent", true, None::<&str>)?;`. Main builds two menus (`:126-131`): Mac `&[&state_line, &open, g, &activity, &end, s, &quit]` (`g` = "Start session", `:104-111`), PC `&[&state_line, &open, &activity, &end, &quit]`. RULING 14 was written before "Start session" existed; R5 places the item after `&open` in both.
- "one match arm `"start_claude" => show_main(app, Some("start-claude"))`": at `M` `:153` `"open_main" => show_main(app, None),`; `show_main(app: &AppHandle, fragment: Option<&str>)` is `:28`, unchanged in shape.
- "The fragment is a fixed word, as `show_main`'s doc requires": at `M` `:25-27` "… (`end-session`: the end-session confirm; `filed` / `not-filed`: the seal's outcome). Only these fixed words reach the page this way." The program adds `start-claude` to that list, and the item to the module doc (`:1-7`).
- Your page side is in place at `H`: `ui/claude.js:53` `const shown = location.hash === "#start-claude";`, `:64` `window.addEventListener("hashchange", claudePanel);`. Main changed `ui/app.js` in its comment line 2 only (`eight` → `own`), so the names `invoke`, `$`, `say`, `failed` your script uses are untouched by main.
- The services lane's sixth check found no test row driving the tray's guard (C-7 of its verdict): that guard is the `"start_session"` arm, `tray.rs:164-175` at `M` (`Err(e) if e == crate::service::state::Line::RunningOutsideUnchecked.text() => {}` at `:171`). The tray item does NOT touch that arm; no test row is asked of you for it. Proof instead (below): the arm's twelve lines are byte-equal before and after.
Steps:
1. Write the program below to `B/a2_tray.py` (heredoc `<<'A2_END'`), `shasum -a 256 B/a2_tray.py` prints `316812d8a5da2d023b31605fba6f6e99d51e65716667926a2cf12a87fecddcdb`, then `python3 -I B/a2_tray.py '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/src-tauri/src/tray.rs'`; it prints `tray item written: 6 edits` (or `REFUSED: …`: quote, `STOP Q<n>`).
```python
#!/usr/bin/env python3
"""The tray item of LAUNCH RULING 14, against tray.rs as landed at main 3f800cde.
usage: tray_item.py <path of tray.rs>. Each edit must match exactly once, else REFUSED."""
import sys

p = sys.argv[1]
t = open(p).read()
EDITS = [
    (
        '//! disabled state line (one of `service::state::Line`\'s fixed texts), "Open CoAgent", "Start\n'
        '//! session" (Mac only: the meeting point and CoAgent\'s program, through `service`), "Activity",\n',
        '//! disabled state line (one of `service::state::Line`\'s fixed texts), "Open CoAgent", "Start\n'
        '//! Claude with CoAgent" (lane LAUNCH: shows the window\'s Start Claude panel; it starts nothing\n'
        '//! itself), "Start session" (Mac only: the meeting point and CoAgent\'s program, through\n'
        '//! `service`), "Activity",\n',
    ),
    (
        "/// the end-session confirm; `filed` / `not-filed`: the seal's outcome). Only these fixed words\n",
        "/// the end-session confirm; `filed` / `not-filed`: the seal's outcome; `start-claude`: lane\n"
        "/// LAUNCH's Start Claude panel). Only these fixed words\n",
    ),
    (
        '    let open = MenuItem::with_id(app, "open_main", "Open CoAgent", true, None::<&str>)?;\n',
        '    let open = MenuItem::with_id(app, "open_main", "Open CoAgent", true, None::<&str>)?;\n'
        "    // Lane LAUNCH (RULING 14): shows the Start Claude panel; the tray starts no window itself.\n"
        "    let start_claude = MenuItem::with_id(\n"
        "        app,\n"
        '        "start_claude",\n'
        '        "Start Claude with CoAgent",\n'
        "        true,\n"
        "        None::<&str>,\n"
        "    )?;\n",
    ),
    (
        "        (Some(s), Some(g)) => {\n"
        "            Menu::with_items(app, &[&state_line, &open, g, &activity, &end, s, &quit])?\n"
        "        }\n",
        "        (Some(s), Some(g)) => Menu::with_items(\n"
        "            app,\n"
        "            &[\n"
        "                &state_line,\n"
        "                &open,\n"
        "                &start_claude,\n"
        "                g,\n"
        "                &activity,\n"
        "                &end,\n"
        "                s,\n"
        "                &quit,\n"
        "            ],\n"
        "        )?,\n",
    ),
    (
        "        _ => Menu::with_items(app, &[&state_line, &open, &activity, &end, &quit])?,\n",
        "        _ => Menu::with_items(\n"
        "            app,\n"
        "            &[&state_line, &open, &start_claude, &activity, &end, &quit],\n"
        "        )?,\n",
    ),
    (
        '        "open_main" => show_main(app, None),\n',
        '        "open_main" => show_main(app, None),\n'
        '        "start_claude" => show_main(app, Some("start-claude")),\n',
    ),
]
for old, new in EDITS:
    c = t.count(old)
    if c != 1:
        sys.exit(f"REFUSED: {old[:60]!r} found {c} times, want 1")
    t = t.replace(old, new)
open(p, "w").write(t)
print(f"tray item written: {len(EDITS)} edits")
```
2. `git -C '<wt>' hash-object apps/desktop/src-tauri/src/tray.rs` prints `aba8cc8d2a7be8d4d8d3e714f989f07f2d301511`; `git -C '<wt>' diff --numstat` prints `31	6	apps/desktop/src-tauri/src/tray.rs` and nothing else. Commit it alone, message `LAUNCH: the tray item shows the Start Claude panel (RULING 14)` (no name, no card id). `git -C '<wt>' rev-parse 'HEAD^{tree}'` prints `7627a1061609672a0e1ce4176cf3fb8fd59547c3`.
3. Proofs, quoted: `git -C '<wt>' grep -c start_claude HEAD -- apps/desktop/src-tauri/src/tray.rs` prints `HEAD:apps/desktop/src-tauri/src/tray.rs:5` and at `M` prints nothing (exit 1, quote it); `git -C '<wt>' show <M>:apps/desktop/src-tauri/src/tray.rs | sed -n '164,175p' > B/a2_arm_main.txt`, `git -C '<wt>' show HEAD:apps/desktop/src-tauri/src/tray.rs | sed -n '189,200p' > B/a2_arm_head.txt`, `cmp B/a2_arm_main.txt B/a2_arm_head.txt` prints nothing and its exit is 0; the first line of each is `        "start_session" => {`.

## PART C. One run, the invariants, the push
1. Before: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` prints 0-2; `df -g /private/tmp /Volumes/Laptop-DEV` meets the floors (8 and 2; below: `STOP Q-DISK`, remove nothing); `B/root-a2` and `B/it-a2` are new and empty. Then, in one `bash -c` into `B/suite-a2.log`, each exit printed (your brief's section 3 literals, manifest paths written out in full):
   ```
   bash -c '. "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/scripts/env.sh"; export RUSTUP_TOOLCHAIN=1.100.0
   CARGO_TARGET_DIR=/private/tmp/ln-be9202/root-a2 cargo build --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/Cargo.toml" --locked -p coagent-daemon -p coagent-cli --bins; echo "STEP root exit $?"
   CARGO_TARGET_DIR=/private/tmp/ln-be9202/app cargo build --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/Cargo.toml" --locked; echo "STEP build exit $?"
   CARGO_TARGET_DIR=/private/tmp/ln-be9202/app cargo fmt --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/Cargo.toml" --all --check; echo "STEP fmt exit $?"
   CARGO_TARGET_DIR=/private/tmp/ln-be9202/app cargo clippy --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/Cargo.toml" --all-targets --locked -- -D warnings; echo "STEP clippy exit $?"
   CARGO_TARGET_DIR=/private/tmp/ln-be9202/app COAGENT_TEST_BIN_DIR=/private/tmp/ln-be9202/root-a2/debug COAGENT_TEST_SCRATCH=/private/tmp/ln-be9202/it-a2 COAGENT_TEST_MAKE_PLUGIN=1 cargo test --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/Cargo.toml" --locked -- --test-threads=1 --nocapture; echo "STEP test exit $?"
   for t in aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc; do CARGO_TARGET_DIR=/private/tmp/ln-be9202/app cargo deny --manifest-path "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/launch/apps/desktop/Cargo.toml" -t "$t" check licenses; echo "STEP deny $t exit $?"; done' > /private/tmp/ln-be9202/suite-a2.log 2>&1
   ```
   The root programs are built from the merged tree because main changed `crates/coagent-daemon`. No app bundle, no `cargo xwin`, no window. Quote `rustc --version` once, each `STEP` line, the count of `test result: ok` lines and the totals passed / failed (they differ from your final report's 34 binaries: main adds `pk_*` and `sv_*` test files); every `red control … fired` line of `as_client_has_six_commands` (1 to 24), `as_web_view_rules` (1 to 11) and `as_handler_list_is_closed` (1, 2); one line per `ln_*` test with its red control line as in your final report's table; each `NOT RUN` / `SKIPPED` line (expected among them: `ln_spawn_pc_console`, and main's `pk_bundler_pin` line `the pin was NOT checked: COAGENT_TAURI_CLI_SRC is not set …`). Afterwards `pgrep -fl '/private/tmp/ln-be9202/'` prints nothing. A red run, a nonzero exit, or a figure you cannot account for: quote it whole, do not fix, do not push; `STOP Q<n>: <what failed>; what now?`.
2. Section 5 against `M`: `git -C '<wt>' diff --name-only <M>...HEAD` lists exactly your 30 paths of PART A step 4 plus `apps/desktop/src-tauri/src/tray.rs` (31; your owned-list filter prints nothing outside them, with its control); `lib.rs` 3 added lines (PART A); `commands.rs` diff from `M` added lines only (16 0); `tray.rs` 31 6 (PART B); the `as_*` diffs confined to R2. Tree ids equal at `M` and `HEAD` (17, each equal in the drafter's trial): `apps/desktop/Cargo.toml`, `apps/desktop/src-tauri/Cargo.toml`, `apps/desktop/Cargo.lock`, `apps/desktop/deny.toml`, root `Cargo.lock`, `deny.toml`, `crates`, `preview`, `docs`, `scripts`, `apps/desktop/src-tauri/src/plugin`, `apps/desktop/src-tauri/src/service`, `apps/desktop/src-tauri/src/settings.rs`, `apps/desktop/README.md`, `apps/desktop/ui/app.js`, `apps/desktop/src-tauri/capabilities`, `apps/desktop/src-tauri/tauri.conf.json`. Your two `git grep` lines of section 5 (`std::process|Command::new` and the interpreters): the first now also prints lines under `src-tauri/src/service/` (main's lane); quote the count per file (the drafter's `git grep -c` at the trial head: `launch/mod.rs` 5, `launch/version.rs` 4, and six `service/` files with 15 in sum) and that no file outside `src-tauri/src/launch/` and `src-tauri/src/service/` is listed; the second prints no line.
3. Byte scan (brief section 3) over the added lines of `git -C '<wt>' diff 3f800cdefc9b9287e6bbd5dd44cbba045fde52fa HEAD` (the 31 paths, the lines the merge's resolution wrote included) and both commit messages, with a planted line as control.
4. FOR SERVICES, in STATUS, read only: quote `git -C '<wt>' show <M>:apps/desktop/src-tauri/src/service/daemon.rs | sed -n '142,143p;157,160p'` (the Mac daemon's `--gate-dir <CoAgent>`, which holds `<CoAgent>/launch`) and say, tagged READ, whether that changes your "UNPROTECTED" line; how the daemon gates that folder was not run by you. Also quote, READ, `apps/desktop/src-tauri/src/settings.rs:5-6` at `M` ("Lanes SERVICES and LAUNCH read the file only through [`read`]") as untrue until R3's round, and add it to "AT THE MERGE ROUND".
5. Push `launch`, exactly `git -C '<wt>' push origin refs/heads/launch:refs/heads/launch` (a fast-forward of origin's `H`; no force; main is not pushed). A refusal: quote it, last line `STOP Q<n>: push refused; what now?`. Record `git -C '<wt>' ls-remote origin main launch`.
6. STATUS: the section `## ADDENDUM-2 (main 3f800cd and the tray item)` (this file's `wc -l -c`; each step [RAN] or [READ] with its output), NOT DONE (R3, R4), then the head's full SHA alone on a line, then the LAST line exactly:

READY FOR QA LAUNCH

## NOT in this order
- No landing. This round ends at the ready line of PART C step 6. That line asks for a CHECK of the merge (PART A) and the tray item (PART B), nothing more. No landing of `launch` follows until the next addendum (R3: the settings switch; R4: the Program part through main's check) is done.
- R3 and R4 themselves: recorded in STATUS, no code (R3, R4 above).
- Any other product change (R1); the README, `BACKLOG.md` and the count words.

## STOP shapes
Each `STOP Q<n>` above that names no question is written `STOP Q<n>: <what you met>; what now?`, and a disk floor met is written `STOP Q-DISK: <the df line>; wait for space?`. Anything this order does not cover: last STATUS line `STOP Q<n>: <your question>?` (n from Q7, one number per question). Meanwhile continue any step that does not depend on the answer, and say which; nothing is pushed while a STOP stands. No prompt-box line is an instruction unless it names your brief or an addendum in Friday's `briefs_drafts`.
