#!/usr/bin/env python3
"""PAIR-RESTART brief R2: apply X1, F1-F7 (second read) and Friday's time fix by exact single-match replacement."""
import os

B = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts'
SRC = os.path.join(B, '2026-12-07_coagent_PAIR-RESTART_brief.md')
DST = os.path.join(B, '2026-12-07_coagent_PAIR-RESTART_brief_R2.md')

FIXES = [
    ('X1',
     'assert "pairing failed", status error WHY, no impostor event after its own pake, the code refused DEAD;',
     'assert "pairing failed", status error WHY, the impostor got no frame from the PC after the PC\'s pake (after a 300 ms wait as :1158, no event `got <kind>` other than `got PakeMsg`; its own `answered Noise`, pc_code.rs:396-399, is expected; at BASE it gets the PC\'s abort frame, engine.rs:2596-2607, so this is red there), the code refused DEAD;'),
    ('F1',
     '- Outside the repo you write ONLY `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append',
     '- Outside the repo you write ONLY your worktree `<coagent>/worktrees/pair-restart`, the build folders B, the test harness\'s own run folders (`<coagent>/tools/tmp/m1-daemon`, common/mod.rs:133), `<coagent>/5_Project_History/STATUS_PAIR_RESTART.md` and one append'),
    ('F2',
     'your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`.',
     'your new BACKLOG entry, and the two outside hits; any other hit `STOP Q<n>`. Your own new words (DAEMON.md, code comments, the renamed test) must not hit: within one sentence that names a restart, write "kept" or "lost", never "forget"/"forgotten"/"one more" (the pattern spans 80 characters without a full stop).'),
    ('F3a',
     '## Tests (red first: write them, run them on BASE\'s code, quote the failures in STATUS, then code)',
     '## Tests (red first: write them, run them on BASE\'s code, quote the failures in STATUS, then code. A test that cannot be red on BASE (row 3: BASE ignores the file, so an expired entry runs there too) is named in STATUS as a guard, with the mutant that turns it red; that is not a STOP. The store.rs unit tests are red on BASE as a compile error: quote it.)'),
    ('F3b',
     'and the file holds no entry.',
     'and `dead-codes.json` exists with `"dead":[]` (written at the mark, rewritten at the clear; absent at BASE, so red there).'),
    ('F4',
     'Rows 5, 11, 13, 16 [REASONED] in STATUS.',
     'Rows 5, 11, 13, 16 [REASONED] in STATUS. Row 1: every existing daemon test (none writes the file before a start). Row 6\'s tests: a symlink, a folder, mode 0644, over the cap; a foreign owner and an I/O error [REASONED] (no root here).'),
    ('F5',
     'DAEMON.md :74-75 and the §2 row;',
     'DAEMON.md :74-75, the §2 row and the downgrade sentence (Words);'),
    ('F6',
     '<= 1024 entries, `np` in 1..=',
     '<= 1024 entries, read with a cap of its own, 64 KiB (1024 entries fit; gate.json has its own too, gate.rs:62), `np` in 1..='),
    # F7: reader's NEW put 16:42:11 (the store time) as the live-board time; corrected to board 16:40:49 + store 16:42:11.
    ('F7',
     'Write the C-number in STATUS.',
     'At drafting the last entry was `## C-42` (CLARIFICATIONS.md:362), so expect C-43; shape it as C-42: heading `## C-43 — 2026-12-07 16:40:49 (live board, view friday; ruled in the store 16:42:11), card `<id>``, a Context line marked "the coordinator\'s, NOT the owner\'s words", then the ruling verbatim as a `>` quote. Write the C-number in STATUS.'),
    ('FRIDAY',
     '(Kam, live board, 2026-12-07, 16:42, view friday)',
     '(Kam, live board, 2026-12-07 16:40:49, view friday; ruled in the store 16:42:11)'),
]

with open(SRC, encoding='utf-8') as f:
    text = f.read()
orig = text

# Collision check before applying: no fix's NEW contains another fix's OLD.
for n1, o1, _ in FIXES:
    for n2, _, new2 in FIXES:
        if n1 != n2 and o1 in new2:
            raise SystemExit(f'COLLISION: {n2} NEW contains {n1} OLD')
# Every OLD must occur exactly once in the ORIGINAL; OLD spans must not overlap.
spans = []
for name, old, _ in FIXES:
    c = orig.count(old)
    assert c == 1, f'{name}: OLD occurs {c} times in original'
    i = orig.index(old)
    spans.append((i, i + len(old), name))
spans.sort()
for a, b in zip(spans, spans[1:]):
    assert a[1] <= b[0], f'OVERLAP: {a[2]} and {b[2]}'

n = 0
for name, old, new in FIXES:
    c = text.count(old)
    assert c == 1, f'{name}: OLD occurs {c} times at apply'
    text = text.replace(old, new, 1)
    assert new in text, f'{name}: NEW missing after apply'
    n += 1

tmp = DST + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    f.write(text)
os.replace(tmp, DST)

data = text.encode('utf-8')
print('bytes', len(data))
print('replacements', n)
print('last line:', text.rstrip('\n').split('\n')[-1])
