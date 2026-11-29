# QA-AUDIT-EMAIL-5 library (QA). Copied from QA-AUDIT-EMAIL-4's qa4_lib.py (QA's): model + leak + parts + address.
# The colon clause below is NEW (my readings in STATUS, written 04:20 before any run).
# Original header: The model of strip / mask / truncate / window / summary limits and the three-part `leak`
# check are COPIED in form from the last check's qa3_lib.py (allowed by the brief). The ORACLE below is NEW code,
# written from build brief :129 and RULING 1 (:287) on top of the base doc comment's grammar text (readings in my
# STATUS, written 13:15 before the first run).
FMT = {0xAD, 0x180E, 0xFEFF} | set(range(0x200B, 0x2010)) | set(range(0x202A, 0x202F)) | set(range(0x2060, 0x2065))
def strip(s): return ''.join(c for c in s if ord(c) not in FMT)
def merge(sp):
    out = []
    for s, e in sorted((s, e) for s, e in sp if s < e):
        if out and s <= out[-1][1]: out[-1] = (out[-1][0], max(out[-1][1], e))
        else: out.append((s, e))
    return out
def is_cb(b, i): return i >= len(b) or (b[i] & 0xC0) != 0x80
def widen(b, sp):
    out = []
    for s, e in sp:
        s, e = min(s, len(b)), min(e, len(b))
        while not is_cb(b, s): s -= 1
        while not is_cb(b, e): e += 1
        if s < e: out.append((s, e))
    return merge(out)
def mask(t, sp):
    b = t.encode(); out = bytearray(); pos = 0
    for s, e in widen(b, sp):
        out += b[pos:s] + b'[REDACTED]'; pos = e
    return (out + b[pos:]).decode()
def trunc(t):
    o = []; lines = 1
    for n, c in enumerate(t):
        if n == 240: break
        if c == '\n':
            if lines == 3: break
            lines += 1
        o.append(c)
    return ''.join(o)
def window(raw):
    bb = raw.encode(); e = min(len(bb), 65536)
    while e < len(bb) and (bb[e] & 0xC0) == 0x80: e -= 1
    return strip(bb[:e].decode())
def summ_of(raw, red): return 'E:FieldLimit("summary")' if len(raw.encode()) > 4 * 4096 or len(red.encode()) > 4096 else red

def leak(pv, a, outside):
    """the last check's three-part leak check (copied): None / 'whole' / 'around-@' / 'window' / 'domain'."""
    pb, ab, ob = pv.encode(), a.encode(), outside.encode(); at = ab.index(b'@')
    def shows(w): return w in pb and w not in ob
    if ab in pb: return 'whole'
    if len(ab) < 8: return None
    if at >= 1 and at + 2 <= len(ab) and shows(ab[at - 1:at + 2]): return 'around-@'
    wins = [i for i in range(len(ab) - 7) if shows(ab[i:i + 8])]
    if not wins: return None
    if b"]" + ab[at:at + 9] in pb and not any(i < at for i in wins): return "domain"
    return 'window'

# ------------------------------------------------------------------ MY ORACLE (new code)
_A = set(range(0x41, 0x5B)) | set(range(0x61, 0x7B)); _D = set(range(0x30, 0x3A))
ALPHA = frozenset(_A); ALNUM = frozenset(_A | _D)
HEX = frozenset(b'0123456789abcdefABCDEF')
LOCALB = frozenset(ALNUM | set(b'._%+-'))
DOMB = frozenset(ALNUM | set(b'.-'))
WS = frozenset(b'\t\n\x0c\r ')                      # Rust u8::is_ascii_whitespace (no 0x0B)
def tokstop(c): return c in WS or c in (0x22, 0x27, 0x3C, 0x3E, 0x60) or c >= 0x80
THIRD = frozenset(b'/?#,;)]}|&([{\x0b')            # the third lane's list (stays)
RFC_UI = frozenset(ALNUM | set(b"-._~!$&'()*+,;=:%"))  # RFC 3986 userinfo bytes (pct checked apart)
SCHEMEB = frozenset(ALNUM | set(b'+.-'))

