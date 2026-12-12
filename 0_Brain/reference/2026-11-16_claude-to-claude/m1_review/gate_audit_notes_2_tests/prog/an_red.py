"""(R) whole: totals over red.log, row logs, binary paths, green count; controls."""
import os,re,collections
Q='/private/tmp/qn2/'; s=open(Q+'red.log',errors='replace').read(); L=s.split('\n')
scr=open(Q+'c/scripts/red-controls-audit.sh').read()
def arr(n): i=scr.index('\n'+n+'=('); j=scr.index('\n)',i); return [re.sub(r'\\(["$`\\])',r'\1',l.strip()[1:-1]).split('|') for l in scr[i:j].split('\n') if l.strip().startswith('"')]
R,M=arr('ROWS'),arr('MUTANTS'); print('rows in script',len(R),len(M))
v=[(m[1],m[2],m[3]) for l in L for m in [re.match(r'^(\S+)\s+.*?\s+(NOT-RED|RED)\s+(\S+)$',l)] if m]; print('verdict lines',len(v),collections.Counter(x[1] for x in v))
want=collections.Counter([(r[0],r[2]) for r in R]+[(r[0],r[3]) for r in M]); got=collections.Counter((a,c) for a,_,c in v); print('rows missing',want-got,'extra',got-want)
print('head',L[:5]); print('tail',[l for l in L if l][-6:]); print('void',[w for w in('no toolchain','is not installed','syncing channel','downloading component') if w in s])
D=Q+'redlogs/'; own=0; bad=[]; paths=collections.Counter()
def check(log,name,ev,mark):
    t=open(log,errors='replace').read(); tl=t.split('\n')
    if mark not in t: return 'no marker'
    if not any(ev in '\n'.join(tl[i:i+13]) for i,l in enumerate(tl) if 'panicked at' in l): return 'no evidence'
    for p in re.findall(r'\((/private/tmp/\S+?)\)|\((target/\S+?)\)',t): paths[re.match(r'(/private/tmp/qn2/[^/]+)',p[0] or p[1])[1] if (p[0] or p[1]).startswith('/private/tmp/qn2') else p[0] or p[1]]+=1
    return ''
for r in R:
    e=check(f'{D}{r[0]}.{r[2]}.log',r[0],r[4],f'RED CONTROL BUILD: coagent_audit_red="{r[0]}"');
    if e: bad.append((r[0],e))
for r in M:
    e=check(f'{D}{r[0]}.log',r[0],r[5],'MUTANT APPLIED')
    if e: bad.append((r[0],e))
print('my own re-judgement of each row log: bad',bad,'| tree and binary roots',dict(paths))
print('control: a wrong evidence text is caught:',check(f'{D}{R[0][0]}.{R[0][2]}.log','', 'zz-not-there',''))
g=open(D+'green.log').read(); r=[tuple(map(int,x)) for x in re.findall(r'^test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored',g,re.M)]
print('green: results',len(r),[sum(x[i] for x in r) for i in range(3)],'ok lines',len(re.findall(r'^test .* ok$',g,re.M)),'marker in green',g.count('RED CONTROL BUILD'))
print('name_pass_substring',[x for x in v if x[0]=='name_pass_substring'],'row logs',len([f for f in os.listdir(D) if f.endswith('.log')]))
