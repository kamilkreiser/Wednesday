"""(W) absolute words in added lines and who wrote each; (E) my seconds per step."""
import re,subprocess,datetime
Q='/private/tmp/qn2/'; R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
A5=open('/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_AUDIT-NOTES_ADDENDUM-5_fix-round-after-no-go.md').read()
X='7cacbcfd41d53a6f151aad16a73a9f774667f0a1';N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031'
d=subprocess.run(['git','-C',R,'diff','-U0',X,N],capture_output=True,check=True).stdout.decode()
f='';n=0;add=[]
for l in d.split('\n'):
    if l.startswith('+++'): f=l[6:]
    elif l.startswith('@@'): n=int(re.search(r'\+(\d+)',l)[1])
    elif l.startswith('+'): add.append((f,n,l[1:])); n+=1
print('added lines',len(add))
W=re.compile(r'\b(never|every|only|always|nothing|all|no)\b',re.I); assert W.search('every x') and W.search('    Every x')
for f,n,t in add:
    prose= f.endswith('.md') or t.strip().startswith('//') or ('"' in t and 'assert' not in t and 'setup' in t)
    if prose and W.search(t):
        print(f'{f.split("/")[-1]}:{n} | fix order text: {t in A5} | {[m[0] for m in W.finditer(t)]} | {t.strip()[:210]}')
for f,n,t in add:
    if f.endswith('.rs') and t.strip().startswith('//'): print('COMMENT',f.split('/')[-1],n,'in a5',t.strip('/ ') in A5,'|',t.strip())
T=lambda s: [datetime.datetime.strptime(x,'%H:%M:%S') for x in re.findall(r'^\w{3} .*?(\d\d:\d\d:\d\d) AEDT 2026$|^\w{3} \d+ \w{3} \d{4} (\d\d:\d\d:\d\d) AEDT$',s,re.M)]
s=open(Q+'suite.log').read(); prev=None
for l in s.split('\n'):
    m=re.match(r'^\w{3} \d+ \w{3} \d{4} (\d\d:\d\d:\d\d) AEDT$',l)
    if m:
        t=datetime.datetime.strptime(m[1],'%H:%M:%S')
        if prev: print('suite step',step,(t-prev).seconds,'s')
        prev=t
    if l.startswith('STEP'): step=l
import glob
for g in sorted(glob.glob(Q+'mut_*.log'))+[Q+x for x in('t_n_norun.log','t_t_norun.log','t_pt_norun.log','rd_rn.log','blind_build_n.log','r_hand.log')]:
    u=open(g).read(); print(g.split('/')[-1],'Compiling',len(re.findall(r'^\s+Compiling',u,re.M)),'Finished',re.findall(r'Finished .* in (.*)',u)[:2])
