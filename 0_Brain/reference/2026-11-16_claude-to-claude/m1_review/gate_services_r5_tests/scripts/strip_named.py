# usage: python3 -I strip_named.py <file> <name>...   -> prints the file with each named fn (its doc comments, attributes, signature..body to "\n}\n") removed
import sys, re
text = open(sys.argv[1]).read()
for name in sys.argv[2:]:
    m = re.search(r'(?m)^(?:pub )?(?:async )?fn ' + re.escape(name) + r'\(', text)
    assert m, name
    start = m.start()
    # walk back over doc comments / attributes
    lines_before = text[:start].split('\n')
    k = len(lines_before) - 1  # last element is '' (start of fn line)
    j = k - 1
    while j >= 0 and (lines_before[j].startswith('///') or lines_before[j].startswith('#[')):
        j -= 1
    s2 = len('\n'.join(lines_before[:j + 1])) + 1 if j >= 0 else 0
    end = text.index('\n}\n', start) + 3
    text = text[:s2] + '<<' + name + '>>\n' + text[end:]
print(text, end='')
