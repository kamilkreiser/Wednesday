#!/usr/bin/env python3
# Record of how 2026-12-07_coagent_PAIR-RESTART_brief.md was made from the DRAFT:
# every replacement asserts its old text occurs exactly once in the seat part.
# Departures from the findings' exact text are marked DEPARTURE and listed in the FOR-FRIDAY file.
import os, sys

B = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts'
SRC = os.path.join(B, '2026-12-07_coagent_PAIR-RESTART_brief_DRAFT.md')
DST = os.path.join(B, '2026-12-07_coagent_PAIR-RESTART_brief.md')

text = open(SRC, encoding='utf-8').read()
SEP = '\n---\n\n## FOR FRIDAY, NOT FOR THE SEAT'
assert text.count(SEP) == 1, 'separator'
seat = text[:text.index(SEP)].rstrip('\n') + '\n'

def H(s):
    return [l for l in s.splitlines() if l.startswith('#')]

heads_before = H(seat)
log = []

def rep(tag, old, new):
    global seat
    n = seat.count(old)
    assert n == 1, f'{tag}: old text occurs {n} times'
    seat = seat.replace(old, new)
    log.append(tag)

# line 1
rep('L1 DRAFT removed', '2026-12-07. DRAFT. READ WHOLE FIRST.', '2026-12-07. READ WHOLE FIRST.')

# B1
rep('B1', 'row 9 the same before the link;',
    'row 9 [REASONED] in STATUS (the mark\'s write precedes the link in the same pairing, engine.rs:2572-2575, :2765-2767), plus a store.rs unit test that the clear keeps every other entry;')

# B2 (+ M1 test, + M2 into the REASONED list: commission rulings)
rep('B2 + M1 test + M2', 'row 14 by `pc_dead_code_linked_code_as_before`. Rows 5, 11, 13 [REASONED] in STATUS.',
    'row 14: in `pc_dead_code_linked_code_as_before`, after the two `end`s, `run.stop(b); run.start(b);` then the same `refused(&j, "invite_refused", CODE_REFUSED)`, and the file holds no entry. '
    'Row 15: in `pc_dead_code_refused_after_a_failed_guess`, after the second code links (`:1011-1014`), `end` on both, `run.stop(b); run.start(b);`, then the first code is refused DEAD (mutant: the clear writes an empty list). '
    'Rows 5, 11, 13, 16 [REASONED] in STATUS.')

# B3 (DEPARTURE: hit list corrected to what git grep printed at c2f59eb)
rep('B3 (DEPARTURE: hit list)',
    "Then `git grep -n -i -E 'forgets|memory only|restart' -- docs crates/coagent-daemon`: an exception left is `STOP Q<n>`.",
    "Then `git -C '<wt>' grep -n -i -E 'restart[^.]{0,80}(forget|one more)|forgets (it|that the code)|known_residual|restart_forgets|STOP Q10|memory only[^.]{0,40}(dead|code)' -- .`: "
    "at BASE BACKLOG.md:2070,2073,2117, DAEMON.md:284,285, engine.rs:307,1980, pc_code.rs:1167,1171,1200, and two hits outside this lane (`apps/desktop/src-tauri/tests/as_activity_follows_watch.rs:657`, `crates/coagent-audit/tests/gate_return_r2.rs:315`); "
    "at your head only those three BACKLOG lines (append only), your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`.")

# F1
rep('F1', 'Order and shape follow `Gate::taint` (`gate.rs:491-525`).',
    'This is the OPPOSITE of `Gate::taint` (gate.rs:491-525, write first). Memory first is safe here only because a failed write ends the pairing before `handle`, so no retry can skip the write.')

# F2
rep('F2', 'then write the whole live list, `until` = `util::unix_now()` + 600,',
    "then write the whole live list (passed Instant ends left out), each `until` = `util::unix_now()` + that entry's remaining seconds rounded up (new one + 600; never extended); `unix_now()` = 0 (util.rs:20-25) counts as a failed write,")

