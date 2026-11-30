# W-5 control, and the records behind W-6 and W-8 (read only: files, and `git log` / `git show` in FRIDAY).
import copy, json, re, subprocess

C = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
W = C + '/tools/tmp/qgbbr2/b4af4a'
F = '/Volumes/Laptop-DEV/FRIDAY'
D = '0_Brain/reference/2026-11-16_claude-to-claude'
R = F + '/' + D + '/m1_review'
B = F + '/2_Project_Files/friday/briefs_drafts'
P = C + '/5_Project_History'

print('== W-5 controls (planted in copies of my head outputs)')
s = open(W + '/out/seeds.txt').read().split()[0]
base, head = (json.load(open(W + '/out/mine-%s-%s.json' % (k, s))) for k in ('base', 'head'))
h = copy.deepcopy(head)
h['meta']['refusals'][0][2]['error']['message'] += 'x'
print('refusal text +1 byte: equal pairs %d of %d (unplanted %d)' % (
    sum(a[2] == b[2] for a, b in zip(base['meta']['refusals'], h['meta']['refusals'])), len(h['meta']['refusals']),
    sum(a[2] == b[2] for a, b in zip(base['meta']['refusals'], head['meta']['refusals']))))
ipc = [(b, x) for b, x in zip(base['cells'], head['cells']) if '/ipc/' in b['key'] and b['decision'] == 'ask']
kept = [(b, dict(x, reason=b['reason'])) for b, x in ipc]
lost = lambda pairs: sum(b['reason'].count('; requested by peer key ') == 1 and 'requested by' not in x['reason'] for b, x in pairs)
print('IPC gate asks that lost the clause: %d of %d; with the base reason planted as head: %d of %d' % (
    lost(ipc), len(ipc), lost(kept), len(kept)))


def lines(path, needle, width=330):
    out = []
    for n, l in enumerate(open(path, errors='replace'), 1):
        i = l.find(needle)
        if i >= 0:
            out.append((n, l[max(0, i - width // 2): i + width // 2].rstrip('\n')))
    return out


print('== W-6 records, oldest first')
for path, needle in ((P + '/STATUS_GATE_BIND.md', 'not literally true'), (P + '/STATUS_GATE_BIND.md', 'no longer literally true'),
                     (B + '/2026-11-30_coagent_QA-GATE-BIND_check_brief.md', "the seat's own Note"),
                     (R + '/gate_GATE_BIND_verdict.md', '| W-3 |'), (R + '/gate_GATE_BIND_R2_verdict.md', 'N-6.')):
    for n, t in lines(path, needle):
        print('%s:%d  %s' % (path.split('/')[-1], n, t))
print('control (one byte changed "not literally trve"): %d' % len(lines(P + '/STATUS_GATE_BIND.md', 'not literally trve')))
print('verdict header:', [t for _, t in lines(R + '/gate_GATE_BIND_verdict.md', 'Seat QA-GATE-BIND')][0][:120])


def git(*a):
    r = subprocess.run(['git', '-C', F, '--no-optional-locks'] + list(a), capture_output=True, text=True, timeout=110)
    assert r.returncode == 0, r.stderr
    return r.stdout


print('== W-8 records')
rep = D + '/p1p_review/live_demo_report.md'
add = git('log', '--format=%H %ad', '--date=iso', '--', rep).strip().split('\n')
print('live_demo_report.md commits:', [x[:10] + x[40:] for x in add])
text = git('show', '%s:%s' % (add[-1].split()[0], rep))
print('first committed version, line 1:', text.split('\n')[0][-60:])
for n, l in enumerate(text.split('\n'), 1):
    if 'requested by peer key' in l:
        print('first committed version, line %d: %s' % (n, l))
print('control ("requested by peer kez"): %d' % text.count('requested by peer kez'))
plan = D + '/13_next-round-plan-2026-11-20.md'
p = git('log', '--format=%H %ad', '--date=iso', '--', plan).strip().split('\n')
print('note 13 commits:', [x[:10] + x[40:] for x in p])
for n, l in enumerate(open(F + '/' + plan), 1):
    if n in (28, 34):
        print('note 13 line %d: %s' % (n, l[:260].rstrip()))
for row in ('| G44 |', '| G4X |'):
    g = git('log', '--format=%h %ad', '--date=iso', '-S' + row, '--', D + '/25_road-to-production-ready_DRAFT.md').strip()
    print('git log -S%r: %r' % (row, g))
for n, l in enumerate(open(F + '/' + D + '/25_road-to-production-ready_DRAFT.md'), 1):
    if l.startswith('| G44 |'):
        print('plan G44 row (line %d): %s' % (n, l[:300].rstrip()))
