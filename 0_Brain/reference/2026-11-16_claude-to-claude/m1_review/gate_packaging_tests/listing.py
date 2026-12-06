import os,sys,stat,hashlib,json
def kind_of(full,st):
    m=st.st_mode
    if stat.S_ISLNK(m): return 'link'
    if stat.S_ISDIR(m): return 'dir'
    if stat.S_ISREG(m):
        with open(full,'rb') as f: h=f.read(16)
        if len(h)>=16 and h[:4]==b'\xcf\xfa\xed\xfe' and int.from_bytes(h[4:8],'little')==0x0100000c and int.from_bytes(h[12:16],'little')==2 and stat.S_IMODE(m)==0o755: return 'exec'
        return 'file'
    return 'other'
def listing(top):
    out=[]
    for d,dn,fn in os.walk(top,followlinks=False):
        for n in sorted(dn)+sorted(fn):
            full=os.path.join(d,n); st=os.lstat(full); rel=os.path.relpath(full,top)
            k=kind_of(full,st); e={'path':rel,'type':k,'mode':oct(stat.S_IMODE(st.st_mode))}
            if stat.S_ISREG(st.st_mode):
                e['size']=st.st_size; e['sha256']=hashlib.sha256(open(full,'rb').read()).hexdigest()
            if stat.S_ISLNK(st.st_mode): e['target']=os.readlink(full)
            out.append(e)
    return sorted(out,key=lambda e:e['path'])
def compare(lst,closed):
    got={(e['type'],e['path']) for e in lst}; want=set(closed); lines=[]
    for k,p in sorted(got-want): lines.append(f'extra: {k} {p}')
    for k,p in sorted(want-got): lines.append(f'missing: {k} {p}')
    for e in lst:
        if e['type']=='exec' and e['mode']!='0o755': lines.append(f"badmode: {e['path']} {e['mode']}")
        if e['type'] in ('link','other'): lines.append(f"forbidden: {e['type']} {e['path']}")
    return lines
if __name__=='__main__':
    top,exp,out=sys.argv[1:4]
    lst=listing(top); json.dump(lst,open(out,'w'),indent=1)
    closed=[tuple(l.split(None,1)) for l in open(exp).read().splitlines() if l.strip() and not l.lstrip().startswith('#')]
    for e in lst: print(e['type'],e['mode'],e.get('size','-'),e.get('sha256','-'),e.get('target',''),e['path'],sep='\t')
    r=compare(lst,closed); print('\n'.join(r) if r else 'COMPARE: equal to the closed list')
    # control: plant one extra, drop one program
    ctl=[e for e in lst if e['path']!='Contents/MacOS/coagent-hook']+[{'path':'Contents/MacOS/planted','type':'exec','mode':'0o755'}]
    print('CONTROL:',compare(ctl,closed))
