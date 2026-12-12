"""Cell (E), second seat: overlap of the lane's heavy runs; its results against the named tests; the before-prints against the helpers. Reads the lane's .log files only."""
import re, os, datetime as dt
L='/private/tmp/an3-92c065/logs/'; P=lambda s:dt.datetime.strptime(s[:19],'%Y-%m-%d %H:%M:%S')
D=re.compile(r'^20\d\d-\d\d-\d\d \d\d:\d\d:\d\d AEDT$')
def rd(n): return open(L+n+'.log','rb').read().decode('utf-8','replace')
def span(n): d=[l for l in rd(n).splitlines() if D.match(l)]; return P(d[0]),P(d[-1])
H=['item1-fmt','item1-fmtcheck','item1-clippy','root','clean','bm1b','bm3','item3-fmtcheck','n3-build','n3-fmt','n3-clippy','n3-root','n3-test']
s=sorted((*span(n),n) for n in H); bad=[(a[2],b[2]) for a,b in zip(s,s[1:]) if b[0]<a[1]]
print('heavy and cargo runs',len(s),'| overlapping:',bad,'| control (a run moved back 30 s) reported:',any(b[0]-dt.timedelta(seconds=30)<a[1] for a,b in zip(s,s[1:])))
for a,b,n in s:
    t=rd(n); fin=re.findall(r'Finished .*? in ([0-9.ms ]+)',t); pn=re.findall(r'panicked at (\S+):$',t,re.M); r=re.findall(r'test result: \w+\. (\d+) passed; (\d+) failed',t)
    print(f'{n}: {a:%H:%M:%S} to {b:%H:%M:%S} {(b-a).seconds} s | Finished in {fin} | result lines {len(r)} passed {sum(int(x[0]) for x in r)} failed {sum(int(x[1]) for x in r)} | panics {pn}')
for m in('bm1b','bm3'):
    x,h,y=span(f'trees-{m}-before'),span(f'mutant-{m}'),span(f'trees-{m}-after'); st=os.stat(L+f'trees-{m}-before.log'); sh=os.stat(L+f'mutant-{m}.log')
    print(m,'before-print ended',x[1].time(),'changed',dt.datetime.fromtimestamp(st.st_mtime).time(),'| helper log born',dt.datetime.fromtimestamp(sh.st_birthtime).time(),'began',h[0].time(),'| before helper:',x[1]<h[0] and st.st_mtime<sh.st_birthtime,'| after-print',y[0].time())
    print('   ',[l[:60] for l in rd(f'trees-{m}-before').splitlines() if l.startswith(('differs','paths'))],'->',[l for l in rd(f'trees-{m}-after').splitlines() if l.startswith('differs')])
