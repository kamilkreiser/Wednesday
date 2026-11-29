# A: (1) every changed line of redact.rs (from a unified diff, -U0) is a `///` doc line after indentation;
# (2) my own extractor: every `fn` body and every `const` item of redact.rs, compared byte for byte between two files.
# usage: python3 -B -I a_scope.py lines <diff file> | items <old.rs> <new.rs>
import sys, re
def changed(diff):
    out = []
    for l in open(diff, 'rb').read().split(b'\n'):
        if l.startswith((b'+++', b'---')): continue
        if l[:1] in (b'+', b'-'): out.append(l)
    return out
def items(src):
    # walk the file once; strip line comments for brace counting only (string/char literals with braces handled)
    s = src; n = len(s); res = {}; i = 0
    pat = re.compile(rb'(?m)^[ \t]*(?:pub(?:\([a-z]+\))? )?(?:const fn|fn|const|static) ([A-Za-z_][A-Za-z0-9_]*)')
    for m in pat.finditer(s):
        name = m.group(1).decode(); kind = 'const' if re.match(rb'[ \t]*(?:pub(?:\([a-z]+\))? )?(const|static) [A-Za-z_]', m.group(0)) and b' fn' not in m.group(0) else 'fn'
        j = m.end()
        if kind == 'const':
            # up to the first `;` at depth 0 outside strings
            k = j; depth = 0
            while k < n:
                c = s[k:k+1]
                if c == b'"':
                    k += 1
                    while s[k:k+1] != b'"':
                        k += 2 if s[k:k+1] == b'\\' else 1
                elif c in b'([{': depth += 1
                elif c in b')]}': depth -= 1
                elif c == b';' and depth == 0: break
                k += 1
            body = s[m.start():k+1]
        else:
            k = s.find(b'{', j); semi = s.find(b';', j)
            if semi != -1 and semi < k: continue  # trait fn declaration
            depth = 0; q = k
            while q < n:
                c = s[q:q+1]
                if s[q:q+2] == b'//':
                    q = s.find(b'\n', q); continue
                if c == b'"':
                    q += 1
                    while s[q:q+1] != b'"':
                        q += 2 if s[q:q+1] == b'\\' else 1
                elif c == b"'" and re.match(rb"'(\\.|[^\\'])'", s[q:q+4]) :
                    q += len(re.match(rb"'(\\.[^']*|[^\\'])'", s[q:q+6]).group(0)); continue
                elif c == b'{': depth += 1
                elif c == b'}':
                    depth -= 1
                    if depth == 0: break
                q += 1
            body = s[m.start():q+1]
        key = (kind, name); c2 = 2
        while key in res: key = (kind, name + '#%d' % c2); c2 += 1
        res[key] = body
    return res
if sys.argv[1] == 'lines':
    ch = changed(sys.argv[2]); bad = [l for l in ch if not re.match(rb'^[+-][ \t]*///', l)]
    print('changed lines', len(ch), 'starting with /// after indentation', len(ch) - len(bad), 'others', len(bad))
    for l in bad: print('  OTHER:', l[:120])
else:
    a = items(open(sys.argv[2], 'rb').read()); b = items(open(sys.argv[3], 'rb').read())
    fa = sum(1 for k in a if k[0] == 'fn'); ca = sum(1 for k in a if k[0] == 'const')
    notsame = [k for k in a if a.get(k) != b.get(k)] + [k for k in b if k not in a]
    print('old: fns', fa, 'consts', ca, '| new: fns', sum(1 for k in b if k[0]=='fn'), 'consts', sum(1 for k in b if k[0]=='const'), '| not same', len(notsame))
    for k in notsame: print('  NOT SAME:', k)
    # the remaining bytes: the file with every doc-comment line removed, compared whole
    strip = lambda s: b'\n'.join(l for l in s.split(b'\n') if not re.match(rb'^[ \t]*///', l))
    print('file without /// lines byte-identical:', strip(open(sys.argv[2],'rb').read()) == strip(open(sys.argv[3],'rb').read()))
