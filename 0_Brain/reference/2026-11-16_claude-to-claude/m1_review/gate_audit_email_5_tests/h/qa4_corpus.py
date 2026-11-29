# QA-AUDIT-EMAIL-4 corpus (NEW, mine). Usage: python3 -B qa4_corpus.py <seed> <out prefix>
# Writes <out>.hex and <out>.meta.jsonl ({sec, tpl, planted, kind...}).
# I  grid (b)(i): 15 hosts x 166 joins x 5 placements x {dotless, dotted} local part
# K  kinds, 80 inputs each: the still-readable and masked kinds of (b)(i), user names without a dot / with an RFC byte
# N  (b)(ii) newly hidden shapes, 80 each
# X  (c)1 each new end byte x position x host kind
# U  (c)2 URL-rule interaction
# B  (b0) hostile mixes, item A shapes, long tokens past the window
import random, json, sys
SEED = int(sys.argv[1], 0); OUT = sys.argv[2]; R = random.Random(SEED)
LOC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_%+-'
SUF = ['example.com', 'example.org', 'example.net', 'test', 'invalid', 'example']
FMT = [0xAD, 0x180E, 0xFEFF] + list(range(0x200B, 0x2010)) + list(range(0x202A, 0x202F)) + list(range(0x2060, 0x2065))
assert len(FMT) == 18
items = []
def lab(): return ''.join(R.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(R.randint(1, 10))).strip('-') or 'a'
def dom():
    s = R.choice(SUF); n = R.randint(2, 6) - s.count('.') - 1
    return '.'.join([lab() for _ in range(max(n, 0))] + [s]) if n > 0 else s if '.' in s else lab() + '.' + s
def local(dotted, maxlen=300):
    L = R.choice([R.randint(1, 12), R.randint(1, 40), R.randint(1, maxlen)])
    s = ''.join(R.choice(LOC) for _ in range(L))
    if dotted:
        if len(s) < 3: s = s + 'ab'
        k = R.randint(1, len(s) - 1); s = s[:k] + '.' + s[k:]
    return s
def addr(dotted): return local(dotted) + '@' + dom()
def place(k, t):
    return [t, 'a,b,' + t + ',c', 'ts=1 level=info url=' + t + ' status=200', '{"msg":"see ' + t + '"}', './a\0' + t + '\0./b'][k]
PL = ['plain', 'csv', 'kv', 'json', 'nul']
def add(sec, tpl, text, planted, **kw):
    d = {'sec': sec, 'tpl': tpl, 'text': text, 'planted': planted}; d.update(kw); items.append(d)

HOSTS = ['http://localhost', 'http://localhost:3000', 'http://intranet', 'http://intranet:3000', 'http://db', 'http://db:3000',
         'http://h', 'http://h:3000', 'http://[::1]', 'http://[::1]:8080', 'http://[fe80::1%25en0]', 'http://10.0.0.1',
         'http://192.0.2.1:8080', 'https://x.example.com', 'https://x.example.com:8443']
def hkind(h):
    if '[' in h: return 'bracketed'
    if h.split('//')[1].split(':')[0].replace('.', '').isdigit(): return 'dotted digits'
    return 'dotted' if '.' in h.split('//')[1] else 'dotless'
JOINS = [('J' + c, c) for c in '=~!$*+-_%:'] + [('nothing', ''), ('@', '@')]
JOINS += [('b%02x' % i, chr(i)) for i in range(0x80) if chr(i) not in '=~!$*+-_%:@']
JOINS += [('json\\n', '\\n'), ('json\\t', '\\t'), ('json\\r', '\\r'), ('json\\u0026', '\\u0026')]
JOINS += [('pct' + p, p) for p in ('%0A', '%2E', '%40', '%5C', '%5E')]
JOINS += [('fmt%04X' % f, chr(f)) for f in FMT]
# ---- I grid
for h in HOSTS:
    for jn, j in JOINS:
        for k in range(5):
            for dotted in (False, True):
                a = addr(dotted); add('I', f'{hkind(h)}|{h}|{jn}|{PL[k]}|{"dotted" if dotted else "dotless"}', place(k, h + j + a), [a],
                                      host=h, hk=hkind(h), join=jn, pl=PL[k], dl=dotted)
# ---- K kinds, 80 each (16 per placement)
KINDS = []
for h in ('http://localhost', 'http://intranet', 'http://db', 'http://h'):
    for jn, j in [('J' + c, c) for c in '=~!$*+-_%:'] + [('nothing', ''), ('@', '@'), ('fmt200B', '\u200b'), ('pct%40', '%40'), ('letter', 'q'), ('digit', '7')]:
        KINDS.append((f'dotless {h} {jn} dotless-local', lambda h=h, j=j: (h + j, False)))
    KINDS.append((f'dotless {h} = dotted-local', lambda h=h: (h + '=', True)))
