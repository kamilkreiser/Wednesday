"""readlog.py <suite log>: totals over every `test result:` line, failures by name, panics with their place and words."""
import re, sys
t = open(sys.argv[1], 'rb').read().decode('utf-8', 'replace'); ls = t.splitlines()
r = re.findall(r'test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored.*?finished in ([0-9.]+)s', t)
print(sys.argv[1].split('/')[-1], ls[0], '->', ls[-1], '|', [l for l in ls if l.startswith('exit=')])
print('compiled:', [l.strip() for l in ls if re.search(r'Compiling coagent-(app|daemon) ', l)], '| toolchain:', ls[2:4])
print(f'result lines {len(r)} passed {sum(int(x[1]) for x in r)} failed {sum(int(x[2]) for x in r)} ignored {sum(int(x[3]) for x in r)} test seconds {sum(float(x[4]) for x in r):.0f}')
cur = None; fails = []
for i, l in enumerate(ls):
    m = re.search(r'Running (\S+) ', l)
    if m: cur = m.group(1)
    if l == 'failures:' and i + 1 < len(ls):
        for x in ls[i + 1:]:
            if x.startswith('    '): fails.append((cur, x.strip()))
            elif x.strip(): break
    m = re.search(r"thread '([^']*)' .*panicked at (\S+):$", l)
    if m: print('PANIC', cur, '|', m.group(1), '|', m.group(2), '|', ' / '.join(x.strip() for x in ls[i + 1:i + 4])[:400])
print('FAILED:', sorted(set(fails)))
w = {}
for l in ls:
    if l.startswith('warning:'): w[l] = w.get(l, 0) + 1
print('warnings:', w); print('socket paths, longest:', max([int(x) for x in re.findall(r'socket path: .* \((\d+) bytes\)', t)] or [0]))
for f in ('sv_end_restart', 'sv_work_folder'):
    on = False
    for l in ls:
        m = re.search(r'Running (\S+) ', l)
        if m: on = f in m.group(1)
        if on and re.match(r'test \S+ \.\.\.|test result', l): print(f'  {f}:', l[:160])
