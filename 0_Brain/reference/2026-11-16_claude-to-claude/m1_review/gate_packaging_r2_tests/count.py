import sys,os,stat
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from listing import kind_of
top=sys.argv[1]; needles=sys.argv[2:]
progs=[]
for d,dn,fn in os.walk(top,followlinks=False):
    for n in fn:
        full=os.path.join(d,n); st=os.lstat(full)
        if stat.S_ISREG(st.st_mode):
            with open(full,'rb') as f: h=f.read(4)
            if h in (b'\xcf\xfa\xed\xfe',b'\xce\xfa\xed\xfe',b'\xca\xfe\xba\xbe'): progs.append(full)
progs.sort(); print('Mach-O files:',[os.path.relpath(p,top) for p in progs], 'kind_of:',[kind_of(p,os.lstat(p)) for p in progs])
for p in progs:
    b=open(p,'rb').read()
    print(os.path.relpath(p,top), ' '.join(f'n{i+1}={b.count(x.encode())}' for i,x in enumerate(needles)))
