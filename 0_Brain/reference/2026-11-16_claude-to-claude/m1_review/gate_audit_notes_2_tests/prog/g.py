"""(G) merge readiness by read verbs only. usage: g.py <MG sha>"""
import subprocess,sys
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031';M='1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac';MG=sys.argv[1]
def g(*a):
    r=subprocess.run(['git','-C',R,*a],capture_output=True); return r.returncode,r.stdout.decode().strip()
print('MG',MG,'M moved',MG!=M,'| cat-file',g('cat-file','-t',MG),'| N ancestor of MG rc',g('merge-base','--is-ancestor',N,MG)[0],'| M ancestor of MG rc',g('merge-base','--is-ancestor',M,MG)[0])
a=set(g('diff','--name-only',M,MG)[1].split('\n'));b=set(g('diff','--name-only',M,N)[1].split('\n'))
print('paths M..MG',len(a),'M..N',len(b),'both',sorted(a&b)); print('M..MG commits',g('rev-list','--count',f'{M}..{MG}')[1]); print('M..MG paths:'); print('\n'.join('  '+x for x in sorted(a)))
for p in ['crates/coagent-'+x for x in 'audit audit-host daemon roster crypto proto cli relay'.split()]+['apps','Cargo.lock','Cargo.toml','rust-toolchain.toml','scripts/env.sh','scripts/red-controls-audit.sh','docs/AUDIT.md']:
    x=g('rev-parse',f'{M}:{p}')[1];y=g('rev-parse',f'{MG}:{p}')[1]; print(f'{p}: {"equal" if x==y else "CHANGED"} {x[:8]} {y[:8]}')
new=set(g('ls-tree','--name-only',MG,'crates/')[1].split('\n'))-set(g('ls-tree','--name-only',M,'crates/')[1].split('\n')); print('new crates in MG',new)
for f in sorted(a&b):
    for x,y in((M,MG),(M,N)): print(f,x[:7],y[:7],[l for l in g('diff','-U0',x,y,'--',f)[1].split('\n') if l.startswith('@@')][-4:],g('diff','--numstat',x,y,'--',f)[1])
