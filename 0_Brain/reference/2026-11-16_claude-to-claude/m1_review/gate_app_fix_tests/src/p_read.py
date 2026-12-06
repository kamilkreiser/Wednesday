import re, sys, json
def body(p):
    s = open(p).read(); i = s.index('function startActivity()'); j = s.index('\n}\n', i); return s[i:j+3]
for tag, p in [('H', sys.argv[1]), ('B', sys.argv[2])]:
    b = body(p)
    need = ['invoke("cmd_activity", { cursor })', 'cursor = v.cursor;', 'wait = v.wait_ms;', 'setTimeout(tick, wait);']
    bad = ['.start', '.next', '.last', '.dropped', '.more', '.shown', '.after', 'rows.replaceChildren', 'list.replaceChildren']
    print(tag, 'needs present:', {n: n in b for n in need})
    print(tag, 'forbidden tokens present:', [x for x in bad if x in b])
    cmp_cursor = [l.strip() for l in b.split('\n') if re.search(r'(===|!==)', l) and ('cursor' in l or 'start' in l)]
    print(tag, '=== / !== with a cursor/start field:', cmp_cursor)
    for n, l in enumerate(b.split('\n')):
        for tok in [r'\bif\b', r'\?', '===', '!==', r'(?<![=!<>])<(?![=])', r'(?<![=!<>-])>(?![=])']:
            if re.search(tok, l): print(f'  {tag} line+{n}: {tok!r:22} {l.strip()}')
