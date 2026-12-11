import re,sys
for p in sys.argv[1:]:
    t=open(p,errors='replace').read().splitlines()
    comp=[l.strip() for l in t if 'Compiling coagent-roster' in l or 'Compiling coagent-proto' in l]
    fails=[l for l in t if re.match(r'^test .* \.\.\. FAILED$',l)]
    res=[l for l in t if l.startswith('test result')]
    tot=[0,0,0]
    for r in res:
        m=re.search(r'(\d+) passed; (\d+) failed; (\d+) ignored',r)
        for i in range(3): tot[i]+=int(m.group(i+1))
    run=None; cur={}
    for i,l in enumerate(t):
        m=re.match(r'\s+Running .*?\((.*?)\)',l)
        if m: run=m.group(1).split('/')[-1]
        m=re.match(r"thread '(.*?)' .*panicked at (.*)",l)
        if m:
            k=(run,m.group(1))
            if k not in cur: cur[k]=(m.group(2), t[i+1][:160] if i+1<len(t) else '')
    errs=[l for l in t if l.startswith('error')]
    print('==',p.split('/')[-1],'comp:',comp,'totals p/f/i',tot,'results',len(res),'errors',len(errs))
    for e in errs[:3]: print('  ERR',e)
    for f in fails: print('  FAIL',f)
    for k,v in cur.items(): print('  PANIC',k,v[0],'|',v[1])
