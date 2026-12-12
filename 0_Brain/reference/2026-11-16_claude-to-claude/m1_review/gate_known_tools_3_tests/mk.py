import ast,subprocess,os,hashlib
Q='/private/tmp/qk3n';R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files';N='1fb59430a3971eb89b3d11d5f7149a6f7dd6201f'
A='crates/coagent-policy/src/action.rs';T='crates/coagent-policy/tests/t30_own_inbox_tools.rs'
E='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_known_tools_2_tests/bin/mk_mut.py'
env={};M2={}
for n in ast.parse(open(E).read()).body:
    if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant): env[n.targets[0].id]=n.value.value
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='M':
        for k,v in zip(n.value.keys,n.value.values):
            if k.value in('y2','y1','yg','y3'): M2[k.value]=tuple(env[e.id] if isinstance(e,ast.Name) else e.value for e in v.elts)
g="            if part.contains(['\\\\', '[', ']', '{', '}']) {\n"
f='.find(|c| !c.is_empty() && *c != "." && *c != "..")?;'
mu={'yw':(A,*M2['y2']),'yd':(A,*M2['y1']),'yg':(A,*M2['yg']),'y3':(A,*M2['y3']),
 'y2':(A,g,"            if part.contains(['[', ']', '{', '}']) {\n"),
 'sl':(T,'for g in &CREDENTIAL_GLOBS[..15] {','for g in &CREDENTIAL_GLOBS[..13] {'),
 'z1':(A,f,'.find(|c| !c.is_empty() && *c != "..")?;'),
 'z2':(A,g,"            if part.contains(['{', '}']) || glob.contains(['\\\\', '[', ']']) {\n"),
 'z3':(A,'const FREE_TEXT_CHECK_CHARS: usize = MAX_FREE_TEXT_CHARS;','const FREE_TEXT_CHECK_CHARS: usize = MAX_FREE_TEXT_CHARS - 1;')}
h=lambda s:hashlib.sha256(s.encode()).hexdigest()[:12]
for k,(p,a,b) in mu.items():
    s=open(f'{Q}/n/{p}').read();d=f'{Q}/{k}';os.mkdir(d)
    subprocess.run(f"git -C '{R}' archive {N} | tar -x -C {d}",shell=True,check=True)
    t=s.replace(a,b,1);open(f'{d}/{p}','w').write(t)
    print('=====',k,'old',h(a),'new',h(b),'count old in n',s.count(a),'| after old',t.count(a),'new',t.count(b) if b else '-', '| absent control',s.count('QK3-ABSENT'))
    print(subprocess.run(['diff','-r','--no-dereference',f'{Q}/n',d],capture_output=True,text=True).stdout)
