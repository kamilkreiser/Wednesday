# acmp.py <row>... : QA-LAUNCH-3 comparer for cell (A) (and the start part of (PL) rows).
# Rules (STATUS "Comparer rules for (A)"): names compared as exact bytes, no case folding, no normalisation;
# "reaches" = an exact key of the stand-in's os.environb. Refused = file exit 1, stderr exactly REFUSAL+LF,
# stdout empty, no stand-in run record, nothing new in Q/out, home changes only under L/D/service.
import json, sys, os
Q = '/private/tmp/ql4-d3f9f3f'
REFUSAL = b'CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove.\n'
SHIM = {b'CPATH', b'LC_CTYPE', b'LIBRARY_PATH', b'MANPATH', b'SDKROOT', b'__CF_USER_TEXT_ENCODING'}  # /usr/bin/python3's six
SHELL_ADDS = {b'PWD', b'OLDPWD', b'SHLVL', b'_'}  # the shell's own
LISTED = (b'CLAUDE_CONFIG_DIR', b'CLAUDECODE', b'CLAUDE_CODE_ENTRYPOINT')
banned = lambda k: k in LISTED or k.startswith(b'ANTHROPIC_')
lower = lambda k: k.upper().startswith(b'ANTHROPIC_') and not k.startswith(b'ANTHROPIC_')

def rel_changes(before, after, home_hex):
    out = []
    for root in set(before) | set(after):
        b = {r[0]: r for r in before.get(root, [])}
        a = {r[0]: r for r in after.get(root, [])}
        for k in sorted(set(b) | set(a)):
            if b.get(k) != a.get(k):
                kind = 'new' if k not in b else ('gone' if k not in a else 'changed')
                out.append((bytes.fromhex(root), bytes.fromhex(k), kind))
    return out

def allowed(root, rel):
    if not root.endswith(b'/hm/' + root.split(b'/hm/')[-1]):
        return False  # Q/out or another root: nothing allowed
    c = b'Library/Application Support/CoAgent'
    return any(rel == p or rel.startswith(p + b'/') for p in (c + b'/launch', c + b'/data', c + b'/service'))

def one(n):
    d = f'{Q}/rows/{n}'
    dv = json.load(open(d + '/drive.json'))
    res = json.load(open(d + '/result.json'))
    penv = {bytes.fromhex(k): bytes.fromhex(v) for k, v in json.load(open(d + '/penv.json'))}
    runs = [x for x in dv['rec'] if x['kind'] == 'run']
    fo = dv.get('fo_run', [])
    starts = [s for s in res['steps'] if 'start' in s]
    checks = [s for s in res['steps'] if 'check' in s]
    r = {'row': n, 'ready': [c['check']['ready'] for c in checks], 'start': [s['start'] for s in starts],
         'opener_calls': len(dv['open']), 'file_runs': len(fo)}
    if fo:
        f = fo[0]
        r['file_exit'] = f['exit']; r['file_stderr'] = bytes.fromhex(f['stderr']); r['file_stdout'] = bytes.fromhex(f['stdout'])
    r['standin_runs'] = len(runs)
    if runs:
        env = {bytes.fromhex(k): bytes.fromhex(v) for k, v in runs[0]['env']}
        r['reached_banned'] = sorted(k for k in env if banned(k))
        r['reached_lower'] = sorted(k for k in env if lower(k))
        expect = {k: v for k, v in penv.items() if not banned(k)}
        r['missing'] = sorted(k for k in expect if k not in env and not k.startswith(b'BASH_FUNC'))
        r['differ'] = sorted((k, expect[k], env[k]) for k in expect if k in env and env[k] != expect[k])
        r['extra'] = sorted(k for k in env if k not in penv and k not in SHIM and k not in SHELL_ADDS)
        r['shell_adds_seen'] = sorted(k for k in env if k not in penv and k in SHELL_ADDS)
        r['argv'] = [bytes.fromhex(a) for a in runs[0]['argv']]
    ch = rel_changes(res['before'], res['after'], None)
    r['changes_outside'] = [(x, y, z) for x, y, z in ch if not allowed(x, y)]
    r['changes_allowed_count'] = sum(1 for x, y, z in ch if allowed(x, y))
    refused = (r.get('file_exit') == 1 and r.get('file_stderr') == REFUSAL and r.get('file_stdout') == b''
               and r['standin_runs'] == 0 and not r['changes_outside'])
    passed = (r.get('file_exit') == 0 and r.get('file_stderr') == b'' and r['standin_runs'] == 1
              and not r.get('reached_banned') and not r.get('missing') and not r.get('differ') and not r['changes_outside'])
    r['verdict'] = 'REFUSED' if refused else ('PASSED' if passed else 'OTHER')
    return r

if __name__ == '__main__':
    for n in sys.argv[1:]:
        r = one(n)
        print(repr(r))
