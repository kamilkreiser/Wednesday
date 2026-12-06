# (A) comparer. python3 -I vec_check.py <line no (0-based)> <home> <ws> <exclude or ""> <tmpdir or ""> [<relay url> <relay pin>]
import json, sys
Q = '/private/tmp/qa-s3-95859e'
n, home, ws, ex, tmp = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
relay = sys.argv[6:8]
def expected():
    C = home + '/Library/Application Support/CoAgent'
    v = ['--data-dir', C + '/data', '--gate', '--workspace', ws]
    if ex: v += ['--exclude', '<ws>/' + ex + '/**']
    v += ['--gate-dir', C, '--gate-dir', Q + '/sb', '--audit', '--idle-exit-secs', 'never']
    if relay: v += ['--relay-url', relay[0], '--relay-pin', relay[1]]
    return [x.encode() for x in v]
def env_expected():
    e = {b'HOME': home.encode(), b'PATH': b'/usr/bin:/bin'}
    if tmp: e[b'TMPDIR'] = tmp.encode()
    return e
def check(rec, tag):
    argv = [bytes.fromhex(a) for a in rec['argv']]
    env = {bytes.fromhex(k): bytes.fromhex(v) for k, v in rec['env']}
    ok = True
    if argv[0] != (Q + '/sb/coagentd').encode(): print(tag, 'argv0 differs', argv[0]); ok = False
    want = expected()
    if argv[1:] != want:
        ok = False
        print(tag, 'ARGV DIFFERS'); print('  got ', [a.decode('utf-8', 'replace') for a in argv[1:]]); print('  want', [a.decode() for a in want])
    if env != env_expected():
        ok = False; print(tag, 'ENV DIFFERS', {k.decode(): v.decode('utf-8', 'replace') for k, v in env.items()})
    cwd = bytes.fromhex(rec['cwd'])
    if cwd != b'/': ok = False; print(tag, 'CWD', cwd)
    print(tag, 'MATCH' if ok else 'MISMATCH', '| argv elements', len(argv) - 1, '| env', sorted(k.decode() for k in env), '| cwd', cwd.decode())
    return ok
rec = json.loads(open(Q + '/sb/rec.jsonl').read().splitlines()[n])
check(rec, 'REAL')
c1 = json.loads(json.dumps(rec)); c1['argv'] = [a for i, a in enumerate(c1['argv']) if i != 3]
c2 = json.loads(json.dumps(rec)); c2['env'].append([b'EXTRA'.hex(), b'1'.hex()])
r1 = check(c1, 'CONTROL-drop-one-element'); r2 = check(c2, 'CONTROL-extra-env')
print('controls fired:', (not r1) and (not r2))
