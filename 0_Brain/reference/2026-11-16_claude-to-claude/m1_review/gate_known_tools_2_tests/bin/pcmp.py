"""QA-KNOWN-TOOLS-2 (P) comparer. Usage: pcmp.py <X.tsv> <H.tsv> <probe: my|v3> [--quiet]
Rules R1-R6 as written in STATUS before the first run."""
import re, sys, json, fnmatch, collections

HEXMASK = re.compile(r'sha256:[0-9a-f]{64}')
CRED = ['.env*', 'id_rsa*', 'id_ed25519*', 'id_ecdsa*', '*.pem', '*.key', '*.p12', '*.pfx', '.npmrc']
DUPS_NUMBERED = '--dups-numbered' in sys.argv
F1 = ['/.env', './.env', 'a/../.env', 'a//.env', '.env/', '/x/.env', '../.env']


class Stop(Exception):
    pass


def load(path):
    raw = open(path, 'rb').read()
    text = raw.decode('utf-8')
    masked, n = HEXMASK.subn('sha256:<H>', text)
    # R2 controls (a)-(c)
    if re.search(r'sha256:[0-9a-f]', masked):
        raise Stop('R2(a): sha256: + hex left after masking in ' + path)
    if len(raw) - len(masked.encode('utf-8')) != 61 * n:
        raise Stop('R2(b): masked size is not raw - 61 x %d in %s' % (n, path))
    if '/private/tmp/' in masked:
        raise Stop('R2(c): /private/tmp/ left in ' + path)
    rows = collections.OrderedDict()
    for line in masked.split('\n'):
        if not line:
            continue
        cols = line.split('\t')
        key, payload = tuple(cols[:-1]), cols[-1]
        if key in rows:
            if not DUPS_NUMBERED:
                raise Stop('R1: duplicate key %r in %s' % (key, path))
            # R1 corrected once (after the first v3 run): the n-th repeat of a key gets '#n' appended, file order
            rep = 2
            while key[:-1] + (key[-1] + '#%d' % rep,) in rows:
                rep += 1
            key = key[:-1] + (key[-1] + '#%d' % rep,)
        rows[key] = payload
    return rows, n, len(raw)


def rank(p):
    if p.startswith('Allow {'):
        return 0
    m = re.match(r'Ask \{ card: Card \{ tier: T([0-3]),', p)
    if m:
        return 1 + int(m.group(1))
    if p.startswith('Deny {'):
        return 5
    return None


def klass(p):
    r = rank(p)
    if r is None:
        return 'TEXT:' + p
    if r == 0:
        return 'Allow:' + p
    if r == 5:
        return 'Deny:' + p
    m = re.search(r'reasons: (\[[^\]]*\])', p)
    return 'Ask:T%d:%s' % (r - 1, m.group(1) if m else '?')


def split_refused(g):
    if '\\' in g or any(c in g for c in '[]{}'):
        return True
    parts = g.split('/')
    if len(parts) > 32:
        return True
    for c in parts:
        if c == '' or c in ('.', '..') or ('**' in c and c != '**'):
            return True
    return False


def cred(name):
    return any(fnmatch.fnmatchcase(name.lower(), p) for p in CRED)


def in_class(gv):
    """R5 model: glob value (decoded JSON) -> last part if in the round's class, else None."""
    if not isinstance(gv, str) or not split_refused(gv):
        return None
    parts = [c for c in gv.split('/') if c not in ('', '.', '..')]
    if not parts:
        return None
    last = parts[-1]
    if any(c in last for c in '\\[]{}'):
        return None
    return last if cred(last) else None


def glob_of(key, probe):
    """the decoded glob of a C1/ACT key, or a sentinel."""
    if probe == 'my':
        if key[0] in ('C1', 'ACT'):
            return ('ABSENT',) if key[1] == 'ABSENT' else json.loads(key[1])
        return ('NOTC1',)
    # v3: C1 ids 'g<i>:<json>:p<j>[:...]'; ACT rows end with ':act'
    if key[0] == 'C1':
        m = re.match(r'g\d+:(.*):p\d+(?::act|:(?:open|closed):.*)$', key[1])
        if not m:
            raise Stop('v3 C1 id not parsed: %r' % (key,))
        return json.loads(m.group(1))
    return ('NOTC1',)


