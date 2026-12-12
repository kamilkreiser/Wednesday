import re,subprocess
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031';X='7cacbcfd41d53a6f151aad16a73a9f774667f0a1'
a5=open('/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_AUDIT-NOTES_ADDENDUM-5_fix-round-after-no-go.md').read()
d=subprocess.run(['git','-C',R,'diff','-U0',X,N],capture_output=True,check=True).stdout.decode().split('\n')
cur=None;n=0
for l in d:
    if l.startswith('+++ '): cur=l[6:].split('/')[-1]
    elif l.startswith('@@'): n=int(re.search(r'\+(\d+)',l)[1])
    elif l.startswith('+'):
        t=l[1:]; who='a5' if t.strip() and t in a5 else 'lane'
        com=cur.endswith('.md') or re.match(r'\s*//',t)
        ab=re.findall(r'\b(never|every|only|always|nothing|all|no|none)\b',t,re.I)
        if (com and who=='lane') or ab: print(f'{cur}:{n} [{who}] {ab if ab else ""} {t.strip()[:190]}')
        n+=1
t='on a line holding `htpasswd` with a lower-case `b`'; print('control',t in a5,t.replace('h','H',1) in a5)