for h in ('http://localhost:3000', 'http://intranet:3000'):
    for jn, j in (('J=', '='), ('J~', '~'), ('nothing', '')):
        KINDS.append((f'port {h} {jn}', lambda h=h, j=j: (h + j, False)))
for h in ('http://[::1]', 'http://[::1]:8080', 'http://10.0.0.1', 'http://192.0.2.1:8080', 'https://x.example.com', 'https://x.example.com:8443'):
    for jn, j in (('J=', '='), ('J~', '~'), ('nothing', ''), ('J+', '+')):
        KINDS.append((f'{hkind(h)} {h} {jn}', lambda h=h, j=j: (h + j, False)))
for tpl in KINDS:
    for i in range(80):
        pre, dl = tpl[1](); a = addr(dl); add('K', tpl[0], place(i % 5, pre + a), [a], pl=PL[i % 5])
# user names that ARE the address (by design kept) and with an RFC byte (W-11)
def user_name_forms():
    for i in range(80):
        u = local(False, 40); d = dom(); a = u + '@' + d
        yield ('user-is-address https', place(i % 5, 'https://' + a), [a])
        yield ('user-is-address ssh git', place(i % 5, 'ssh://git@' + d + '/r'), ['git@' + d])
        yield ('user-is-address x://', place(i % 5, 'x://' + a), [a])
        k = R.randint(0, len(u)); u2 = u[:k] + '^' + u[k:] + 'z'
        yield ('user-with-caret', place(i % 5, 'https://' + u2 + '@' + d), [u2.split('^')[-1] + '@' + d])
        u3 = u[:k] + '\\' + u[k:] + 'z'
        yield ('user-with-backslash', place(i % 5, 'https://' + u3 + '@' + d), [u3.split('\\')[-1] + '@' + d])
for tpl, t, pl in user_name_forms(): add('K', tpl, t, pl)
# ---- N newly hidden (b)(ii), 80 each
def tok(n=8): return ''.join(R.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(n))
for i in range(80):
    f, l, h = tok(5), tok(6), 'git.' + dom()
    add('N', 'clone first.last', place(i % 5, f'git clone https://{f}.{l}@{h}/team/repo.git'), [f'{f}.{l}@{h}'], host=h)
    add('N', 'clone first.last:token', place(i % 5, f'https://{f}.{l}:{tok(10)}@{h}/r'), [], host=h)
    hh = 'host.' + dom()
    add('N', 'x-access-token dotted', place(i % 5, f'https://x-access-token:{tok()}.{tok()}.{tok()}@{hh}/r'), [], host=hh)
    add('N', 'jwt-shaped password', place(i % 5, f'https://bob:ey{tok(12)}.ey{tok(20)}.{tok(16)}@{hh}/r'), [], host=hh)
    fh = 'files.' + dom()
    add('N', 'smb CORP\\user', place(i % 5, f'smb://CORP\\{tok(5)}@{fh}/share'), [], host=fh)
    add('N', 'ftp CORP\\user:pw', place(i % 5, f'ftp://CORP\\{tok(5)}:{tok(6)}@{fh}/'), [], host=fh)
    add('N', 'caret in password', place(i % 5, f'https://bob:p^{tok(5)}@{hh}/r'), [], host=hh)
    add('N', 'control byte in password', place(i % 5, f'https://bob:p{chr(R.choice([1, 2, 7, 0x1b, 0x7f]))}{tok(5)}@{hh}/r'), [], host=hh)
    add('N', 'encoded user name', place(i % 5, f'https://{tok(5)}%40{dom()}@{h}/repo.git'), [], host=h)
    add('N', 'L3-2 boundary pw.@', place(i % 5, f'https://bob:{tok(5)}.@{hh}/r'), [], host=hh)
    add('N', 'dotted user no path', place(i % 5, f'https://{f}.{l}@{hh}'), [f'{f}.{l}@{hh}'], host=hh)
