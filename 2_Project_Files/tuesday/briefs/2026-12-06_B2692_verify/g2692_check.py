import hashlib, re, sys
KIT = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687B_SEAT-X293_oxpd2-documents-353-f18-design-system.md'
P = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/'
DATE = '2026-12-06'
kit = open(KIT, encoding='utf-8').read()
texts = {}
for m in re.finditer(r'```\n\[\[TEXT (\w+)\]\]\n(.*?)\n```', kit, re.S):
    texts[m.group(1)] = m.group(2)
frozen = {}
for m in re.finditer(r'^\| (\w+) \| (\d+) \| (\d+) \| `([0-9a-f]{64})` \|', kit, re.M):
    frozen[m.group(1)] = (int(m.group(2)), int(m.group(3)), m.group(4))
print('texts parsed', len(texts), sorted(texts))
for k, t in texts.items():
    c, l, h = frozen[k]
    ok = (len(t) == c and t.count('\n') + 1 == l and hashlib.sha256(t.encode()).hexdigest() == h)
    print(f'FROZEN {k}: chars {len(t)}/{c} sha {"=" if ok else "!="}; maxbyte {max(t.encode())}; WRITE-DATE x{t.count("<<WRITE-DATE>>")}')
T = {k: v.replace('<<WRITE-DATE>>', DATE) for k, v in texts.items()}

def lines(p):
    return open(p, 'rb').read().split(b'\n')

def cells(line):
    s = line.strip()
    assert s.startswith(b'|') and s.endswith(b'|')
    return [c.strip() for c in s[1:-1].split(b' | ')]

def cellcount(line):
    # count pipe-separated cells, ignoring escaped pipes and pipes inside backticks
    s = line.decode('utf-8')
    s2 = re.sub(r'`[^`]*`', '', s).replace('\\|', '')
    return s2.strip().strip('|').count('|') + 1

def check(name, pre, new, expect):
    a, b = lines(P + pre), lines(P + new)
    print(f'\n== {name}: lines {len(a)-1} -> {len(b)-1}; bytes {sum(map(len,a))+len(a)-1} -> {sum(map(len,b))+len(b)-1}')
    for (ln, kind, fn) in expect:
        exp = fn(a)
        got = b[ln - 1] if kind != 'append' else b'\n'.join(b[ln - 1:ln + 1])
        print(f'  {name}:{ln} {kind}: exact {got == exp}')
        if got != exp:
            print('   EXP', exp[:300]); print('   GOT', got[:300])
    # bytes outside hunks
    changed = set(ln for ln, _, _ in expect)
    return a, b

# 02
def f18(a):
    old = a[81]; c = old.split(b' | ')
    oldc5 = c[4]
    want = T['F18C5'].encode()
    assert want.endswith(b'"' + oldc5 + b'"'), 'F18 old cell not quoted'
    c[4] = want
    return b' | '.join(c)
def l613(a):
    old = a[612]
    want = T['L613'].encode()
    return want
def cl(key):
    return lambda a: b'\n' + T[key].encode()
a2, b2 = check('02', 'Design/02_architecture.pre-1206.md', 'Design/02_architecture.md',
      [(82, 'cell5', f18), (613, 'line', l613), (1458, 'append', cl('CL02'))])
# 613 earlier words quoted check
old613 = a2[612].decode()
q = re.search(r'the line read: "(.*)"$', T['L613']).group(1)
print('  613 quoted old words in old line:', q in old613, '| old line:', old613[:80], '...')
print('  613 old line remainder not quoted:', repr(old613.replace(q, '<Q>')))
# 03
anchor = b'need Kam\'s approval before phase 3 exits (OQ-6).'
def e31(a):
    old = a[246]
    assert old.count(anchor) == 1
    return old.replace(anchor, anchor + b' ' + T['E31A'].encode())
def w313(a):
    c = a[341].split(b' | ')
    c[2] = c[2] + T['W313T'].encode()
    return b' | '.join(c)
a3, b3 = check('03', 'Design/03_plan-of-attack-and-build.pre-1206.md', 'Design/03_plan-of-attack-and-build.md',
      [(247, 'insert', e31), (342, 'cell3', w313), (925, 'append', cl('CL03'))])
# matrix
def m118(a):
    c = a[117].split(b' | ')
    c[10] = c[10] + T['M118T'].encode()
    return b' | '.join(c)
def m258(a):
    old = a[257]
    assert old.endswith(b' |')
    return old[:-2] + T['M258T'].encode() + b' |'
am, bm = check('matrix', 'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.pre-1206.md', 'Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md',
      [(118, 'cell11', m118), (258, 'status', m258)])

# outside-hunk equality
def outside(a, b, repl, appended):
    bb = b[:len(b)]
    a_ = list(a); b_ = list(b)
    for ln in repl:
        a_[ln-1] = None; b_[ln-1] = None
    # appended: new lines inserted after len(a)-1 content lines
    return a_ , b_
for nm, a, b, repl, n_app in [('02', a2, b2, [82, 613], 2), ('03', a3, b3, [247, 342], 2), ('matrix', am, bm, [118, 258], 0)]:
    bb = b[:len(b) - 1 - n_app] + [b[-1]] if n_app else b
    same = len(a) == len(bb) and all((i + 1 in repl) or a[i] == bb[i] for i in range(len(a)))
    print(f'OUTSIDE {nm}: every other line byte-equal: {same}; trailing byte LF: {open(P + {"02":"Design/02_architecture.md","03":"Design/03_plan-of-attack-and-build.md","matrix":"Registers/SCREEN-REQUIREMENTS-MATRIX_feedback-v1.1.md"}[nm],"rb").read()[-1:] == b"\n"}')
    # added bytes above 126
    for ln in repl:
        old, new = a[ln-1], b[ln-1]
        hi_old = [x for x in old if x > 126]; hi_new = [x for x in new if x > 126]
        # added text = new minus old as a multiset check via the texts
        print(f'  {nm}:{ln} bytes>126 old {len(hi_old)} new {len(hi_new)} same-seq {hi_old == hi_new}')
    if n_app:
        app = b[len(b) - 1 - n_app:len(b) - 1]
        print(f'  {nm} appended lines bytes>126: {sum(1 for l in app for x in l if x > 126)}; first appended is blank: {app[0] == b""}')
# 03 247 non-ascii
old247, new247 = a3[246], b3[246]
idx_o = [(i, old247[i]) for i in range(len(old247)) if old247[i] > 127]
idx_n = [(i, new247[i]) for i in range(len(new247)) if new247[i] > 127]
print('03:247 non-ASCII old', idx_o, 'new', idx_n, 'context', old247[idx_o[0][0]-6:idx_o[-1][0]+4] if idx_o else None)
# added texts max byte
print('added texts max byte', max(max(v.encode()) for v in T.values()), 'min', min(min(v.encode()) for v in T.values()))
# cell counts
for nm, a, b, ln, want in [('02', a2, b2, 82, 7), ('03', a3, b3, 342, 7), ('matrix', am, bm, 118, 12), ('matrix', am, bm, 258, 9)]:
    print(f'CELLS {nm}:{ln} old {cellcount(a[ln-1])} new {cellcount(b[ln-1])} want {want}; split " | " old {len(a[ln-1].split(b" | "))} new {len(b[ln-1].split(b" | "))}')
# control: a row known to have a different count
print('CONTROL cells matrix:1..', [(i+1, cellcount(am[i])) for i in range(len(am)) if am[i].startswith(b'|')][:3])
# pipes inside added texts
print('pipes in added texts:', {k: v.count('|') for k, v in T.items()})
