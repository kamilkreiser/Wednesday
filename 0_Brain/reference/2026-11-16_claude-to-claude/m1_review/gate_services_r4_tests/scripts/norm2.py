# python3 -I norm2.py <file> <id>: the block for row <id> in a rows.py output (from the first line naming
# "OUT/<id>:" or "=== <id> " up to "PGREP <id>:"), normalised as norm.py; BEFORE/OUTSIDE detail lines dropped.
import re, sys
f, rid = sys.argv[1], sys.argv[2]
L = open(f, encoding='utf-8', errors='replace').read().split('\n')
st = None
for i, l in enumerate(L):
    if ('OUT/%s:' % rid) in l or l.startswith('=== %s ' % rid):
        st = i; break
out = []
for l in L[st:]:
    if re.match(r'^\s+(BEFORE|OUTSIDE)\b', l):
        continue
    l = l.replace('/private/tmp/qa-s3-95859e', 'Q').replace('/private/tmp/qa-s4-2bd51c', 'Q')
    l = re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d', 'TIME', l)
    l = re.sub(r'seconds=\d+(\.\d+)?', 'seconds=S', l)
    l = re.sub(r'finished in \d+(\.\d+)?s', 'finished in Ss', l)
    l = re.sub(r'\b\d+ filtered out', 'K filtered out', l)
    l = re.sub(r'record lines \d+\.\.\d+', 'record lines A..B', l)
    l = re.sub(r'127\.0\.0\.1:\d+', '127.0.0.1:PORT', l)
    l = re.sub(r'key id [0-9a-f]{16,}', 'key id HEX', l)
    l = re.sub(r'sha256:[0-9a-f]{64}', 'sha256:HEX', l)
    l = re.sub(r"'[0-9a-f]{16}'", "'HEX16'", l)
    l = re.sub(r'\b\d+\.\d+(e-?\d+)?\b', 'F', l)
    l = re.sub(r'\b\d{3,}\b', 'N', l)
    out.append(l)
    if l.lstrip().startswith('PGREP %s:' % rid):
        break
print('\n'.join(out))
