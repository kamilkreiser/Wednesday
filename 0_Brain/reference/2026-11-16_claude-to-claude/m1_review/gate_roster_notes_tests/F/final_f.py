# final (F) placement per seed: qcmp_q6 failures, minus R2 lines placed by correction 2 (corr2_v1 rebuild)
import sys,subprocess,re
cmpr,c2,b,h=sys.argv[1:5]
fails=subprocess.run(['/usr/bin/python3','-I','-B','/private/tmp/qro-846fcbc/prog/allfails.py',cmpr,b,h],capture_output=True,text=True).stdout.strip().split('\n')
fails=[f for f in fails if f]
H=[l.split('|',5) for l in open(h).read().split('\n') if l]
r=subprocess.run(['/usr/bin/python3','-I','-B','-c',f'''
import runpy,sys
sys.argv=["corr2",{b!r},{h!r}]
import io,contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf): ns=runpy.run_path("{c2}",run_name="__main__")
print("\\n".join("|".join(ns["H"][i][:5]) for i,v in ns["results"].items() if v[0]=="i"))
'''],capture_output=True,text=True)
placed=set(r.stdout.strip().split('\n'))
c2p=[f for f in fails if f.startswith('R2 ::') and f.split(' :: ',1)[1] in placed]
rest=[f for f in fails if f not in c2p]
print('failures before corr2:',len(fails),'| placed by correction 2:',len(c2p),'| left (N3):',len(rest))
for f in rest[:10]: print('  N3?',f)
