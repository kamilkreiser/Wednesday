import re,sys
def load(p):
    cur=None; out=[]; summ=0
    for l in open(p):
        m=re.match(r'\s+Running (.+?) \((.+)\)',l)
        if m: cur=m.group(1); continue
        m=re.match(r'\s+Doc-tests (\S+)',l)
        if m: cur='doc '+m.group(1); continue
        m=re.match(r'(.+): (test|bench)$',l.rstrip('\n'))
        if m: out.append((cur,m.group(1)))
        m=re.match(r'(\d+) tests?, (\d+) benchmarks?',l)
        if m: summ+=int(m.group(1))
    return out,summ
a,sa=load(sys.argv[1]); b,sb=load(sys.argv[2])
print('prev',len(a),'set',len(set(a)),'sum-lines',sa,'| head',len(b),'set',len(set(b)),'sum-lines',sb,'| equal',sorted(a)==sorted(b),'| removed',sorted(set(a)-set(b)),'added',sorted(set(b)-set(a)),'| unnamed binary',sum(1 for c,_ in a+b if c is None))
c=list(b); c[7]=(c[7][0],c[7][1]+'_x'); print('control (one name edited in a copy): equal',sorted(a)==sorted(c),'removed',sorted(set(a)-set(c)),'added',sorted(set(c)-set(a)))
