# (j) sentences of the lane's added text holding a claim word. Usage: python3 -B qa4_sent.py
import subprocess, re
G = '/private/tmp/claude-501/qae4/gho'
KW = ['is masked', 'masked', 'is kept', 'kept', 'still kept', 'still readable', 'stay readable', 'hides', 'never', 'every', 'only',
      'none', 'whole', 'unchanged', 'as before', 'refused', 'fall from', 'remain']
d = subprocess.run(['git', '-C', G, 'diff', '-U0', '6274318', '19e950f'], capture_output=True, text=True).stdout
blocks = []; f = None; cur = []; start = None
for l in d.split('\n'):
    if l.startswith('+++ '):
        if cur: blocks.append((cf, start, cur))
        cur = []; f = l[6:]; continue
    m = re.match(r'@@ -\S+ \+(\d+)', l)
    if m:
        if cur: blocks.append((cf, start, cur))
        start = int(m.group(1)); cur = []; cf = f; continue
    if l.startswith('+'): cur.append(l[1:])
if cur: blocks.append((cf, start, cur))
msg = subprocess.run(['git', '-C', G, 'show', '-s', '--format=%B', '19e950f'], capture_output=True, text=True).stdout
blocks.append(('COMMIT', 1, msg.split('\n')))
n = 0
for f, st, lines in blocks:
    if f and (f.endswith('ae4_email.rs')):
        # header and test comments only
        lines = [x if x.lstrip().startswith(('//', '///')) else '' for x in lines]
    if f and f.endswith('.rs') and not f.endswith('ae4_email.rs'):
        lines = [x if x.lstrip().startswith(('//', '///')) else '' for x in lines]
    if f and f.endswith(('build.rs', 'Cargo.toml', '.sh')): continue
    text = ' '.join(re.sub(r'^\s*(///?!?|//!|\|)?\s*', '', x) for x in lines)
    for s in re.split(r'(?<=[.;:])\s+(?=[A-Z(`])', text):
        if any(k in s.lower() for k in KW):
            n += 1; print(f'{n:3} {f}:{st} | {s.strip()[:400]}')
print('sentences', n)
