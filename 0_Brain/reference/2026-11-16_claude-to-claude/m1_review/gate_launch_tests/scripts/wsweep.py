import re, subprocess, sys
Q='/private/tmp/ql2-68cd610'
W=['never','only','every','all','nothing','none','no shell','safe','checked','same','tested','ran','verified','protected','unprotected','PC','Windows','Terminal','window']
diff=open(Q+'/notes/product.diff',encoding='utf-8',errors='replace').read().split('\n')
if '--control' in sys.argv: diff=diff+['+// a planted line: the window is safe and checked']
cur=None; hits={w:0 for w in W}; out=[]
for l in diff:
    if l.startswith('+++ b/'): cur=l[6:]; continue
    if not l.startswith('+') or l.startswith('+++'): continue
    t=l[1:]
    found=[w for w in W if re.search(r'(?<![A-Za-z])'+re.escape(w)+r'(?![A-Za-z])', t, 0 if w in ('PC','Windows','Terminal') else re.I)]
    if found:
        for w in found: hits[w]+=1
        out.append((cur,found,t.strip()))
print({k:v for k,v in hits.items()}); print('lines with a word:',len(out))
open(Q+'/logs/wsweep_lines.txt','w').write('\n'.join(f'{c}\t{",".join(f)}\t{t}' for c,f,t in out))
if '--control' in sys.argv: print('control line found:', any('a planted line' in t for c,f,t in out))
