# AUDIT-EMAIL-4 corpus (f): the seat's own generated corpus for item C's differential (scratch, never committed).
# Usage: python3 -I -B ae4_corpus.py <seed> <out prefix>
# Writes <out>.hex (one hex UTF-8 input per line) and <out>.meta.jsonl ({sec, tpl, planted:[addresses]}).
# J: every join byte 0x00-0x7F, the JSON escapes \n \t \r \u0026, %0A, the empty join and the 18 format characters,
#    each after a DOTTED host (https://x.example.com, with and without :8443) and after a DOTLESS host
#    (http://localhost, http://intranet, with and without :3000), each with a dotless AND a dotted local part,
#    in four placements (plain, JSON string, key=value log line, CSV row).
# P: user names and passwords holding `.`, `\`, `^` and each control byte 0x00-0x1F, 0x7F, first / middle / last
#    before the `@`, dotted and dotless hosts, with and without a path.
# A: item A's forms (scheme bytes, `://` at offset 0, unopened tokens then a link, git in every case, .git@, ..git@).
# K: the forms the doc comment names (still kept, newly hidden, colon forms), H: hostile mixes, E: inputs > 64 KiB.
import random, json, sys
SEED = int(sys.argv[1], 0); OUT = sys.argv[2]; R = random.Random(SEED)
LOC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_%+-'   # no dot: dotless local parts
SUF = ['example.com', 'example.org', 'example.net', 'test', 'invalid', 'example']
FMT = [0xAD, 0x180E, 0xFEFF] + list(range(0x200B, 0x2010)) + list(range(0x202A, 0x202F)) + list(range(0x2060, 0x2065))
assert len(FMT) == 18
items = []


def add(sec, tpl, text, planted):
    items.append({'sec': sec, 'tpl': tpl, 'text': text, 'planted': planted})


def local_dotless():
    k = R.random()
    if k < .5:
        return ''.join(R.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(R.randint(1, 12)))
    s = ''.join(R.choice(LOC) for _ in range(R.randint(1, 20)))
    return s


def local_dotted():
    k = R.random()
    if k < .5:
        return R.choice(['first.last', 'a.b', 'j.doe', 'x.y.z'])
    a = ''.join(R.choice('abcdefghij') for _ in range(R.randint(1, 8)))
    return a + '.' + ''.join(R.choice('klmnopqrst') for _ in range(R.randint(1, 8)))


def domain():
    suf = R.choice(SUF)
    have = suf.count('.') + 1
    labs = [''.join(R.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(R.randint(1, 8)))
            for _ in range(R.randint(max(0, 2 - have), 2))]
    return '.'.join(labs + [suf])


def addr(dotted):
    return (local_dotted() if dotted else local_dotless()) + '@' + domain()


HOSTS = ['https://x.example.com', 'https://x.example.com:8443', 'http://localhost', 'http://localhost:3000',
         'http://intranet', 'http://intranet:3000']
JOINS = [('0x%02X' % c, chr(c)) for c in range(0x80)] + [('json\\n', '\\n'), ('json\\t', '\\t'), ('json\\r', '\\r'),
         ('json\\u0026', '\\u0026'), ('%0A', '%0A'), ('empty', '')] + [('U+%04X' % c, chr(c)) for c in FMT]
PLACE = [('plain', '{x}'), ('json', '{{"msg":"see {x}"}}'), ('kv', 'ts=1 url={x} status=200'), ('csv', '2026-01-01,{x},ok')]
for host in HOSTS:
    for jn, j in JOINS:
        for dotted in (False, True):
            for pn, pf in PLACE:
                for _ in range(2):
                    a = addr(dotted)
                    add('J', f'j-{pn}-{host.split("//")[1].split(":")[0]}{":port" if ":" in host.split("//")[1] else ""}-{jn}-{"dotted" if dotted else "dotless"}',
                        pf.format(x=host + j + a), [a])

PB = [('dot', '.'), ('bslash', '\\'), ('caret', '^')] + [('0x%02X' % c, chr(c)) for c in list(range(0x20)) + [0x7F]]
for bn, c in PB:
    for pos in ('first', 'middle', 'last'):
        for who in ('user', 'password'):
            for host in ('host.example.com', 'git.example.com', 'localhost', 'intranet'):
                for tail in ('/r', ''):
                    for _ in range(2):
                        w = ''.join(R.choice('abcdefgh') for _ in range(R.randint(2, 6)))
                        word = {'first': c + w, 'middle': w[:1] + c + w[1:], 'last': w + c}[pos]
                        ui = word if who == 'user' else 'bob:' + word
                        planted = [ui.split(':')[-1] + '@' + host] if '.' in host else []
                        add('P', f'p-{who}-{bn}-{pos}', 'https://' + ui + '@' + host + tail, planted)

