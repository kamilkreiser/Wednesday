import json,os,re,shutil,subprocess,sys,hashlib
rows=json.load(open(sys.argv[1]))["rows"]; tree=sys.argv[2]; logs=sys.argv[3]; os.makedirs(logs,exist_ok=True)
ok=0; und=0
for name,suite,path,old,new,exp in rows:
    p=os.path.join(tree,path); before=open(p,'rb').read(); s=before.decode('utf-8')
    assert s.count(old)==1,(name,s.count(old))
    open(p,'wb').write(s.replace(old,new).encode('utf-8'))
    try:
        r=subprocess.run([sys.executable,'-I','-B','-m','unittest','discover','-s',os.path.join(tree,'build','tests')],capture_output=True,text=True,timeout=300)
        out=r.stdout+r.stderr
    finally:
        open(p,'wb').write(before)
    open(os.path.join(logs,'mu-%s.log'%name),'w').write(out)
    red=sorted(set(re.findall(r'^(?:FAIL|ERROR): (test_\w+)',out,re.M)))
    ran=re.findall(r'^Ran (\d+) tests',out,re.M)
    expd=sorted(exp.split()); match=red==expd; eq=open(p,'rb').read()==before
    ok+=match; und+=eq
    gl=[l for l in out.splitlines() if l.startswith('AssertionError') or 'GUARD:' in l][:2]
    print('MUTANT %s | Ran %s | red %s | expected %s %s | undone equal %s'%(name,','.join(ran),' '.join(red) or '-',' '.join(expd),'MATCH' if match else 'DIFFER',eq))
print('MUTANTS: %d of %d MATCH, %d of %d undone equal'%(ok,len(rows),und,len(rows)))