def ends_part(b, k, rule):
    """rule: 'old' = the third lane's list only; 'new' = RULING 1 with % read as the code keeps it;
    'lit' = RULING 1 with my literal reading of pct-encoded (a % not followed by two hex digits ends)."""
    c = b[k]
    if c in THIRD: return True
    if rule == 'old': return False
    if c == 0x2E: return True
    if c == 0x40: return False                       # `@` stays allowed in the skipped part
    if c not in RFC_UI: return True
    if rule == 'lit' and c == 0x25:
        return not (k + 2 < len(b) and b[k + 1] in HEX and b[k + 2] in HEX)
    return False

def tokens(b):
    """[(p, start, end, opened)] of every `://` token visited (resume at the token's end, opened or not)."""
    out = []; i = 0; n = len(b)
    while True:
        p = b.find(b'://', i)
        if p < 0: return out
        st = p + 3; en = st
        while en < n and not tokstop(b[en]): en += 1
        out.append((p, st, en, p > 0 and b[p - 1] in SCHEMEB))
        i = max(en, st)

def parts(b, rule, toks=None):
    """[(start, user-info end, token end)] of the opened tokens."""
    out = []
    for p, st, en, op in (toks if toks is not None else tokens(b)):
        if not op: continue
        k = st
        while k < en and not ends_part(b, k, rule): k += 1
        out.append((st, k, en))
    return out

def dom_ok(d):
    lab = d.split(b'.')
    if len(lab) < 2 or any(len(x) == 0 for x in lab): return False
    last = lab[-1]
    if len(last) >= 2 and all(c in ALPHA for c in last): return True
    return last[:4].lower() == b'xn--'

def dom_ok_lc(d):           # the literal lower-case xn-- reading, for the D1 count
    lab = d.split(b'.')
    if len(lab) < 2 or any(len(x) == 0 for x in lab): return False
    last = lab[-1]
    if len(last) >= 2 and all(c in ALPHA for c in last): return True
    return last[:4] == b'xn--'

def address(b, at, ok=dom_ok):
    s = at
    while s > 0 and b[s - 1] in LOCALB: s -= 1
    while s < at and b[s] == 0x2E: s += 1
    if s == at: return None
    e = at + 1; n = len(b)
    while e < n and b[e] in DOMB: e += 1
    run = b[at + 1:e].rstrip(b'.-')
    if ok(run): return (s, at + 1 + len(run))
    if len(run) > 300:                            # long runs: the same test, with the per-prefix work bounded
        return _longest_fast(run, s, at, ok)
    for k in range(len(run) - 1, 0, -1):
        t = run[:k].rstrip(b'.-')
        if len(t) == k and ok(t): return (s, at + 1 + k)
    return None

def _longest_fast(run, s, at, ok):
    # a prefix run[:k] (k < len, run[k-1] not . or -) passes iff ok(run[:k]); ok depends on: >= 2 labels, no empty
    # label in run[:k], and the last label run[ld+1:k]. Precompute the last dot before k and the first empty label.
    L = len(run); bad = L + 1
    if run[:1] == b'.': bad = 0
    j = run.find(b'..')
    if j >= 0: bad = min(bad, j + 1)              # a prefix reaching past j+1 holds an empty label
    lastdot = [-1] * (L + 1); d = -1
    for k in range(L):
        lastdot[k] = d
        if run[k] == 0x2E: d = k
    lastdot[L] = d
    for k in range(L - 1, 0, -1):
        if run[k - 1] in b'.-' or k > bad: continue
        ld = lastdot[k]
        if ld <= 0: continue
        last = run[ld + 1:k]
        if (len(last) >= 2 and all(c in ALPHA for c in last)) or ok(b'a.' + last):
            if ok(run[:k]): return (s, at + 1 + k)
    return None


GRAMMARS = ('base', 'new', 'b12', 'b4g', 'b1g', 'b2g', 'anyc', 'noa')

def _next_tables(b):
    n = len(b); nst = [n] * (n + 1); nsl = [n] * (n + 1); x = y = n
    for k in range(n - 1, -1, -1):
        if tokstop(b[k]): x = k
        if b[k] == 0x2F: y = k
        nst[k] = x; nsl[k] = y
    return nst, nsl

