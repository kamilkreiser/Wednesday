# python3 -I norm.py <file> <row>  -> the row's block (from "=== <row>" to its PGREP line), normalised:
# seat paths -> Q; times, pids, ports, hashes, floats, sizes -> placeholders; LISTING counts kept.
import re, sys
f, row = sys.argv[1], sys.argv[2]
out, on = [], False
for l in open(f, encoding='utf-8', errors='replace'):
    if l.startswith('=== ') and (l.split()[1] == row):
        on = True
    if not on:
        continue
    l = l.rstrip('\n')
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
    l = re.sub(r'\b\d+\.\d+\b', 'F', l)
    l = re.sub(r'\b\d{3,}\b', 'N', l)
    out.append(l)
    if l.lstrip().startswith('PGREP '):
        break
print('\n'.join(out))
