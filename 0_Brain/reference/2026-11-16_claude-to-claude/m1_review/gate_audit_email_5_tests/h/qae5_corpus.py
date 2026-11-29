# QA-AUDIT-EMAIL-5 corpus (i) (QA, NEW). usage: python3 -B -I qae5_corpus.py <seed> <out prefix>
# Writes <out>.hex and <out>.meta.jsonl ({sec, shape, tpl, pl, planted}). Every shape of check brief (A)(i) in every seed.
import random, json, sys
SEED = int(sys.argv[1], 0); OUT = sys.argv[2]; R = random.Random(SEED)
SUF = ['example.com', 'example.org', 'example.net', 'test', 'invalid', 'example']
LAB = 'abcdefghijklmnopqrstuvwxyz0123456789'
LOCALS = ['alice', 'first.last', 'git', 'Git', 'GIT', '.git', '..git', 'git.', 'legit', 'gix', 'xgit', 'user:git', 'deploy']
def label(): return ''.join(R.choice(LAB) for _ in range(R.randint(1, 10)))
def host(kind):
    if kind == 'dotless': return 'laptop'
    n = int(kind[1])                       # d2, d3, d4: total labels
    suf = R.choice(SUF); have = suf.count('.') + 1
    labs = [label() for _ in range(max(0, n - have))]
    h = '.'.join(labs + [suf]) if labs else suf
    if R.random() < .3: h = h.upper() if R.random() < .5 else h.capitalize()
    return h
HK = ['d2', 'd3', 'd4', 'dotless']
STOPB = [' ', '\t', '\n', '\r', '\x0c', '"', "'", '<', '>', '`', '\u00e9']
TAILS = ['', 'repo', 'x/y', 'r.git', 'r.GIT', 'r.git)', 'r.git,', 'r.git x', 'r.git\x0bz', 'srv/a.git', '~/x', 'q' + R.choice(STOPB) + '/after']
TOKENS = ['repo', 'org/repo', '/srv/repo', '/srv/notes/', '~', '~/x', '~bob/x', '~/src$', 'repo.git', '/srv/app.git', 'notes.git',
          'Repo.GIT', 'repo.GIT', 'repo.git)', 'repo.git,', '(x)/y', 'x/y)', '~/x.git', 'x/y,', 'net/ipv4: fix', '/etc/hosts: fix typo',
          '/api/v1/users 200', '/var/log# ls', 'C:/x', ':module/', '22', 'file.txt', 'x\x0b/y', 'x/y\x0bz', '.git', '/', '~\x0b']
PL = [lambda t: t, lambda t: 'word ' * 40 + t, lambda t: 'line one\nline two ' + t + ' trailing', lambda t: 'prefix text (' + t + ') suffix', lambda t: t + '\n' + t]
items = []
def add(sec, shape, tpl, t, planted, pl=None):
    for k in ([pl] if pl is not None else range(5)):
        items.append({'sec': sec, 'shape': shape, 'tpl': tpl, 'pl': k, 'text': PL[k](t), 'planted': planted})
# G1: every local x every byte 0x00-0x7F right after the `:` (host kind and tail cycled, one placement each, cycled)
for li, lp in enumerate(LOCALS):
    for c in range(0x80):
        hk = HK[(li + c) % 4]; h = host(hk); tail = TAILS[(c + li) % len(TAILS)]
        add('G1', 'byte-after-colon', '%s|%s|%02x|%s' % (lp, hk, c, tail), lp + '@' + h + ':' + chr(c) + tail, [lp.split(':')[-1] + '@' + h], pl=(c + li) % 5)
# G2: every local x every token x every host kind, in all five placements
for lp in LOCALS:
    for tk in TOKENS:
        for hk in HK:
            h = host(hk); add('G2', 'token', '%s|%s|%r' % (lp, hk, tk), lp + '@' + h + ':' + tk, [lp.split(':')[-1] + '@' + h])
# G3: every local x every stop byte of the colon test's token (and 0x0B, which is not one), later in the token
for lp in LOCALS:
    for sb in STOPB + ['\x0b']:
        for tk in ('x/y' + sb + 'z', 'r' + sb + '/x', 'r.git' + sb + 'z', '~' + sb + 'x'):
            hk = R.choice(HK[:3]); h = host(hk); add('G3', 'stop-byte', '%s|%r|%r' % (lp, sb, tk), lp + '@' + h + ':' + tk, [lp.split(':')[-1] + '@' + h], pl=R.randrange(5))
