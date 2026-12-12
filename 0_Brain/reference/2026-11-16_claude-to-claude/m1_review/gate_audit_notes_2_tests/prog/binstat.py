import os,re,subprocess,time
A='/private/tmp/an5-a51b2c'; L=A+'/logs'
t=lambda x: time.strftime('%H:%M:%S',time.localtime(x))
hm=lambda s: s
for f in sorted(os.listdir(L), key=lambda f: os.stat(L+'/'+f).st_birthtime):
    s=open(L+'/'+f,errors='replace').read()
    run=re.findall(r'Running \S+ \((/[^)]+)\)',s)
    if not run: continue
    lb=os.stat(L+'/'+f)
    rows=[]; miss=0
    for r in run:
        try: st=os.stat(r); rows.append((st.st_birthtime,st.st_mtime,r))
        except OSError: miss+=1
    inside=sum(lb.st_birthtime-1<=b<=lb.st_mtime+1 for b,_,_ in rows)
    before=sum(b<lb.st_birthtime-1 for b,_,_ in rows); after=sum(b>lb.st_mtime+1 for b,_,_ in rows)
    print(f'{f}: log {t(lb.st_birthtime)}-{t(lb.st_mtime)}; Running {len(run)}, missing {miss}; born before/inside/after the run {before}/{inside}/{after};',
      'births', f'{t(min(b for b,_,_ in rows))}..{t(max(b for b,_,_ in rows))}' if rows else '-', 'mtimes', f'{t(min(m for _,m,_ in rows))}..{t(max(m for _,m,_ in rows))}' if rows else '-')
