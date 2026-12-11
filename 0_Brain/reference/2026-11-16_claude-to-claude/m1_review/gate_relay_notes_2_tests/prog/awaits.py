# classify every .await in rn_slow_reader.rs: python3 -B -I awaits.py <file>
import sys,re
src=open(sys.argv[1]).read()
lines=src.split('\n')
def lineno(i): return src.count('\n',0,i)+1
# find enclosing call: walk back from .await position to find the expression start; examine the
# innermost open paren call name containing the position, and the token right before .await.
res=[]
for m in re.finditer(r'\.await',src):
    i=m.start()
    # find the stack of unclosed '(' before i within the current statement (scan back to ';' or '{' at depth 0)
    depth=0; j=i-1; encl=[]
    while j>=0:
        c=src[j]
        if c==')': depth+=1
        elif c=='(':
            if depth==0:
                k=j-1
                while k>=0 and (src[k].isalnum() or src[k] in '_:!.'): k-=1
                encl.append(src[k+1:j])
            else: depth-=1
        elif c in ';{}' and depth==0: break
        j-=1
    # the expression directly awaited: text between statement start and .await
    stmt=src[j+1:i].strip()
    cls='other'
    if stmt.startswith('bounded_setup(') or re.search(r'(^|[=\s(])bounded_setup\(',stmt) and stmt.rstrip().endswith(')') and 'bounded_setup(' in stmt.split('=')[-1].strip()[:14]: cls='bounded_setup (30 s)'
    last=stmt.split('=')[-1].strip()
    for pfx,c in (('bounded_setup(','bounded_setup (30 s)'),('bounded(','bounded (10 s)'),('SERIAL.lock(','the lock'),('start(','relay start'),('relay.shutdown(','relay shutdown')):
        if last.startswith(pfx) or re.match(r'^(let\s+(mut\s+)?\w+\s*=\s*)?'+re.escape(pfx), stmt): cls=c; break
    if encl and cls=='other':
        cls='other (inside '+','.join(encl)+')'
    res.append((lineno(i), cls, ' '.join(lines[lineno(i)-1].split())[:110]))
for r in res: print('%4d | %-24s | %s'%r)
from collections import Counter
print(Counter(c for _,c,_ in res))
