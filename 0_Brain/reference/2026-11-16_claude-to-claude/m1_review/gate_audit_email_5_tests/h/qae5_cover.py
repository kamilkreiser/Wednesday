# coverage proof of corpus (i): every shape of check brief (A)(i) present, per seed. usage: qae5_cover.py <prefix>...
import sys, json
for pre in sys.argv[1:]:
    T = [bytes.fromhex(l.strip()).decode() for l in open(pre + '.hex')]; M = [json.loads(l) for l in open(pre + '.meta.jsonl')]
    miss = []
    def need(name, cond):
        n = sum(1 for t, m in zip(T, M) if cond(t, m))
        if n == 0: miss.append(name)
        return n
    LOC = ['alice', 'first.last', 'git', 'Git', 'GIT', '.git', '..git', 'git.', 'legit', 'gix', 'xgit', 'user:git', 'deploy']
    for lp in LOC: need('local ' + lp, lambda t, m, lp=lp: m['sec'] in ('G1', 'G2', 'G3') and m['tpl'].split('|')[0] == lp)
    for hk in ('d2', 'd3', 'd4', 'dotless'): need('host ' + hk, lambda t, m, hk=hk: m['sec'] in ('G1', 'G2') and m['tpl'].split('|')[1] == hk)
    need('host dotless laptop', lambda t, m: '@laptop:' in t)
    for c in range(0x80): need('byte %02x after colon' % c, lambda t, m, c=c: m['sec'] == 'G1' and m['tpl'].split('|')[2] == '%02x' % c)
    feats = {'token with /': lambda t: ':x/y' in t or ':org/repo' in t, 'token without /': lambda t: ':repo' in t and ':repo/' not in t,
             'leading ~': lambda t: ':~' in t, '.git end': lambda t: '.git' in t, '.GIT': lambda t: '.GIT' in t,
             ') after .git': lambda t: '.git)' in t, ', after .git': lambda t: '.git,' in t, '0x0B': lambda t: '\x0b' in t}
    for k, f in feats.items(): need('token ' + k, lambda t, m, f=f: f(t))
    for sb in [' ', '\t', '\n', '\r', '\x0c', '"', "'", '<', '>', '`', 'é']: need('stop byte %r later' % sb, lambda t, m, sb=sb: m['sec'] == 'G3' and repr(sb) in m['tpl'])
    for k in range(5): need('placement %d' % k, lambda t, m, k=k: m['pl'] == k)
    for s in ['chain', 'glued-https', 'glued-http', 'glued-ftp', 'glued-port', 'glued-query', 'k1-port', 'k1-ssh-port', 'k1-sftp-colon', 'scp-abs',
              'scp-home', 'rsync', 'sftp-cmd', 'prompt-home', 'prompt-abs', 'prompt-dotless', 'access-log', 'subject-slash']:
        need('special ' + s, lambda t, m, s=s: m['shape'] == s)
    need('long, @ past window', lambda t, m: m['shape'] == 'long-at-past' and t.find('@') > 65536)
    need('long, : past window', lambda t, m: m['shape'] == 'long-colon-past' and t.find('@') < 65536 <= t.find(':/') + (0 if ':/' in t else 10**9) or (m['shape'] == 'long-colon-past' and t.find('@') < 65536 <= t.rfind(':')))
    print(pre.split('/')[-1], 'inputs', len(T), 'shapes checked', 13 + 5 + 128 + len(feats) + 11 + 5 + 18 + 2, 'MISSING:', miss or 'none')
