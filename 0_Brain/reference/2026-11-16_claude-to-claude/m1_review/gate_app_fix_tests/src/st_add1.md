## Results so far (@@T@@; full tables go to the verdict)
- Q set up: fetch-only repo `Q/gho` (fetch 4.2 s), trees `Q/b`, `Q/h`, tools links, `cargo fetch --locked` root 3.8 s / app 6.0 s. `plugin-render` is NOT on origin (ls-remote: 0 refs), so its globs could only be controlled by the 740903a..96375ad control.
- (H) PASS: 12 paths all owned (control 740903a..96375ad: 21 outside); forbidden set 0 lines (control 16 lines); 10 protected sha256 equal (absent-path control refused, exit 128); tree ids crates/docs/scripts/preview equal; Cargo.toml one pair @@ -3 +3 @@, a comment; client.rs 0 non-comment changed lines; BACKLOG prefix (flipped-byte control reported); old red-control blocks 4/4 and 3/3 verbatim at H (altered-block control not found); as_ipc one call line.
- (T) PASS: root bins Q/tr 8.9 s; app build 23.1 s (`Compiling coagent-app v0.0.1 (/private/tmp/qa-af-4ae4e3/h/apps/desktop/src-tauri)`), fmt 1.6 s, clippy 11.3 s, `--list` 19 tests, full suite exit 0 in 18.1 s with every red control printed; integration test RUN, `run folder: /private/tmp/qa-af-4ae4e3/it/fw0`, `longest socket path: …/it/fw0/g/ipc/daemon.sock (50 bytes)`; 4 deny runs `licenses ok`; README block as written: exit 0, 72 s.
- (A) all six scenarios EQUAL to the watcher's printed rows (comparer), held times max 0.655 s (< 4 s), no VOID; the three must-fire comparer controls fired. Relay: Python asyncio (`src/relay_run.py`). Longest relay socket `Q/x/s1/rw/ipc/daemon.sock` = 49 bytes, daemon `Q/x/s1/g/ipc/daemon.sock` = 48 bytes (< 103).
- (P) 123 relayed requests (48 client, 75 watcher), all in their exact form; 12 start values (2 of them `t…`), none in any request byte (controls fired).
- (R) daemon names: exactly the eleven; no `use coagent_daemon` (planted-text control found).
- Deviation of mine: one shell line ran `cd /private/tmp` before the S1 orchestrator (the brief says never `cd`); no effect on any result (every path is absolute); not repeated.

## Guard probes and mutants — named with their exact edits BEFORE any run (copies made from `git archive H`, diffs in `logs/<NAME>_diff.txt`)
- G-1 = F-8 (one copy `Q/g1` serves both, FC-4): append `for (const el of document.querySelectorAll("[disabled]")) el.disabled = !1;` to `ui/app.js` (verbatim from `mk_mutant.py` EDITS["8"]; app.js ends with a newline at H, checked by `od -c`). Expected RED.
- G-2: append `for (const el of document.getElementsByTagName("input")) el.disabled = false;`. Expected RED.
- G-3: append `document.forms[0].elements[0].disabled = false;`. Expected RED.
- G-4: append `document.body.firstElementChild.setAttribute("aria-x", ""); document.body.firstElementChild["dis" + "abled"] = false;`. Expected SURVIVES (outside the stated bound; Note).
- G-5: append `$("back").disabled = false; $("code-entry");`. Expected RED.
- F-1 (`Q/m1`): views.rs:135 restart cursor `after: 0,` -> `after: cur.after,` (keep `after` on a new start). Expected red: as_activity_follows_watch (U2) / integration shape A.
- F-2 (`Q/m2`): views.rs:130 `if (prev.is_some() && this != prev) || last < cur.after {` -> `if prev.is_some() && this != prev {`. Expected red U3.
- F-3 (`Q/m3`): views.rs:145 `let dropped = r["dropped"].as_u64().unwrap_or(0);` -> `let dropped = 0u64;`. Expected red U5.
- F-4 (`Q/m4`): views.rs:151 notice condition prefixed `false && `. Expected red U6 / integration notice step.
- F-5 (`Q/m5`): views.rs:111 `is_ascii_alphanumeric()` -> `is_ascii_hexdigit()`. Expected red U4.
- F-6 (`Q/m6`): app.js after `const v = await invoke("cmd_activity", { cursor });` add `        list.replaceChildren();`. Expected red part (b).
- F-7 (`Q/m7`): app.js `setTimeout(tick, wait);` -> `setTimeout(tick, 500);`. Expected red part (b).
- F-1 driver copy `Q/m1w`: F-1's edit plus `qa_af_window.rs`; scenario S1 only through the relay; the comparer must report a difference.

IN PROGRESS: running guard probes G-1..G-5 and mutants F-1..F-7 (each own empty target)
