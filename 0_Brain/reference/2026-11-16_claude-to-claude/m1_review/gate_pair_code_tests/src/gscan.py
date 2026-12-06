"""(G) names scan. Usage: gscan.py <gitdir> <base> <head> -- needle1 needle2 ...  (needles from argv only)
Forms per needle: plain (any case), URL-encoded, backslash-escaped (spaces/!), UTF-16LE (any case).
Targets: every changed file WHOLE at head + the commit messages BASE..HEAD. A hit is ADDED if the
line holding it is an added line of the diff, else BASE-IDENTICAL (listed, not graded)."""
import subprocess, sys, re, urllib.parse
g, B, H = sys.argv[1:4]; needles = sys.argv[5:]
def git(*a): return subprocess.run(['git', '-C', g, *a], capture_output=True, check=True).stdout
files = git('diff', '--name-only', B, H).decode().split()
added = {}
cur = None
for l in git('diff', '-U0', B, H).decode(errors='replace').splitlines():
    if l.startswith('+++ '): cur = l[6:]; added.setdefault(cur, set()); continue
    if l.startswith('+') and not l.startswith('+++') and cur: added[cur].add(l[1:])
targets = [(f, git('show', f'{H}:{f}')) for f in files]
msgs = git('log', '--format=%B', f'{B}..{H}')
targets.append(('<commit messages>', msgs)); added['<commit messages>'] = set(msgs.decode().splitlines())
def forms(n):
    fs = {n, urllib.parse.quote(n), urllib.parse.quote_plus(n), n.replace(' ', '\\ ').replace('!', '\\!')}
    return fs
res = {}
for ni, n in enumerate(needles):
    for f, b in targets:
        txt = b.decode('utf-8', 'replace')
        for form in forms(n):
            for m in re.finditer(re.escape(form), txt, re.I):
                ls = txt.rfind('\n', 0, m.start()) + 1; le = txt.find('\n', m.end()); le = len(txt) if le < 0 else le
                line = txt[ls:le]
                kind = 'ADDED' if line in added.get(f, set()) else 'BASE-IDENTICAL'
                res.setdefault((ni, kind), []).append(f'{f}:{txt.count(chr(10), 0, m.start())+1}')
        for v in {n, n.lower(), n.upper()}:
            if v.encode('utf-16-le') in b: res.setdefault((ni, 'UTF16'), []).append(f)
for (ni, kind), where in sorted(res.items()):
    print(f'needle#{ni} ({len(needles[ni])} chars) {kind}: {len(where)} hits, first: {sorted(set(where))[:6]}')
print(f'targets: {len(targets)} ({len(files)} files + commit messages); needles: {len(needles)}')
