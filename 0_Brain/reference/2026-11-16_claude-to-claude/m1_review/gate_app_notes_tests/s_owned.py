import subprocess, re, sys
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='6c2db79743a91bd9483d8204f16cd0c192c45782';M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c';Z='00e5f6302abd7ba697e7ce9a24ba608500061cb7'
S='apps/desktop/src-tauri/'
OWN=[(S+'src/service/','service/**'),(S+'src/launch/','launch/**'),('=apps/desktop/ui/claude.js','ui/claude.js'),
('=apps/desktop/README.md','README.md'),(S+'tests/sv_','tests/sv_*'),(S+'tests/ln_','tests/ln_*'),
('=BACKLOG.md','BACKLOG append only'),('=docs/M0-OUTCOMES.md','M0-OUTCOMES append only'),
('='+S+'windows/hooks.nsh','R9 (1)'),('='+S+'tests/pk_nsis_hooks.rs','R9 (2)')]
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True,check=True).stdout
def mark(p):
    for k,c in OWN:
        if (k[0]=='=' and p==k[1:]) or (k[0]!='=' and p.startswith(k)): return c
    return None
def names(a,b): return git('diff','--name-only',a,b).split()
if __name__=='__main__':
    n=names(M,H); print(len(n),'paths')
    for l in git('diff','--numstat',M,H).splitlines():
        a,d,p=l.split('\t'); print(f'  +{a} -{d} {p}: '+('OWNED ('+mark(p)+')' if mark(p) else 'OUTSIDE'))
    print('outside M..H:',[p for p in n if not mark(p)])
    c=[p for p in names(D,Z) if not mark(p)]; print('control outside D..Z:',len(c)); print('\n'.join('  '+x for x in c))