def clauses(b, s, at, e, tabs):
    """clause values of the colon test for the address (s, e) whose `@` is at `at`; e < n and b[e] == ':'."""
    nst, nsl = tabs; n = len(b); q = e + 1
    te = nst[q] if q <= n else n
    after = b[q:te]
    tilde = after[:1] == b'~'
    a = tilde or nsl[q] < te or after.endswith(b'.git')
    return dict(a=a, b1=(q < n and b[q] == 0x2F), b2=(q < n and b[q] == 0x7E), b3=(b[s:at] == b'git'),
                b3any=(b[s:at].lower() == b'git'), b4=after.endswith(b'.git'))

def keep(c, g):
    if g == 'noa': return c['b3']
    if not c['a']: return False
    if g == 'base': return c['b1'] or c['b2'] or c['b3'] or c['b4']
    if g == 'new': return c['b3']
    if g == 'b12': return c['b1'] or c['b2'] or c['b3']
    if g == 'b4g': return c['b3'] or c['b4']
    if g == 'b1g': return c['b1'] or c['b3']
    if g == 'b2g': return c['b2'] or c['b3']
    if g == 'anyc': return c['b3any']
    raise ValueError(g)

def oracle(t, g='new', want_clauses=False):
    """spans of `emails` under grammar g; with want_clauses also {start: clause dict} of every address before a `:`."""
    b = t.encode() if isinstance(t, str) else t; n = len(b)
    P = parts(b, 'new')
    shel = bytearray(n + 1)
    for st, ui, en in P:
        shel[st:ui] = b'\x01' * (ui - st)
    out = []; tabs = None; cl = {}
    for at in range(n):
        if b[at] != 0x40 or shel[at]: continue
        a = address(b, at)
        if a is None: continue
        s, e = a
        if e < n and b[e] == 0x3A:
            if tabs is None: tabs = _next_tables(b)
            c = clauses(b, s, at, e, tabs)
            cl[s] = c
            if keep(c, g): continue
        out.append((s, e))
    return (out, cl) if want_clauses else out

def shown_positions(text, sp, truncate_it):
    """mask(text, sp) [then trunc]: returns (rebuilt string, set of clean byte positions shown as text)."""
    b = text.encode(); ws = widen(b, sp); out = bytearray(); pos = 0; shown = []
    for s, e in ws:
        for k in range(pos, s): shown.append(k)
        out += b[pos:s] + b'[REDACTED]'; pos = e
    for k in range(pos, len(b)): shown.append(k)
    out += b[pos:]
    # map each output byte to its clean position (None inside a mask)
    omap = []; pos = 0
    for s, e in ws:
        omap += list(range(pos, s)); omap += [None] * 10; pos = e
    omap += list(range(pos, len(b)))
    s_out = out.decode()
    if not truncate_it: return s_out, set(k for k in omap if k is not None)
    t = trunc(s_out); tb = len(t.encode())
    return t, set(k for k in omap[:tb] if k is not None)

def covered(b, sp):
    c = set()
    for s, e in widen(b, sp): c.update(range(s, e))
    return c

# --- copied from qa4_lib.py (after its oracle): record parsing
def cls_byte(c):
    if c == 0x2E: return 'dot'
    if c == 0x5C: return 'rfc \\'
    if c == 0x5E: return 'rfc ^'
    if c == 0x7F: return 'rfc 0x7F'
    if c < 0x20: return 'rfc ctl'
    if c == 0x25: return 'lit %'
    return 'other %02x' % c

def spans(s): return [] if s in ('', '-') else [tuple(map(int, x.split('-'))) for x in s.split(',')]
def H(s): return bytes.fromhex(s).decode()
def rec(line):
    f = line.rstrip('\n').split('\t')
    clean = H(f[4]); cleanw = clean if f[5] == '=' else H(f[5]); sm = f[8]
    return dict(find=spans(f[0]), findw=spans(f[1]), em=spans(f[2]), emw=spans(f[3]), clean=clean, cleanw=cleanw,
                redact=H(f[6]), preview=H(f[7]), summ=sm if sm.startswith('E:') or sm == 'N' else H(sm),
                full=f[9] if f[9] in ('-', 'N') else H(f[9]))
