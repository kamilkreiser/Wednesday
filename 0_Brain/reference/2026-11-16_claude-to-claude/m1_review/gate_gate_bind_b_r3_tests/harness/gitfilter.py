# Evidence copy of the history search: CoAgent commits only; other projects' commits are counted, not copied.
import re,sys,subprocess
want=re.compile(r'coagent|claude-to-claude|claude to claude',re.I)
out=[]; head=None; block=[]; dropped=0; project=False
def flush():
    global block,dropped
    if block:
        if project or any(want.search(x) for x in block): out.extend(x for i,x in enumerate(block) if project or i==0 or want.search(x))
        else: dropped+=1
    block=[]
def endsec():
    global dropped
    flush()
    if dropped: out.append('  (%d other-project commits among those listed are not copied)'%dropped)
    dropped=0
for l in open(sys.argv[1],encoding='utf-8').read().split('\n'):
    if l.startswith('==='): endsec(); out.append(l); project=l.endswith('2_Project_Files')
    elif l.startswith('@'): flush(); block=[l]
    elif l.startswith('    ') and block: block.append(l)
    else: flush(); out.append(l)
endsec(); open(sys.argv[2],'w').write('\n'.join(out)+'\n')
if len(sys.argv)>3:
    F='/Volumes/Laptop-DEV/FRIDAY'; o=[]
    for q,until in [(q,'2026-11-20T10:00:00+11:00') for q in ('requested by peer key','requested by','requested_by','requester','requested by peer kez')]+[(q,'2026-11-29T23:00:00+11:00') for q in ('literally true','takes no arguments','no arguments','takes no argumentz')]:
        r=subprocess.run(['git','--no-optional-locks','-C',F,'log','--all','--date=iso-strict','--format=@%h %ad %s','--name-only','--since=2026-11-16T00:00:00+11:00','--until='+until,'-S',q],capture_output=True,text=True,check=True).stdout
        blocks=[]
        for l in r.split('\n'):
            if l.startswith('@'): blocks.append([l])
            elif l and blocks: blocks[-1].append(l)
        o.append("=== -S '%s' FRIDAY 2026-11-16..%s: CoAgent commits"%(q,until))
        keep=[]
        for b in blocks:
            ps=[x for x in b[1:] if re.search(r'claude-to-claude|coagent',x,re.I)]
            if ps: keep.append((b[0].split(' ')[1],[b[0][:200]]+['    '+x for x in ps]))
        o.append('commits: %d'%len(keep))
        for _,b in sorted(keep): o.extend(b[:14])
    open(sys.argv[3],'w').write('\n'.join(o)+'\n')
