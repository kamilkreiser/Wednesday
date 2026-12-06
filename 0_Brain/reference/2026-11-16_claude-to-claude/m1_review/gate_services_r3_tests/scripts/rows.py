# Row runner. python3 -I rows.py <testbin> <row> [<row> ...]   (row = test name; id derived)
import hashlib, json, os, stat, subprocess, sys, time
Q = '/private/tmp/qa-s3-95859e'
BIN = sys.argv[1]
IDS = {'n1_d8': 'd8', 'n1l': 'n1L', 'n1pl': 'n1pL', 'e2_e3': 'e2', 'r1_r3': 'r1', 'd3_child': None, 'r6_child': None, 'k': None, 'k_child': None, 's_read': None}
DECOYS = ['.claude/settings.json', '.claude.json', 'ccd/settings.json', 'Library/LaunchAgents/other.plist']
CHECKER_TOP = {'h', 'ws', 'j', 'jh', 'wsfile', 'my ws é', 'silent.log'}
MT = False
def walk(root, mt=False):
    global MT
    MT = mt
    out = {}
    if not os.path.lexists(root): return out
    for dp, dns, fns in os.walk(root, followlinks=False):
        for n in dns + fns:
            p = os.path.join(dp, n); st = os.lstat(p); rel = os.path.relpath(p, root)
            if stat.S_ISLNK(st.st_mode): row = ('link', os.readlink(p))
            elif stat.S_ISDIR(st.st_mode): row = ('dir', oct(st.st_mode & 0o7777))
            elif stat.S_ISREG(st.st_mode):
                row = ('file', st.st_size, oct(st.st_mode & 0o7777), hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16])
            elif stat.S_ISSOCK(st.st_mode): row = ('sock', oct(st.st_mode & 0o7777))
            else: row = ('other', oct(st.st_mode))
            if any(rel.endswith(d) for d in DECOYS) or MT: row = row + (st.st_mtime_ns,)
            out[rel] = row
    return out
def allowed(rid, rel, where):
    if where == 'out':
        return (rid == 'sf' and rel == 'c') or (rid == 'l2' and rel == 'la') or (rid == 'c5' and rel == 'r')
    parts = rel.split('/')
    if parts[0] not in ('h',) and not parts[0].startswith('ppp') and (parts[0] in CHECKER_TOP or parts[0].endswith('.err') or parts[0].endswith('.log')):
        return True   # the checker's own files beside the home
    if 'Library/Application Support/CoAgent' in rel and not rel.endswith('Library/Application Support/CoAgentX'):
        i = rel.index('Library/Application Support/CoAgent'); tail = rel[i + len('Library/Application Support/CoAgent'):]
        if tail == '' or tail.startswith('/'): return True
    if rel.endswith('Library/Application Support') or rel.endswith('/Library') or rel in ('h',) or parts[0].startswith('ppp') and len(parts) <= 3 and 'Application Support' not in rel[-1:]:
        pass
    if rid.startswith('l') and ('/Library/LaunchAgents/org.example.coagent-qa.plist' in '/' + rel or '/Applications' in '/' + rel): return True
    if rid == 'l2' and 'Library/LaunchAgents' in rel: return True
    if rid == 'l3' and '/.Trash' in '/' + rel: return True
    return False
def prep(rid, appsup=True):
    if rid == 'c13': appsup = False
    h = f'{Q}/s/{rid}/h'
    for d in ['', '/.claude', '/ccd', '/Library', '/Library/LaunchAgents'] + (['/Library/Application Support'] if appsup else []):
        os.makedirs(h + d, exist_ok=True); os.chmod(h + d, 0o700)
    for d, b in [('.claude/settings.json', b'{"decoy":1}\n'), ('.claude.json', b'{"decoy":2}\n'), ('ccd/settings.json', b'{"decoy":3}\n'),
                 ('Library/LaunchAgents/other.plist', b'<plist decoy/>\n')]:
        if not os.path.exists(f'{h}/{d}'):
            open(f'{h}/{d}', 'wb').write(b)
def diff(a, b):
    ch = []
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k): ch.append((k, a.get(k), b.get(k)))
    return ch
