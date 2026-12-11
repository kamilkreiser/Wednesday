import subprocess, re, sys
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='75805f2e4ebb969293b82d665b25787116ed7f4c'; D='82617aeec08413eade5180d3596ca2eebd44e22b'
def git(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True).stdout
def show(rev,p): return git('show',f'{rev}:{p}')
def diff0(p): return git('diff','-U0',D,H,'--',p)
def lines(d,c): return [l[1:] for l in d.splitlines() if l.startswith(c) and not l.startswith(c*3)]
out=[]
# Cargo.toml
d=diff0('crates/coagent-policy/Cargo.toml'); minus=lines(d,'-'); plus=lines(d,'+')
bad=[l for l in plus if not (re.fullmatch(r'red_[a-z0-9_]+ = \[\]',l) or l.startswith('#'))]
dc=show(D,'crates/coagent-policy/Cargo.toml').splitlines(); lastred=max(i for i,l in enumerate(dc) if re.match(r'red_\w+ = \[\]',l))+1
hunkstart=[int(m.group(1)) for m in re.finditer(r'^@@ -(\d+)',d,re.M)]
print('Cargo.toml: minus',len(minus),'plus',len(plus),'bad plus',bad,'| last red feature at D line',lastred,'| hunk inserts after D line',hunkstart)
# red-controls rows
def rows(t):
    L=t.splitlines(); s=L.index('CONTROLS=('); e=next(i for i in range(s,len(L)) if L[i]==')'); return L[s+1:e]
rd=rows(show(D,'crates/coagent-policy/red-controls.sh')); rh=rows(show(H,'crates/coagent-policy/red-controls.sh'))
print('rows D',len(rd),'H',len(rh),'| base rows identical+in order at head start:',rh[:len(rd)]==rd,'| appended block:',[r.split()[0].strip('"') for r in rh[len(rd):]])
def rowcheck(rd,rh): return rh[:len(rd)]==rd
mv=rd[:]; mv[0],mv[1]=mv[1],mv[0]; print('control (one base row moved) detected:', not rowcheck(rd, mv+rh[len(rd):]))
dr=diff0('crates/coagent-policy/red-controls.sh'); print('red-controls minus lines:',lines(dr,'-')); print('red-controls plus outside rows:',[l for l in lines(dr,'+') if not l.startswith('  "red_')])
# t19 / t25 / t29
for f in ['t19_strict','t25_owner_allow','t29_free_text','t22_bypass_allows']:
    d=diff0(f'crates/coagent-policy/tests/{f}.rs'); print(f,'minus',lines(d,'-'),'\n   plus',lines(d,'+'))
# t29 comment-only classifier with control
def comment_only(ls): return all(l.strip().startswith('//') for l in ls)
d=diff0('crates/coagent-policy/tests/t29_free_text.rs'); print('t29 comment-only:',comment_only(lines(d,'-')+lines(d,'+')),'| control planted code line flagged:', not comment_only(lines(d,'+')+['    let x = 1;']))
# BACKLOG prefix
b0=subprocess.run(['git','-C',R,'show',f'{D}:BACKLOG.md'],capture_output=True).stdout; b1=subprocess.run(['git','-C',R,'show',f'{H}:BACKLOG.md'],capture_output=True).stdout
print('BACKLOG D prefix of H:',b1.startswith(b0),len(b0),len(b1)); fl=bytearray(b0); fl[1000]^=1; print('control flipped byte detected:', not b1.startswith(bytes(fl)))
# whole diff: unsafe, pub, std::process/net/fs
full=git('diff',D,H); cur=None; pubs=[]; uns=[]; stds=[]
for l in full.splitlines():
    if l.startswith('+++ '): cur=l[6:]; continue
    if l.startswith('+') and not l.startswith('+++'):
        t=l[1:]
        if re.search(r'\bunsafe\b',t): uns.append((cur,t))
        if cur and cur.startswith('crates/') and '/src/' in cur and re.match(r'\s*pub(\(.*?\))?\s',t): pubs.append((cur,t))
        if cur and cur.startswith('crates/') and re.search(r'std::(process|net|fs)',t): stds.append((cur,t.strip()))
print('unsafe added:',uns); print('pub lines added in src:',pubs); print('std::process/net/fs added:',stds)
ctl=full+'\n+++ b/crates/coagent-policy/src/x.rs\n+pub fn planted() {}\n'
print('control planted pub fn found:', any(re.match(r'\s*pub(\(.*?\))?\s',l[1:]) for l in ctl.splitlines()[-1:]))
# variants added to pub enum: in known.rs plus lines that look like a variant
d=diff0('crates/coagent-policy/src/known.rs'); print('known.rs minus',lines(d,'-')); print('known.rs plus',[l for l in lines(d,'+') if not l.strip().startswith('///')])
