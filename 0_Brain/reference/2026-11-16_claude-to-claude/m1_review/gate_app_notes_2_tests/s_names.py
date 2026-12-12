"""Cell (N). Needles come from argv and from the machine at run time and are never printed or written: a hit prints a count and a 12-hex hash."""
import hashlib, os, re, subprocess, sys, urllib.parse
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; H, N = '6c2db79743a91bd9483d8204f16cd0c192c45782', 'e87103bedca836c86cdde01270a19e0cfeabe861'
g = lambda *a: subprocess.run(['git', '-C', R, *a], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
COMMON = {'claude to claude', 'claude', 'research', 'websites', '_archive', 'archive', 'templates', 'tools', 'test', 'tests', 'docs', 'data', 'coagent'}
need = set(sys.argv[1:]); left = []
def folders(d, depth):
    for n in sorted(os.listdir(d)):
        if n.startswith('.') or not os.path.isdir(d + '/' + n): continue
        (left.append(n) if n.lower() in COMMON or len(n) < 4 else need.add(n))
        if depth:
            try: folders(d + '/' + n, depth - 1)
            except OSError: pass
C = '/Volumes/Laptop-DEV/!CODING'
for n in sorted(os.listdir(C)):
    p = C + '/' + n
    if n.startswith('.') or not os.path.isdir(p): continue
    (left.append(n) if n.lower() in COMMON else need.add(n))
    if n.lower() != 'claude to claude':
        for m in sorted(os.listdir(p)):
            if os.path.isdir(p + '/' + m) and not m.startswith('.'): (left.append(m) if m.lower() in COMMON or len(m) < 4 or re.match(r'\d_', m) else need.add(m))
forms = {}
for n in need:
    for v in {n, n.replace('\\', '\\\\').replace('/', '\\/'), urllib.parse.quote(n), urllib.parse.quote(n, safe=''), re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-'), re.sub(r'[^a-z0-9]+', '_', n.lower()).strip('_')}:
        if len(v) >= 3: forms[v.lower()] = n
def scan(text):
    low = text.lower(); hits = {}
    for v, n in forms.items():
        c = len(re.findall(r'(?<![a-z0-9])' + re.escape(v) + r'(?![a-z0-9])', low))
        if c: hits[hashlib.sha256(v.encode()).hexdigest()[:12]] = c
    return hits
SH = {'toolu': r'toolu_[A-Za-z0-9]+', 'uuid': r'\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b', 'hex32': r'(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])', 'hex64': r'(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])',
      'cred': r'AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}|xox[abp]-|-----BEGIN|(?i:password|secret|api[_-]?key|token)\s*[:=]\s*["\'][^"\']{6,}', 'mail': r'[\w.+-]+@[\w-]+\.\w+'}
add = []; inh = False
for l in g('diff', H, N).split('\n'):
    if l.startswith('diff --git'): inh = False
    elif l.startswith('@@'): inh = True
    elif inh and l.startswith('+'): add.append(l[1:])
msgs = g('log', '--format=%B', f'{H}..{N}')
print('needles', len(need), 'forms', len(forms), '| left out as common words or this project\'s own:', len(set(left)), '| added lines', len(add), '| message lines', len(msgs.split('\n')))
for w, t in (('added lines', '\n'.join(add)), ('messages', msgs)):
    print(w, 'needle hits (hash: count):', scan(t), '| shapes:', {k: len(re.findall(x, t)) for k, x in SH.items()})
print('mail addresses in messages that are the tool trailer:', len(re.findall(r'^Co-Authored-By: .*@', msgs, re.M)))
one = sorted(need, key=len)[-1]; T = '/private/tmp/qa2n/plant'
os.makedirs(T, exist_ok=True); open(T + '/t.bin', 'wb').write(('\n'.join(add[:20]) + '\nsee ' + one.upper() + ' there\n').encode().hex().encode()); open(T + '/b.bin', 'wb').write((b'\0\1\2\xff' + one.encode() + b'\0\3').hex().encode())
un = lambda f: bytes.fromhex(open(f, 'rb').read().decode()).decode('utf-8', 'replace')
print('controls fire: text', bool(scan(un(T + '/t.bin'))), 'binary', bool(scan(un(T + '/b.bin'))), 'shapes', all(re.search(SH[k], s) for k, s in (('toolu', 'toolu_' + '0aB'), ('uuid', '-'.join(('0' * 8, '1' * 4, '2' * 4, '3' * 4, '4' * 12))), ('hex32', 'a' * 32), ('hex64', 'b' * 64), ('cred', 'AKIA' + 'A' * 16))))
