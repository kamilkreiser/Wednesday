import sys,re
def parse(p):
    out=set(); cur=None
    for l in open(p,errors='replace'):
        m=re.match(r'\s+Running (.+?) \((.+)\)$',l)
        if m:
            src=m.group(1); bn=m.group(2).split('/')[-1]; bn=re.sub(r'-[0-9a-f]{16}$','',bn); cur=f'{bn}[{src}]'; continue
        m=re.match(r'\s+Doc-tests (\S+)',l)
        if m: cur='doc:'+m.group(1); continue
        m=re.match(r'(.+): (test|benchmark)$',l.strip())
        if m and cur: out.add(cur+'::'+m.group(1))
    return out
b=parse(sys.argv[1]); h=parse(sys.argv[2])
print('base',len(b),'head',len(h)); print('GONE:',sorted(b-h)); print('NEW:',sorted(h-b))
