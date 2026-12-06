"""QA-APP-FIX cell (A) comparer (python3 -I). usage: compare.py <x-dir> [<snapshot>] [--mut-window-drop-restart|--mut-watch-byte|--mut-window-drop-notice]
Rule (written in STATUS before any run): the concatenated translations of the window's rows equal the
watcher's printed lines from its 6th line to the end (minus one final STOPPED_TEXT only if present
because the daemon stopped first); watcher lines 1-5 are NOTICE, HEADER, MARK_NOTE, CUT_NOTE,
CUT_SCOPE_NOTE; every window tick's top is [NOTICE, HEADER]; a VOID row voids the run."""
import json, sys
NOTICE = "Only you see this. Nothing here is sent to the other side."
HEADER = "CoAgent mode: APPROVE. One entry per call the gate decided. Times: UTC."
MARK_NOTE = "A row starting with four spaces and \"| \" continues the entry above."
CUT_NOTE = "A tool or mode is whole only if \" |\" follows it; \" >>\" marks a cut."
CUT_SCOPE_NOTE = "Only a tool or mode is cut; any other \" >>\" is part of the text."
STOPPED = "coagentd watch: the daemon stopped; nothing more will be shown"
RESTART = "coagentd watch: the daemon restarted; the lines before it are gone"
X = sys.argv[1]; snap = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 'end'
muts = [a for a in sys.argv[2:] if a.startswith('--')]
summ = json.load(open(f'{X}/summary.json'))
lim = summ['snapshots'][snap]
recs = [json.loads(l) for l in open(f'{X}/window.jsonl')]
rows = [r for r in recs if r['type'] == 'row'][:lim['window_rows']]
ticks = [r for r in recs if r['type'] == 'tick']
watch = open(f'{X}/watch.out', encoding='utf-8').read().split('\n')
if watch and watch[-1] == '': watch.pop()
watch = watch[:lim['watch_lines']]
if '--mut-window-drop-restart' in muts:
    i = next(i for i, r in enumerate(rows) if r['row'] == RESTART); rows = rows[:i] + rows[i+1:]
if '--mut-window-drop-notice' in muts:
    i = next(i for i, r in enumerate(rows) if r['row'] == NOTICE); rows = rows[:i] + rows[i+1:]
if '--mut-watch-byte' in muts:
    i = next(i for i, l in enumerate(watch) if l.startswith('#')); watch[i] = watch[i][:-1] + chr(ord(watch[i][-1]) ^ 1)
res = {'x': X, 'snapshot': snap, 'mutation': muts, 'window_rows': len(rows), 'watch_lines': len(watch)}
void = [r for r in rows if r.get('void')]
errs = []
if void: errs.append(f'VOID: {len(void)} rows without exactly one source line')
if watch[:5] != [NOTICE, HEADER, MARK_NOTE, CUT_NOTE, CUT_SCOPE_NOTE]: errs.append(f'watch first five lines differ: {watch[:5]}')
bad_top = [t['tick'] for t in ticks if t['top'] != [NOTICE, HEADER]]
if bad_top: errs.append(f'window top differs at ticks {bad_top[:5]}')
body = watch[5:]
if body and body[-1] == STOPPED: body = body[:-1]; res['stopped_line_removed'] = True
tr = [x for r in rows for x in r['tr']]
res['translated_lines'] = len(tr); res['watch_body_lines'] = len(body)
if tr != body:
    k = next((i for i in range(min(len(tr), len(body))) if tr[i] != body[i]), min(len(tr), len(body)))
    errs.append(f'DIFFERENCE at line {k}: window {tr[k] if k < len(tr) else "<end>"!r} vs watcher {body[k] if k < len(body) else "<end>"!r}')
res['equal'] = not errs; res['errors'] = errs
# shape facts on the window's rows
seq = [('R' if r['row'] == RESTART else 'N' if r['row'] == NOTICE else 'D' if r['row'].endswith('older lines dropped') else int(r['row'].split(' ')[0][1:])) for r in rows]
res['window_shape'] = compress = []
for s in seq:
    if compress and isinstance(s, int) and isinstance(compress[-1], list) and compress[-1][1] == s - 1: compress[-1][1] = s
    elif isinstance(s, int): compress.append([s, s])
    else: compress.append(s)
res['notice_positions_by_entry_count'] = []
c = 0
for s in seq:
    if s == 'N': res['notice_positions_by_entry_count'].append(c)
    elif isinstance(s, int): c += 1
res['entries'] = c
print(json.dumps(res))
