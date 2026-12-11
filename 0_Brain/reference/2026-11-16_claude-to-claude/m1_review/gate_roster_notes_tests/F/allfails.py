import sys,runpy
ns=runpy.run_path(sys.argv[1],run_name='x'); cap={}
def rep(c,fails): cap['f']=fails; return 0
ns['main'].__globals__['report']=rep; ns['main'](sys.argv[2],sys.argv[3])
for f in cap['f']:
    k=f[1]; print(f[0],'::','|'.join(k) if isinstance(k,tuple) else k)