# ---- X (c)1: each new end byte, position, host kind
NEWB = ['.', '\\', '^', '\x7f'] + [chr(c) for c in range(0x20)]
for c in NEWB:
    for hk, hostname in (('dotless', 'localhost'), ('dotted', 'host.example.com')):
        for pos in ('user-first', 'user-middle', 'user-last', 'pw-first', 'pw-middle', 'pw-last', 'before-@', 'after-@', 'joined-after-host'):
            for i in range(4):
                u, pw = tok(5), tok(6)
                if pos == 'user-first': ui = c + u
                elif pos == 'user-middle': ui = u[:2] + c + u[2:]
                elif pos == 'user-last': ui = u + c
                elif pos == 'pw-first': ui = u + ':' + c + pw
                elif pos == 'pw-middle': ui = u + ':' + pw[:3] + c + pw[3:]
                elif pos == 'pw-last': ui = u + ':' + pw + c
                elif pos == 'before-@': ui = u + ':' + pw + c
                if pos == 'after-@': t = f'http://{u}@{c}{hostname}/r'
                elif pos == 'joined-after-host': a = tok(6) + '@' + dom(); t = f'http://{hostname}{c}{a}'
                else: t = f'http://{ui}@{hostname}/r'
                add('X', f'{repr(c)} {hk} {pos}', place(i % 5, t), [a] if pos == 'joined-after-host' else [], byte=ord(c))
# ---- U (c)2: the URL rule's interaction
for i in range(80):
    for c in ['.', '\\', '^', '\x7f', '\x00', '\x01', '\x1f']:
        a = tok(6) + '@' + dom()
        add('U', f'port then {repr(c)}', place(i % 5, f'http://localhost:3000{c}{a}'), [a])
        add('U', f'dotted port then {repr(c)}', place(i % 5, f'https://x.example.com:8443{c}{a}'), [a])
    add('U', 'password holds . and :', place(i % 5, f'https://bob:{tok(3)}.{tok(3)}:{tok(3)}@host.{dom()}/r'), [])
    add('U', 'password : then . then address', place(i % 5, f'https://bob:{tok(3)}:{tok(3)}.{tok(4)}@{dom()}'), [])
    a = tok(6) + '@' + dom()
    add('U', 'two @ dotted host', place(i % 5, f'https://u:p@x.example.com={a}'), [a])
    add('U', 'pw then joined address', place(i % 5, f'http://u:p@localhost={a}'), [a])
# ---- B (b0) hostile
for i in range(80):
    a1, a2 = tok(6) + '@' + dom(), tok(6) + '@' + dom()
    add('B', 'comma-joined then dot-joined', place(i % 5, f'https://x.example.com,{a1}.{a2}'), [a1])
    add('B', 'comma then dot then address', place(i % 5, f'https://bob:p,w.x@host.{dom()}/r'), [])
    add('B', 'dot before earlier comma', place(i % 5, f'https://a.b,{a1}'), [a1])
    add('B', 'backslash before comma', place(i % 5, f'http://localhost\\x,{a1}'), [a1])
    add('B', 'caret before comma', place(i % 5, f'http://localhost^x,{a1}'), [a1])
    add('B', 'nul before comma', place(i % 5, f'http://localhost\x00x,{a1}'), [a1])
    add('B', '://a@b offset 0', ['', 'x ', '\n'][i % 3] + f'://{a1}' if i % 3 else f'://{a1}', [a1])
    add('B', 'unopened token then link', place(i % 5, f'x=://a,https://bob@host.{dom()}/r'), [])
    add('B', 'go-://', place(i % 5, f'go-://{a1}'), [a1])
    add('B', 'GIT@ scp', place(i % 5, f'GIT@host.{dom()}:x/y'), [])
    add('B', '.git@ scp', place(i % 5, f'.git@host.{dom()}:x/y'), [])
    add('B', 'many =:// then link', ('=://' * R.randint(1, 50)) + f'https://{a1}', [a1])
for i in range(40):
    a = tok(6) + '@' + dom(); c = R.choice(['.', '\\', '^', '\x00', '\x01'])
    body = ''.join(R.choice('abcdefghij') for _ in range(65536 + R.randint(-40, 400)))
    if i % 2: t = 'http://localhost' + body + c + a        # one long token, end byte near/past the window
    else: t = 'http://localhost' + c + body + a
    add('E', f'long token end byte {"late" if i % 2 else "early"} {repr(c)}', t, [a])
with open(OUT + '.hex', 'w') as h, open(OUT + '.meta.jsonl', 'w') as m:
    for it in items:
        h.write(it['text'].encode().hex() + '\n'); x = dict(it); x.pop('text'); m.write(json.dumps(x) + '\n')
from collections import Counter
print('seed', hex(SEED), 'inputs', len(items), dict(Counter(i['sec'] for i in items)), 'over 65536 bytes', sum(len(i['text'].encode()) > 65536 for i in items))
