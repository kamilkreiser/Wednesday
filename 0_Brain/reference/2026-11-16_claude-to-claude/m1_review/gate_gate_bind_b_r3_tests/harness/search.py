"""whole-record search. usage: search.py addmap.json outfile name=regex ..."""
import os, re, sys, json, glob, subprocess, time
F='/Volumes/Laptop-DEV/FRIDAY'; C=F+'/0_Brain/reference/2026-11-16_claude-to-claude'; P='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
B=F+'/2_Project_Files/friday/briefs_drafts'
m=json.load(open(sys.argv[1]))
files={}
files['status']=sorted(glob.glob(glob.escape(P+'/5_Project_History')+'/STATUS_*.md'))
ref=[]
for d,_,fs in os.walk(C):
    if 'gate_gate_bind_b_r3_tests' in d: continue
    ref+= [d+'/'+x for x in fs if not x.startswith('gate_GATE_BIND_B_R3')]
files['ref']=sorted(ref)
files['briefs']=sorted(B+'/'+x for x in os.listdir(B) if 'coagent' in x.lower() and os.path.isfile(B+'/'+x) and 'QA-GATE-BIND-B-R3' not in x)
files['extra']=[P+'/1_Project_Definition/CLARIFICATIONS.md',P+'/1_Project_Definition/DESIGN_POINTER.md',P+'/5_Project_History/history.md']
texts=[]; unread=[]; seen=set()
for scope,l in files.items():
    for p in l:
        if p.endswith('STATUS_QA_GATE_BIND_B_R3.md'): continue
        try:
            if p.endswith('.pdf'): t=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,check=True).stdout.decode('utf-8','replace')
            else: t=open(p,'rb').read().decode('utf-8','replace')
        except Exception as e: unread.append((p,str(e))); continue
        lines=t.split('\n')
        if p.endswith('/STATUS_GATE_BIND_B.md'): lines=lines[:239]   # seat's ADDENDUM 3 held back until after this search
        rel=os.path.relpath(p,F) if p.startswith(F) else os.path.relpath(p,P)
        a=m.get(rel)
        when=(a[1][:16]+' '+a[0]) if a else ('mtime '+time.strftime('%Y-%m-%dT%H:%M',time.localtime(os.path.getmtime(p))))
        texts.append((scope,rel,when,lines))
out=open(sys.argv[2],'w')
print('files read per scope:',{k:len(v) for k,v in files.items()},'unread',unread,file=out)
for spec in sys.argv[3:]:
    name,rx=spec.split('=',1); r=re.compile(rx,re.I)
    hits=[]
    for scope,rel,when,lines in texts:
        for i,l in enumerate(lines):
            x=r.search(l)
            if x:
                s=max(0,x.start()-110)
                hits.append((when.replace('mtime ',''),scope,rel,i+1,when,l[s:x.end()+130]))
        # phrase wrapped over two lines
        for i in range(len(lines)-1):
            j=lines[i].rstrip()+' '+lines[i+1].lstrip()
            if r.search(j) and not r.search(lines[i]) and not r.search(lines[i+1]):
                hits.append((when.replace('mtime ',''),scope,rel,i+1,when,'[wrapped] '+j[:240]))
    hits.sort()
    print('\n=== %s /%s/ : %d hits in %d files'%(name,rx,len(hits),len({h[2] for h in hits})),file=out)
    fseen=[]
    for h in hits:
        if h[2] not in fseen: fseen.append(h[2])
    print(' files by adding date:',file=out)
    for f in fseen[:60]:
        hh=[h for h in hits if h[2]==f]
        print('  %s  [%s] %s  (lines %s)'%(hh[0][4],hh[0][1],f,','.join(str(h[3]) for h in hh[:12])),file=out)
    print(' earliest lines:',file=out)
    for h in hits[:30]: print('  %s %s:%d  %s'%(h[4],h[2],h[3],h[5].strip()),file=out)