# F3
rep('F3', 'A failed write aborts the pairing through `fail_pairing_with` (`:2492`) before `handle`, so nothing more is sent for that guess; the reply is the existing failure text; the log names the file.',
    'A failed write calls `fail_pairing_with(None, WHY)` (`:2492`) before `handle`: no pairing frame follows (the Confirm is made only in `handle`, coagent-crypto pairing.rs:295-307); the mailbox is burned (:2500); `join_code` gets "pairing failed" (:2505). WHY = "the record of this code\'s try could not be saved" (status `pairing.error`). The log names `dead-codes.json`. [Q-B RULED: abort]')

# F4 (DEPARTURE: Q-A named as an open question to the owner, per the commission)
D7 = '- D7 Unix: 0600 from creation in the 0700 folder (`datadir.rs:19-20`, `:317-335`). Windows: no mode set (`:937-938`); only the profile rule (`:481`). Nothing more established.\n'
rep('F4 (DEPARTURE: Q-A gloss)', D7, D7 +
    '- D8 [AWAITS Q-A, an open question to the owner: whether a damaged or unreadable file refuses the start; built as refuse-start] Resting on it: D5\'s error path with gate.rs\'s three shapes (:280, :285, :291): "dead-codes.json cannot be read (<e>); refusing to start", "dead-codes.json is unreadable; refusing to start", "dead-codes.json is not valid; refusing to start"; rows 6, 7 and row 8\'s restart; the row 6/7 tests; DAEMON.md :74-75 and the §2 row; store.rs:6-7; BACKLOG\'s closing entry. Each code line carries the comment `Q-A`; list every site file:line in STATUS.\n')

# F5 (two parts)
rep('F5 row 8', '| aborted before `handle`; refused this life; runs after a restart |',
    '| aborted before `handle`; refused this life; after a restart with the fault gone, runs (folder still there: row 6) |')
rep('F5 tests', 'Row 8: a folder made at the file\'s name while running (as `p1p_taint_persists.rs:146`);',
    'Row 8: a folder at the file\'s name while running (as `p1p_taint_persists.rs:146`); assert "pairing failed", status error WHY, no impostor event after its own pake, the code refused DEAD; then stop, remove the folder, start: the code runs;')

# F6 seat side: Scope addition + line-55 exception (DEPARTURE: the finding's ellipsis read as "keep the start of the sentence")
OLD55 = 'No name, path, card id or code word in a committed file or message.'
rep('F6 line 55 (DEPARTURE: ellipsis)', OLD55,
    'No name, path, card id or code word in a committed file or message (the CLARIFICATIONS.md line, outside the repo, excepted).\n'
    '- Outside the repo you write ONLY `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append to `<coagent>/1_Project_Definition/CLARIFICATIONS.md`: as the next C-number, the owner\'s words verbatim: `Decision general-c2c-pair-code-restart-forgets-dead-code-1207: a — Land now, close it right after` (Kam, live board, 2026-12-07, 16:42, view friday). Write the C-number in STATUS. If that file is not where this says, say so; do not make a new one.')

# F7
rep('F7', '- `BACKLOG.md:2070-2074`, `:2115-2120`: close with the commit; `:2129-2134`: name the kept clock.',
    '- `BACKLOG.md` APPEND ONLY, no existing line changed: one entry at the end shaped like the `Correction (…)` entries (:2069, :2136), closing "A dead code is remembered in memory only" and "A dead-code record that survives a restart" by sha (the kept form refuses the start, not the quarantine :2116 named), and answering "The dead-code record\'s life is counted on the monotonic clock": wall clock on disk, a future end clamped to 600 s.')

