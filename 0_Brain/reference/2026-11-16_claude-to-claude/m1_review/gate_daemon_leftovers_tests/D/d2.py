import subprocess, re
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='cf0e2bea9e9359dad177ee15093d2430eed1ba01'; D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'
def g(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout.decode()
def show(s,p): return g('show',f'{s}:{p}').splitlines()
def subseq(base, head):
    # base lines kept in order in head; return list of head indices that are NOT matched (added)
    i=0; added=[]
    for j,l in enumerate(head):
        if i<len(base) and l==base[i]: i+=1
        else: added.append(j)
    return i==len(base), added
def blocks(idx):
    b=[]
    for j in idx:
        if b and j==b[-1][1]+1: b[-1][1]=j
        else: b.append([j,j])
    return b
# build.rs
for (name,p) in [('build.rs','crates/coagent-daemon/build.rs'),('red','scripts/red-controls-daemon.sh')]:
    base=show(D,p); head=show(H,p); ok,add=subseq(base,head); bl=blocks(add)
    print(f'[5] {name}: base lines kept in order {ok} ({len(base)}); added {len(add)} lines in blocks {[(a+1,b+1) for a,b in bl]}; line after block: {head[bl[-1][1]+1]!r}')
    # control: move one base line
    b2=base[:]; b2.insert(50,b2.pop(10)); ok2,_=subseq(b2,head); print(f'[5c] {name} control (one base line moved) kept-in-order: {ok2}')
bh=show(H,'crates/coagent-daemon/build.rs')
s=[i for i,l in enumerate(bh) if l.startswith('const DN_RED')][0]; e=[i for i in range(s,len(bh)) if bh[i].startswith('];')][0]
print('[5] DN_RED spans', s+1, e+1)
names=[re.search(r'"(\w+)"',l).group(1) for l in bh[211:e] if re.search(r'^\s+"\w+",',l)]
print('[5] lane names (at end of DN_RED):', names, len(names))
rh=show(H,'scripts/red-controls-daemon.sh'); hfiles=set(g('ls-tree','-r','--name-only',H).split()); dfiles=set(g('ls-tree','-r','--name-only',D).split())
rows=[l for l in rh[317:334] if l.strip().startswith('"')]
for r in rows:
    f=r.strip().strip('"').split('|'); tf=f'crates/coagent-daemon/tests/{f[3]}.rs'
    print('[5] row', f[0]=='COAGENT_RED_DN', f[1] in names, tf in hfiles and tf not in dfiles, f[1], f[3], f[5])
print('[5] row comment line:', rh[317][:60])
print('[5] rows by program D/H:', sum(1 for l in show(D,'scripts/red-controls-daemon.sh') if l.startswith('  "COAGENT_RED')), sum(1 for l in rh if l.startswith('  "COAGENT_RED')))
# prefix files
for p in ['BACKLOG.md','docs/M0-OUTCOMES.md']:
    b=subprocess.run(['git','-C',R,'show',f'{D}:{p}'],capture_output=True).stdout; h=subprocess.run(['git','-C',R,'show',f'{H}:{p}'],capture_output=True).stdout
    bb=bytearray(b); bb[len(bb)//2]^=1
    print(f'[6] {p}: base {len(b)} head {len(h)} prefix {h.startswith(b)}; control flipped byte prefix {h.startswith(bytes(bb))}')
