"""Evidence copies, the manifest, the verdict. Run once; refuses to write over a file."""
import hashlib, os, re, subprocess, pwd
Q='/private/tmp/qa2n'; REV='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review'; E=REV+'/gate_app_notes_2_tests'; V=REV+'/gate_APP_NOTES_2_verdict.md'
assert os.listdir(E)==[] and open(V).read().strip()=='IN PROGRESS'
user=pwd.getpwuid(os.getuid()).pw_name.encode(); host=subprocess.run(['hostname','-s'],capture_output=True).stdout.strip()
MK=re.compile(rb'^(<<<<<<<|=======$|>>>>>>>)',re.M); BAN=('merge','push','start','deploy','continue','resume','archive','begin','proceed')
hx=lambda d:'\n'.join(d.hex()[i:i+64] for i in range(0,2*len(d),64))+'\n'
src=[(f'{Q}/logs/{f}',f) for f in sorted(os.listdir(Q+'/logs'))]+[(f'{Q}/prog/{f}','s_'+f) for f in sorted(os.listdir(Q+'/prog')) if f not in('verdict_body.md','st_e.md','note0.md')]
src+=[(f'{Q}/lf/{f}','lf_'+f) for f in('emit.tsv','layout.tsv','rules.tsv','rules_want.tsv','expect_f.md')]+[(Q+'/list_n3.txt','list_n3.txt')]
hexed=[]; big=[]; sums=[]
for p,n in src:
    d=open(p,'rb').read(); assert not any(b in n.lower() for b in BAN),n
    if len(d)>5_000_000: big.append((n,len(d),hashlib.sha256(d).hexdigest())); continue
    ctl=any(c<9 for c in d)
    if not n.endswith('.hex') and (user in d or host.lower() in d.lower() or MK.search(d) or ctl):
        hexed.append((n,'user or host name' if user in d or host.lower() in d.lower() else 'marker or control bytes',hashlib.sha256(d).hexdigest())); n+='.hex'; d=hx(d).encode()
    if n.endswith('.hex') and n=='g_conflicted_BACKLOG.hex':
        raw=bytes.fromhex(d.decode()); hexed.append((n,'git conflict markers',hashlib.sha256(raw).hexdigest()))
    with open(f'{E}/{n}','xb') as f: f.write(d)
open(E+'/hex_sha256.txt','x').write('sha256 of the raw bytes of each file stored as hex\n'+''.join(f'{h}  {n}  ({w})\n' for n,w,h in hexed))
body=open(Q+'/prog/verdict_body.md',encoding='utf-8').read(); du=subprocess.run(['du','-sh',Q],capture_output=True,text=True).stdout.split()[0]
n=len(os.listdir(E))
ev=f'''- `gate_app_notes_2_tests/`: {n} files and `MANIFEST.sha256`: the logs, the tables and the programs (`s_*`) of both seats. Over 5 MB: {"none" if not big else big}.
- Stored as `.hex`, with the sha256 of the raw bytes in `hex_sha256.txt`: '''+'; '.join(f'`{a}` ({b})' for a,b,_ in hexed)+f'''. The two planted controls of (N) stay in `Q/plant`.
- `Q` = `/private/tmp/qa2n`, {du}. A restart empties it. The evidence folder keeps the logs; the trees, targets and scratch folders would have to be made again, so (T1), (M), (L), (F) and the lock step would need a re-run to be seen again.'''
assert body.count('@@EVID@@')==1; body=body.replace('@@EVID@@',ev); assert '@@' not in body.replace('`@@','')
dash=open(REV+'/gate_APP_NOTES_verdict.md','rb').readline().decode().split('VERDICT: NO GO ')[1][0]; assert dash.encode()==b'\xe2\x80\x94'
line=f'VERDICT: GO WITH NOTES {dash} head e87103bedca836c86cdde01270a19e0cfeabe861'
open(V,'w',encoding='utf-8').write(line+'\n'+body)
with open(E+'/MANIFEST.sha256','x') as f:
    for x in sorted(os.listdir(E)):
        if x!='MANIFEST.sha256': f.write(hashlib.sha256(open(f'{E}/{x}','rb').read()).hexdigest()+'  '+x+'\n')
print(line); print('files',n,'hexed',[(a,b) for a,b,_ in hexed],'big',big)
