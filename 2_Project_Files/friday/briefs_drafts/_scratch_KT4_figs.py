import subprocess, hashlib, re
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H = '88fd7ba855d8a0b8364c385ab66a68178a434e87'
M = 'fc59c31c648cbfaf0d3c1846ca25af8904edc860'
MN = '1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
TX = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/_scratch_KT4_sim_out.txt.texts'
def blob(rev, path):
    return subprocess.run(['git', '-C', R, 'show', rev + ':' + path], capture_output=True, check=True).stdout
def sha1(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
tx = open(TX, encoding='utf-8').read()
def sect(name):
    a = tx.index('=====' + name + '\n') + len(name) + 6
    b = tx.index('=====', a)
    return tx[a:b]
# heredoc file bodies: the text without its final newline, plus the newline the heredoc adds
files = {}
for k in ('P1 OLD', 'P1 NEW', 'P2 OLD', 'P2 NEW', 'P3 OLD', 'P3 NEW', 'P4 OLD', 'P4 NEW'):
    s = sect(k)
    s = s[:-1] if s.endswith('\n') else s
    files[k] = s + '\n'
blk = sect('BLOCK').split('\n')
L1, L2, L3 = blk[0], blk[1:6], blk[6:11]
blockB = '\n'.join([L1] + L3) + '\n'
blockC = '\n'.join(L2) + '\n'
for k, v in files.items():
    print('heredoc', k, 'wc -c', len(v.encode()), 'lines', v.count('\n'))
def swap(src, old, new):
    old, new = old[:-1], new[:-1]
    return src.count(old.encode()), src.count(new.encode()), src.replace(old.encode(), new.encode(), 1)
pol = blob(H, 'docs/POLICY.md')
s = pol
for i in ('1', '2', '3'):
    bo, bn, s2 = swap(s, files['P' + i + ' OLD'], files['P' + i + ' NEW'])
    print('POLICY P' + i, 'before old', bo, 'new', bn, 'after old', s2.count(files['P' + i + ' OLD'][:-1].encode()), 'new', s2.count(files['P' + i + ' NEW'][:-1].encode()))
    s = s2
print('POLICY final', len(s), s.count(b'\n'), sha1(s))
kn = blob(H, 'crates/coagent-policy/src/known.rs')
bo, bn, k2 = swap(kn, files['P4 OLD'], files['P4 NEW'])
print('known P4 before old', bo, 'new', bn, 'after old', k2.count(files['P4 OLD'][:-1].encode()), 'new', k2.count(files['P4 NEW'][:-1].encode()), 'final', len(k2), k2.count(b'\n'), sha1(k2))
res = blob(MN, 'BACKLOG.md') + blob(H, 'BACKLOG.md')[len(blob(M, 'BACKLOG.md')):]
print('X4 BACKLOG', len(res), res.count(b'\n'), sha1(res))
bB = blockB.encode(); bC = blockC.encode()
print('blockB', len(bB), bB.count(b'\n'), sha1(bB), 'blockC', len(bC), bC.count(b'\n'), sha1(bC))
w = res + bB
print('W BACKLOG', len(w), w.count(b'\n'), sha1(w))
n = w + bC
print('N BACKLOG', len(n), n.count(b'\n'), sha1(n))
print('absolutes B', re.findall(r'(?i)\b(never|every|only|always|all)\b', blockB), 'C', re.findall(r'(?i)\b(never|every|only|always|all)\b', blockC))
print('open entries B', sum(1 for l in blockB.split('\n') if l.startswith('- [ ] ')), 'C', sum(1 for l in blockC.split('\n') if l.startswith('- [ ] ')))
open('/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/_scratch_KT4_blocks.txt', 'w', encoding='utf-8').write('=====B\n' + blockB + '=====C\n' + blockC + '=====END\n')
