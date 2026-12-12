# usage: mut.py <name> ; trees made from git archive of H beforehand
import sys,re
Q='/private/tmp/qdl2-58ef160/'; E1='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_daemon_leftovers_tests/M/'
n=sys.argv[1]; cd='crates/coagent-daemon/src/'
def edits():
    if n[0]=='x':
        f=None; hs=[]
        for l in open(E1+n+'.diff').read().split('\n'):
            if l.startswith('--- ') : continue
            if l.startswith('+++ '): f=re.search(r'(crates/[^\t]+)',l).group(1); continue
            if l.startswith('@@'): hs.append([f,'','',]); continue
            if hs and l[:1] in (' ','-','+') and l:
                if l[0] in ' -': hs[-1][1]+=l[1:]+'\n'
                if l[0] in ' +': hs[-1][2]+=l[1:]+'\n'
        return hs
    e,r=cd+'engine.rs',cd+'relay_child.rs'
    F='            self.ensure_own_relay(false).await;\n'; T=F.replace('false','true')
    if n=='y1': a='        if self.own_relay_wanted() && self.relay_retry.due(now()) {\n'; return [[e,a+F,a+T]]
    if n=='y3': a='            self.end_relay_life(SlotEvent::ExitedInSession);\n'; return [[e,a+F,a+T]]
    if n=='y2':
        i=' '*20
        k=i+'if relay_stopped {\n'+i+'    kill_pid(relay_pid).await;\n'+i+'}\n'
        g=i+'if killed {\n'+i+'    let _ = child.start_kill();\n'+i+'    let _ = child.wait().await;\n'+i+'}\n'
        return [[r,k+g,g+k]]
for f,o,w in edits():
    base=open(Q+'h/'+f,encoding='utf-8').read(); p=Q+n+'/'+f; s=open(p,encoding='utf-8').read()
    c=base.count(o); assert c==1 and s.count(o)==1,(f,c,s.count(o))
    s2=s.replace(o,w); d=s2.count(w); assert d==1,d
    open(p,'w',encoding='utf-8').write(s2); print(n,f,'old side lines',o.count('\n'),'count before',c,'new after',d)