for b in range(0x21, 0x7F):
    for _ in range(8):
        a = addr(R.random() < .5)
        add('A', 'a-scheme-byte-%02X' % b, 'go' + chr(b) + '://' + a, [a])
for _ in range(80):
    a = addr(R.random() < .5); add('A', 'a-offset0', '://' + a, [a])
    a = addr(R.random() < .5); add('A', 'a-offset0-path', '://' + a + '/r', [a])
    a = addr(R.random() < .5); add('A', 'a-see-noscheme', 'see ://' + a, [a])
    a = 'bob@' + domain(); add('A', 'a-unopened-then-link', 'x=://a,https://' + a + '/r', [a])
    a = 'bob@' + domain(); add('A', 'a-unopened-then-link-see', 'see x=://a,https://' + a + '/r', [a])
    a = 'bob@' + domain(); add('A', 'a-unopened-eq-chain', 'k=://z=://q,https://' + a, [a])
    for g in ('GIT', 'Git', 'gIt', 'git', '.git', '..git', 'xgit', 'gitx'):
        a = g.lstrip('.') + '@' + domain()
        add('A', 'a-git-' + g, g + '@' + a.split('@')[1] + ':x/y', [a])
    a = addr(R.random() < .5); add('A', 'a-git-mailbox', 'git@' + a.split('@')[1] + ':security/report', ['git@' + a.split('@')[1]])

K = ['http://localhost=alice@example.org', 'http://intranet\u200balice@example.org', 'http://localhost:3000=alice@example.org',
     'http://localhost=first.last@example.org', 'https://first.last@git.example.com/r', 'https://bob:pass.word@host.example.com/r',
     'https://bob:p^ss1@host.example.com/r', 'smb://CORP\\alice@files.example.com/share',
     'https://alice%40example.org@git.example.com/repo.git', 'https://alice@example.org', 'ssh://git@host.example.com/r',
     'x://alice@example.org', 'alice@host.example.com:~/src$', 'a@b.example:/etc/hosts: fix typo',
     'user@host.example.com:/tmp/x', 'user@host.example.com:~/x', 'https://bob:p,w@host.example.com/r',
     'https://bob:pw,@host.example.com/r', 'https://bob:p,w!@host.example.com/r', 'https://bob:p,.@host.example.com/r']
for k in K:
    for pn, pf in PLACE:
        add('K', 'k-' + pn, pf.format(x=k), [])

FR = ['https://x.example.com', 'http://localhost', 'http://intranet:3000', '://', 'x://', '=://', '\\n', '\\', '^', '\x00',
      '\x01', '\x7f', '.', '=', '~', '+', ',', ':8443', '@', 'bob:p.w@', 'first.last', '\u200b', ' ', '/', 'git@', ':/x', ':~']
for i in range(4000):
    parts = []
    planted = []
    for _ in range(R.randint(2, 7)):
        if R.random() < .35:
            a = addr(R.random() < .5); parts.append(a); planted.append(a)
        else:
            parts.append(R.choice(FR))
    add('H', 'h-mix', ''.join(parts), planted)

for i in range(30):
    n = R.randint(65000, 70000)
    body = ''.join(R.choice('abc 1\n') for _ in range(n))
    p = R.randint(65300, 65600)
    a = addr(False)
    k = i % 3
    if k == 0:
        add('E', 'e-window-end', body[:p] + ' http://localhost\\n' + a + ' ' + body[p:], [a])
    elif k == 1:
        add('E', 'e-many-links', ('http://localhost\x00' + 'a@b.example') * 5000 + ' ' + a, [a])
    else:
        add('E', 'e-dots', 'http://' + 'a.' * 33000 + '@b.example ' + a, [a])

R.shuffle(items)
with open(OUT + '.hex', 'w') as h, open(OUT + '.meta.jsonl', 'w') as m:
    for it in items:
        h.write(it['text'].encode().hex() + '\n')
        x = dict(it); x.pop('text'); m.write(json.dumps(x) + '\n')
from collections import Counter
print('seed', hex(SEED), 'inputs', len(items), dict(Counter(i['sec'] for i in items)),
      'over 65536 bytes', sum(len(i['text'].encode()) > 65536 for i in items))