# F8 (DEPARTURE: file named) + M4 + M5 words, inserted after the :290-291 / :297-299 bullet
L49 = '`:297-299` "except that each restart of CoAgent on that machine while the code is still live allows one more:": drop it, add row 8.\n'
rep('F8 + M4 + M5 (DEPARTURE: F8 file prefix)', L49, L49 +
    '- `docs/DAEMON.md:307-310` "daemon keeps a dead code\'s nameplate only (no word, nothing derived from the words)": in memory AND in `dead-codes.json`, still the nameplate only.\n'
    '- `docs/DAEMON.md`: name the limit: the record is forgotten if the owner deletes the file, an uninstall removes the data folder, or another `--data-dir` is used.\n'
    '- `docs/DAEMON.md`: one sentence that a downgrade (a file whose `v` is from a newer build, row 7) refuses the start until the file is moved [Q-A].\n')

# F9
rep('F9', 'the impostor sees no new connection (as `:1155-1159`).',
    'the impostor sees no new connection (as `:1155-1159`), and `run.pid(b)` after `start` differs from before `stop` (common/mod.rs:226-228).')

# F10
rep('F10', '- `STOP Q<n>`: the question in STATUS, then carry on with what does not depend on it.',
    "- `STOP Q<n>`: STATUS's LAST line is `STOP Q<n>: <question>?` and stays last (notes go above it) until Friday's answer arrives as a line at your prompt; meanwhile carry on with what does not depend on it.")

# F11
rep('F11', 'fmt `--check` and clippy `--all-targets --locked -- -D warnings` (`scripts/check.sh:11-12`).',
    'in the same bash -c: `cargo fmt --all --check --manifest-path "<wt>/Cargo.toml"` and `cargo clippy --workspace --all-targets --locked --manifest-path "<wt>/Cargo.toml" -- -D warnings` (check.sh:11-12).')

# F13 (DEPARTURE: scan_dir's real signature; `joined` built as in pc_code_never_on_disk_or_in_a_log)
L44 = '- Unit tests in `store.rs`: decode and clamp (rows 2-4, 7, empty), a pure function.\n'
rep('F13 (DEPARTURE: signature)', L44,
    '- In `pc_dead_code_refused_after_a_failed_guess`, with the code\'s joined forms built as in `pc_code_never_on_disk_or_in_a_log` (`:776-783`), `scan_dir(&db, &joined, &mut hits)` (`:742`) finds nothing while `dead-codes.json` holds the entry.\n' + L44)

# F14
rep('F14', 'IPC replies or `CODE_DEAD_TEXT`', 'IPC replies (apart from WHY, D3) or `CODE_DEAD_TEXT`')

# M3: table heading
rep('M3', '## Case table (on the PC; "code" = a later `join_code` with that nameplate)',
    '## Case table (the load runs at EVERY start on both machines: rows 1, 6, 7 and 13 hold for the Mac\'s daemon too, so a bad file refuses the Mac\'s start as well; the marks and refusals are the PC\'s, the joining side; "code" = a later `join_code` with that nameplate)')

# M5: row 7 world
rep('M5 row 7', '`np` out of range or twice) | start refused | same |',
    '`np` out of range or twice), or `v` from a newer build | start refused | same |')

# M1, M2: rows after row 14
R14 = '| 14 | linked, then restart | as before | cleared |\n'
rep('M1 + M2 rows', R14, R14 +
    '| 15 | two codes live, one links | the clear keeps the other; after a restart the other is still refused | the clear removes that `np` only |\n'
    '| 16 | killed after the write, before `handle` | refused after the restart, though no guess ran | the safe side [REASONED] |\n')

# M6: PC-only list
rep('M6', 'Windows read errors. Name them in STATUS.',
    'Windows read errors; a torn file after a Windows power loss is row 7. Name them in STATUS.')

heads_after = H(seat)
assert 'DRAFT' not in seat.splitlines()[0]
assert 'READY FOR QA PAIR-RESTART' in seat
assert 'general-c2c-pair-restart-damaged-file-1207' not in seat

tmp = DST + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    f.write(seat)
os.replace(tmp, DST)

print('applied', len(log))
for t in log:
    print(' ', t)
print('HEADINGS BEFORE'); [print(' ', h) for h in heads_before]
print('HEADINGS AFTER'); [print(' ', h) for h in heads_after]