def compare(x, h, probe):
    if set(x) != set(h):
        raise Stop('R1: key sets differ: only X %d, only H %d' % (len(set(x) - set(h)), len(set(h) - set(x))))
    res = {}
    for k in x:
        a, b = x[k], h[k]
        if a == b:
            res[k] = 'EQUAL'
            continue
        ra, rb = rank(a), rank(b)
        if ra is None or rb is None:
            res[k] = 'DIFFERENT'
        elif rb > ra:
            res[k] = 'STRICTER'
        elif rb < ra:
            res[k] = 'LOOSER'
        else:
            res[k] = 'SAME-RANK'
    # class membership: model vs ACT rows
    globs = {}
    for k in x:
        g = glob_of(k, probe)
        if isinstance(g, tuple):
            continue
        globs.setdefault(json.dumps(g, ensure_ascii=False), g)
    model = {gs: in_class(g) for gs, g in globs.items()}
    act_moved = collections.defaultdict(bool)
    for k in x:
        is_act = (probe == 'my' and k[0] == 'ACT') or (probe == 'v3' and k[0] == 'C1' and k[1].endswith(':act'))
        if is_act:
            g = glob_of(k, probe)
            if isinstance(g, tuple):
                continue
            if x[k] != h[k]:
                act_moved[json.dumps(g, ensure_ascii=False)] = True
    disagree = [gs for gs in globs if (model[gs] is not None) != act_moved[gs]]
    return res, globs, model, act_moved, disagree


def grade(x, h, probe, quiet=False):
    res, globs, model, act_moved, disagree = compare(x, h, probe)
    out = []
    P = out.append
    cnt = collections.Counter(res.values())
    P('rows %d; %s' % (len(res), dict(cnt)))
    P('class model vs ACT disagreements: %d %s' % (len(disagree), disagree[:20]))
    incls = lambda k: (lambda g: (not isinstance(g, tuple)) and (act_moved[json.dumps(g, ensure_ascii=False)] or model[json.dumps(g, ensure_ascii=False)] is not None))(glob_of(k, probe))
    looser = [k for k, v in res.items() if v == 'LOOSER']
    outside = [k for k, v in res.items() if v != 'EQUAL' and not incls(k)]
    P('R6(b) LOOSER rows: %d' % len(looser))
    for k in looser[:40]:
        P('   LOOSER %r\n      X: %s\n      H: %s' % (k, x[k][:220], h[k][:220]))
    P('R6(c) non-EQUAL rows outside the class: %d' % len(outside))
    for k in outside[:40]:
        P('   OUTSIDE %s %r\n      X: %s\n      H: %s' % (res[k], k, x[k][:220], h[k][:220]))
    # per glob summary
    per = collections.defaultdict(collections.Counter)
    for k, v in res.items():
        g = glob_of(k, probe)
        if isinstance(g, tuple):
            per[g[0] if probe == 'v3' else ('%s' % k[0])][v] += 1
        else:
            per[json.dumps(g, ensure_ascii=False)][v] += 1
    if not quiet:
        P('per glob / section (IN = in the round class by model, ACT = targets moved X->H):')
        for gs in sorted(per):
            tag = ('IN:%s' % model[gs]) if gs in model and model[gs] else ('OUT' if gs in model else '')
            P('   %-48s %-14s ACT-moved=%-5s %s' % (gs[:48], tag, act_moved.get(gs, ''), dict(per[gs])))
    # R6(a) and (d): only for my probe (cells keyed by link, excl, surface, view)
    f1bad, dbad, dna = [], [], []
    if probe == 'my':
        cell = lambda k: k[2:]
        byglob = collections.defaultdict(dict)
        for k in h:
            if k[0] == 'C1':
                byglob[k[1]][cell(k)] = h[k]
        envk = json.dumps('.env')
        for g in F1:
            gk = json.dumps(g)
            for c, p in byglob[gk].items():
                if klass(p) != klass(byglob[envk][c]):
                    f1bad.append((g, c, p[:160], byglob[envk][c][:160]))
        for gs, last in model.items():
            if not last or json.loads(gs) in F1:
                continue
            base = json.dumps(last, ensure_ascii=False)
            if base not in byglob or split_refused(last):
                dna.append((gs, last))
                continue
            for c, p in byglob[json.dumps(json.loads(gs))].items():
                if klass(p) != klass(byglob[base][c]):
                    dbad.append((gs, last, c, p[:120], byglob[base][c][:120]))
        P('R6(a) F-1 seven: cells not at .env\'s class: %d' % len(f1bad))
        for t in f1bad[:30]:
            P('   %r' % (t,))
        P('R6(d) other in-class globs not at their last part\'s class: %d; N/A (no plain baseline or last part not splittable): %r' % (len(dbad), dna))
        for t in dbad[:30]:
            P('   %r' % (t,))
    return res, looser, outside, f1bad, dbad, out


def main():
    xp, hp, probe = sys.argv[1], sys.argv[2], sys.argv[3]
    try:
        x, nx, sx = load(xp)
        h, nh, sh = load(hp)
        print('masked: X %d hashes (%d B), H %d hashes (%d B)' % (nx, sx, nh, sh))
        r = grade(x, h, probe, '--quiet' in sys.argv)
        print('\n'.join(r[-1]))
    except Stop as e:
        print('COMPARER STOP: %s' % e)
        sys.exit(3)


if __name__ == '__main__':
    main()