def rec_lines():
    try: return open(Q + '/sb/rec.jsonl').read().splitlines()
    except FileNotFoundError: return []
for test in sys.argv[2:]:
    rid = IDS.get(test, test)
    ids = [rid] if rid else []
    if test == 's_t11': ids = ['st1', 'st2', 'st3']
    if test == 's_folder': ids = ['sf1', 'sf2', 'sf3', 'sf4', 'sf5']
    if test == 'c_plant': pass
    env = {'PATH': '/usr/bin:/bin', 'TMPDIR': Q + '/tools/tmp'}
    plant = os.environ.get('QA_PLANT')
    if plant: env['QA_PLANT'] = plant; ids = ['c' + plant]
    for i in ids:
        prep(i, appsup=not i.startswith('sf'))
        if i == 'sf5': pass
    row_env = os.environ.get('QA_ROW')
    if row_env: env['QA_ROW'] = row_env; ids = [row_env]; prep(row_env)
    before = {i: walk(f'{Q}/s/{i}') for i in ids}; out0 = walk(Q + '/out'); n0 = len(rec_lines())
    t0 = time.time()
    if row_env:
        po = subprocess.Popen([BIN, '--exact', test, '--test-threads=1', '--nocapture'], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        outl = []; oid = f'{Q}/out/{row_env}'; ob = None
        for l in po.stdout:
            outl.append(l)
            if 'QA-PLANTED' in l and ob is None:
                ob = walk(oid, True); before = {i: walk(f'{Q}/s/{i}') for i in ids}
                print(f'  PLANTED: Q/out/{row_env} listing before the app ({len(ob)} entries):'); [print(f'    BEFORE {k} {v}') for k, v in sorted(ob.items())]
                po.stdin.write('g'); po.stdin.flush()
        err = po.stderr.read(); po.wait()
        class P: pass
        p = P(); p.returncode = po.returncode; p.stdout = ''.join(outl); p.stderr = err
        oa = walk(oid, True)
        och = diff(ob or {}, oa)
        print(f'  OUT/{row_env}: {len(ob or {})} -> {len(oa)} entries; CHANGES under Q/out/{row_env}: {len(och)}')
        for c in och: print(f'    OUTCHANGE {c}')
    else:
        p = subprocess.run([BIN, '--exact', test, '--test-threads=1', '--nocapture'], env=env, capture_output=True, text=True)
    dt = time.time() - t0
    print(f'=== {test} exit={p.returncode} seconds={dt:.1f}')
    for l in p.stdout.splitlines():
        if l.startswith(('ROW', 'QA-PLANTED', 'COVER', 'CHILD', 'test ', 'thread', 'assertion', '  left', ' right', 'test result')) or 'panicked' in l:
            print('  ' + l)
    if p.returncode != 0: print('  STDERR: ' + p.stderr[-3000:].replace('\n', '\n  STDERR: '))
    for i in ids:
        a = walk(f'{Q}/s/{i}'); bad = [c for c in diff(before[i], a) if not allowed(i, c[0], 'home')]
        print(f'  LISTING {i}: {len(before[i])} -> {len(a)} entries; outside-allowed changes: {len(bad)}')
        for c in bad: print(f'    OUTSIDE {c}')
    o = walk(Q + '/out'); bo = [c for c in diff(out0, o) if not (row_env and c[0].split('/')[0] == row_env) and not allowed(ids[0][:2] if ids and ids[0].startswith('sf') else (ids[0] if ids else ''), c[0], 'out')]
    print(f'  Q/out: changes outside allowed: {len(bo)}', *[f'\n    OUT {c}' for c in bo])
    new = rec_lines()[n0:]
    starts = {}
    for l in new:
        r = json.loads(l); prog = os.path.basename(bytes.fromhex(r['argv'][0]).decode())
        starts[prog] = starts.get(prog, 0) + 1
    print(f'  WRAPPER starts in row: {starts}; record lines {n0}..{n0 + len(new)}')
    for i in ids:
        g = subprocess.run(['/usr/bin/pgrep', '-fl', f'qa-s3-95859e/s/{i}/'], capture_output=True, text=True).stdout.strip()
        print(f'  PGREP {i}: {g or "(none)"}')
    sys.stdout.flush()
