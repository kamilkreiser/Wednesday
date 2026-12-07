# usage: python3 -I strip6.py <file> <name>...  -> the file with each named fn (doc comments,
# attributes, signature..body to the closing brace at the fn's own indent) and every `//!` line removed.
# Adapted from gate_services_r5_tests/scripts/strip_named.py: methods indented inside `impl` (R6 AFTER-BLIND s7).
import sys, re
text = open(sys.argv[1]).read()
for arg in sys.argv[2:]:
    name, _, n = arg.partition(':')  # name:N = only the fn at indent N (e.g. start:4, the method)
    ipat = '[ ]{%d}' % int(n) if n else '[ ]*'
    ms = list(re.finditer(r'(?m)^(' + ipat + r')(?:pub )?(?:async )?fn ' + re.escape(name) + r'\(', text))
    assert len(ms) == 1, (name, len(ms))
    m = ms[0]; ind = m.group(1); start = m.start()
    lines_before = text[:start].split('\n')
    j = len(lines_before) - 2
    while j >= 0 and (lines_before[j].lstrip().startswith('///') or lines_before[j].lstrip().startswith('#[')):
        j -= 1
    s2 = len('\n'.join(lines_before[:j + 1])) + 1 if j >= 0 else 0
    end = text.index('\n' + ind + '}\n', start) + len(ind) + 3
    text = text[:s2] + '<<' + name + '>>\n' + text[end:]
text = '\n'.join(l for l in text.split('\n') if not l.startswith('//!'))
assert text.strip(), 'empty result'
print(text, end='')
