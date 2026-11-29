# C-2 (QA): extract every sample tuple of string literals (2-4 literals, nothing else) from Rust test files, with the
# enclosing call/function name. usage: qae5_pairs.py extract <out.jsonl> <files...>  |  corpus <pairs.jsonl> <out prefix>
import sys, json, re
def lex(src):
    """tokens: ('s', value, pos) string literal, ('p', ch, pos) punctuation ( ) , [ ] { } ;, ('w', word, pos)."""
    i = 0; n = len(src); out = []
    while i < n:
        c = src[i]
        if src.startswith('//', i): i = src.find('\n', i); i = n if i < 0 else i; continue
        if src.startswith('/*', i): i = src.find('*/', i) + 2; continue
        m = re.compile(r'b?r(#*)"').match(src, i)
        if m and (i == 0 or not (src[i-1].isalnum() or src[i-1] == '_')):
            close = '"' + m.group(1); j = src.find(close, m.end()); out.append(('s', src[m.end():j], i)); i = j + len(close); continue
        if c == "'":
            m = re.compile(r"'(\\u\{[0-9a-fA-F]+\}|\\.|[^\\'])'").match(src, i)
            if m: out.append(('c', m.group(0), i)); i = m.end(); continue
            i += 1; continue
        if c == '"':
            j = i + 1; buf = []
            while src[j] != '"':
                if src[j] == '\\':
                    d = src[j + 1]
                    if d == 'n': buf.append('\n'); j += 2
                    elif d == 't': buf.append('\t'); j += 2
                    elif d == 'r': buf.append('\r'); j += 2
                    elif d == '0': buf.append('\0'); j += 2
                    elif d in '\\"\'': buf.append(d); j += 2
                    elif d == 'x': buf.append(chr(int(src[j+2:j+4], 16))); j += 4
                    elif d == 'u': k = src.index('}', j); buf.append(chr(int(src[j+3:k], 16))); j = k + 1
                    elif d == '\n':
                        j += 2
                        while src[j] in ' \t\n': j += 1
                    else: raise ValueError(src[j:j+4])
                else: buf.append(src[j]); j += 1
            prefixed = i > 0 and src[i-1] == 'b'
            out.append(('s', ''.join(buf), i)); i = j + 1; continue
        if c in '()[]{},;!': out.append(('p', c, i)); i += 1; continue
        m = re.compile(r'[A-Za-z_][A-Za-z0-9_]*').match(src, i)
        if m: out.append(('w', m.group(0), i)); i = m.end(); continue
        i += 1
    return out
def tuples(src):
    T = lex(src); res = []
    fn = None
    for k, t in enumerate(T):
        if t[0] == 'w' and t[1] == 'fn' and k + 1 < len(T): fn = T[k + 1][1]
        if t == ('p', '(', t[2]) or (t[0] == 'p' and t[1] == '('):
            # a tuple: ( s , s [, s [, s]] [,] )
            j = k + 1; vals = []
            while j < len(T) and T[j][0] == 's':
                vals.append(T[j][1]); j += 1
                if j < len(T) and T[j][0] == 'p' and T[j][1] == ',': j += 1
                else: break
            if 2 <= len(vals) <= 4 and j < len(T) and T[j][0] == 'p' and T[j][1] == ')' and T[k - 1][0] != 'w' and not (T[k-1][0] == 'p' and T[k-1][1] == '!'):
                # enclosing call: nearest preceding word followed by '(' at a lower nesting level
                depth = 0; call = None
                for q in range(k - 1, -1, -1):
                    if T[q][0] == 'p' and T[q][1] in ')]': depth += 1
                    elif T[q][0] == 'p' and T[q][1] in '([':
                        if depth == 0:
                            if T[q][1] == '(' and q > 0 and T[q - 1][0] == 'w': call = T[q - 1][1]; break
                        else: depth -= 1
                tag = None
                for q in range(k - 1, max(-1, k - 400), -1):
                    if T[q][0] == 'w' and T[q][1] in ('check_masked', 'check_kept'):
                        if q + 2 < len(T) and T[q + 2][0] == 's': tag = T[q + 2][1]
                        break
                line = src.count('\n', 0, t[2]) + 1
                res.append({'fn': fn, 'call': call, 'tag': tag, 'line': line, 'vals': vals})
    return res
def semantics(f, t):
    v = t['vals']; c = t['call']
    if len(v) == 4: return ('masked', v[0], v[1], v[2], v[3])
    if f == 'ae2_email.rs' and len(v) == 3: return ('pinned', v[0], v[1], None, v[2])
    if f == 'ae_email.rs' and t['fn'] == 'not_addresses' and len(v) == 3: return ('pinned', v[0], v[1], None, v[2])
    if f == 'ae_email.rs' and t['fn'] == 'listed' and len(v) == 3: return ('notshown', v[0], v[1], v[2], None)
    if len(v) == 2 and c == 'check_kept' or (len(v) == 2 and t['tag'] and 'k' in (t['tag'] or '')): return ('kept', v[0], v[1], None, v[1])
    return ('other', *([None] * 4))
if sys.argv[1] == 'extract':
    out = open(sys.argv[2], 'w'); n = {}
    for p in sys.argv[3:]:
        f = p.split('/')[-1]; src = open(p, encoding='utf-8').read()
        for t in tuples(src):
            kind, name, text, addr, want = semantics(f, t)
            out.write(json.dumps(dict(file=f, line=t['line'], fn=t['fn'], call=t['call'], tag=t['tag'], kind=kind, name=name, text=text, addr=addr, want=want, vals=t['vals'])) + '\n')
            n.setdefault(f, {}).setdefault(kind, 0); n[f][kind] += 1
    print(json.dumps(n))
elif sys.argv[1] == 'corpus':
    P = [json.loads(l) for l in open(sys.argv[2])]; texts = sorted(set(p['text'] for p in P if p['text'] is not None))
    open(sys.argv[3] + '.hex', 'w').write(''.join(t.encode().hex() + '\n' for t in texts)); print('distinct texts', len(texts))
