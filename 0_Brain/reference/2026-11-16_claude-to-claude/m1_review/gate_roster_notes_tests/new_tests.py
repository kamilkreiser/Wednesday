# Count #[test] functions ADDED by a unified diff (a '+#[test]' line followed, skipping '+' attribute/comment lines, by '+...fn name').
import re, sys
def added_tests(lines):
    out=[]; i=0
    while i < len(lines):
        l=lines[i]
        if l.startswith('+++'): i+=1; continue
        if l.startswith('+') and l[1:].strip()=='#[test]':
            j=i+1
            while j < len(lines) and lines[j].startswith('+') and (lines[j][1:].strip().startswith('#[') or lines[j][1:].strip().startswith('//')):
                j+=1
            m=re.match(r'^\+\s*(?:pub\s+)?fn\s+([A-Za-z0-9_]+)', lines[j]) if j < len(lines) else None
            out.append(m.group(1) if m else '?UNPARSED@%d'%j)
            i=j
        i+=1
    return out
cur=None; res=[]
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
# split per file
files={}; f=None
for l in lines:
    if l.startswith('diff --git '): f=l.split(' b/',1)[1]; files[f]=[]; continue
    if f: files[f].append(l)
for f,ls in files.items():
    for n in added_tests(ls): res.append((f,n))
for f,n in res: print(f+'::'+n)
print('TOTAL', len(res))
