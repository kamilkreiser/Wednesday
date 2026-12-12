# lists.py: the two --list sets laid together with a control; the tests of the lane's files by name with their result at H
import re,subprocess
Q='/private/tmp/qapn-6c2db79/'
def listed(text):
    s=set(); b=None
    for l in text.split('\n'):
        m=re.match(r'\s+(Running|Doc-tests) (?:unittests )?(\S+)',l)
        if m: b=m.group(2)
        m=re.match(r'(\S+): test$',l)
        if m: s.add((b,m.group(1)))
    return s
H=listed(open(Q+'list_h.txt').read()); mt=open(Q+'list_b.txt').read(); M=listed(mt)
print('names at H',len(H),'at M',len(M))
print('removed at H:',sorted(M-H)); print('added at H:',len(H-M))
for x in sorted(H-M): print('  +',*x)
c=listed(mt.replace('\n','\n     Running tests/zz.rs (x)\nzz_planted: test\n',1))
print('control, a name added to a copy of M\'s list is reported as removed:',sorted(c-H)==sorted((M-H)|{('tests/zz.rs','zz_planted')}))
files=[l.split('\t')[-1] for l in open(Q+'numstat.txt')] if False else None
d=open(Q+'diff_MH.txt',encoding='utf8',errors='replace').read()
files=sorted(set(re.findall(r'^\+\+\+ b/apps/desktop/src-tauri/(tests/\w+\.rs)$',d,re.M)))
log=open(Q+'t1_h_2suite.log',encoding='utf8',errors='replace').read(); b=None; r={}
for l in log.split('\n'):
    m=re.match(r'\s+Running (?:unittests )?(\S+)',l)
    if m: b=m.group(1)
    m=re.match(r'test (\S+) \.\.\. (.*)$',l)
    if m: r.setdefault(b,[]).append((m.group(1),m.group(2)))
print('test files of the diff at top level:',len(files))
for f in files: print(' ',f+':',', '.join(f'{n} {x}' for n,x in r.get(f,[('NONE','')])))