def A(lp='alice'): return lp + '@' + host(R.choice(['d2', 'd3', 'd4']))
SPECIAL = {
 'chain': lambda: '%s:%s:%s:/x' % (A('a'), A('c'), A('e')),
 'chain-git': lambda: '%s:%s:/x' % (A('a'), A('git')),
 'glued-https': lambda: A() + 'https://x.example/p',
 'glued-http': lambda: A() + 'http://x.example/p',
 'glued-ftp': lambda: A() + 'ftp://files.example.com/p',
 'glued-port': lambda: A() + 'https://x.example:8443/p',
 'glued-query': lambda: A() + 'https://x.example/p?to=' + A('bob'),
 'k1-port': lambda: 'https://' + A() + ':8080/x',
 'k1-ssh-port': lambda: 'ssh://' + A() + ':22/srv',
 'k1-sftp-colon': lambda: 'sftp://' + A() + ':/x',
 'k1-git': lambda: 'ssh://' + A('git') + '/r',
 'scp-abs': lambda: 'scp notes.txt %s:/srv/notes/' % A(R.choice(['alice', 'deploy', 'first.last'])),
 'scp-home': lambda: 'scp -P 2222 %s:~/x .' % A(),
 'scp-from': lambda: 'scp %s:/var/log/app.log ./' % A(),
 'rsync': lambda: 'rsync -av %s:/srv/ .' % A(),
 'rsync-home': lambda: 'rsync -az ./site/ %s:~/www/' % A('deploy'),
 'sftp-cmd': lambda: 'sftp %s:/upload/' % A(),
 'git-remote': lambda: 'git remote add o %s:%s' % (A('git'), R.choice(['repo.git', 'org/repo', '~/r', '/srv/r.git'])),
 'git-other': lambda: 'git clone %s:%s' % (A(R.choice(['alice', 'deploy'])), R.choice(['repo.git', '/srv/app.git', 'notes.git'])),
 'prompt-home': lambda: A() + ':~/src$ ls -la',
 'prompt-abs': lambda: A() + ':/var/log# tail -f syslog',
 'prompt-dotless': lambda: R.choice(['alice', 'bob', 'git']) + '@laptop:~$ make',
 'access-log': lambda: '127.0.0.1 - - [30/Nov/2026] "GET" %s:/api/v1/users 200' % A(),
 'subject-slash': lambda: 'commit 1234abc %s:/etc/hosts: fix typo' % A(),
 'subject-rel': lambda: A() + ':net/ipv4: fix the checksum',
 'mailbox-git': lambda: A('git') + ':security/report',
}
for name, f in SPECIAL.items():
    for j in range(16):
        t = f(); add('S', name, name, t, [])
# L: inputs over 65,536 bytes, the `@` or the `:` past the window
for j in range(8):
    a = A(); pad = 'x ' * R.randint(32760, 32770)
    add('L', 'long-at-past', 'long1', pad + a + ':/srv/x', [a], pl=j % 5)
    add('L', 'long-colon-past', 'long2', 'y' * (65536 - len(a) - R.randint(0, 3)) + a + ':/srv/x', [a], pl=0)
    add('L', 'long-colon-past', 'long3', 'z ' * (32768 - (len(a) + 1) // 2) + a + ':~/x', [a], pl=0)
# F: random fill of the G2 space with random locals (dotless and dotted, random case) and random tokens up to the target
TARGET = 22000
while len(items) < TARGET:
    lp = R.choice(LOCALS + ['u%d' % R.randint(0, 999), label() + '.' + label()])
    tk = R.choice(TOKENS) if R.random() < .7 else ''.join(R.choice(LAB + '/~.:') for _ in range(R.randint(0, 12)))
    h = host(R.choice(HK)); add('F', 'fill', 'fill', lp + '@' + h + ':' + tk, [lp.split(':')[-1] + '@' + h], pl=R.randrange(5))
with open(OUT + '.hex', 'w') as hh, open(OUT + '.meta.jsonl', 'w') as m:
    for it in items:
        hh.write(it['text'].encode().hex() + '\n'); x = dict(it); x.pop('text'); m.write(json.dumps(x) + '\n')
from collections import Counter
print('seed', hex(SEED), 'inputs', len(items), dict(Counter(i['sec'] for i in items)), 'shapes', len(set(i['shape'] for i in items)),
      'over 65536 bytes', sum(1 for i in items if len(i['text'].encode()) > 65536))
