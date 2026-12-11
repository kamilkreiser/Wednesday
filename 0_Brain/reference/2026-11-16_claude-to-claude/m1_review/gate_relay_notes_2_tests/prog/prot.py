import sys,re,subprocess,hashlib
lb,R,H,D=sys.argv[1:5]
L=open(lb).read().split('\n')[185:201]
ent=[m.groups() for l in L for m in [re.match(r'^([0-9a-f]{64})  (\S+)$',l)] if m]
print('protected lines extracted:',len(ent))
def blob(sha,p): return subprocess.run(['git','-C',R,'show',f'{sha}:{p}'],capture_output=True,check=True).stdout
eq=0
for h,p in ent:
    ok=hashlib.sha256(blob(H,p)).hexdigest()==h; eq+=ok
    if not ok: print('DIFFER',p)
print('EQUAL',eq,'of',len(ent))
c=hashlib.sha256(blob(H,'crates/coagent-cli/src/identity_file.rs')).hexdigest()==hashlib.sha256(blob(D,'crates/coagent-cli/src/identity_file.rs')).hexdigest()
print('control identity_file.rs D vs H equal?',c)
names=['server.rs','state.rs','tls.rs','client.rs','relay_cmd.rs','identity_stdin.rs']
files=subprocess.run(['git','-C',R,'ls-tree','-r','--name-only',H,'crates/coagent-relay','crates/coagent-cli'],capture_output=True,check=True).stdout.decode().split('\n')
sel=[f for f in files if '/src/' in f and f.rsplit('/',1)[-1] in names]+['crates/coagent-relay/Cargo.toml','crates/coagent-cli/Cargo.toml']
for f in sel:
    a=subprocess.run(['git','-C',R,'rev-parse',f'{D}:{f}'],capture_output=True).stdout; b=subprocess.run(['git','-C',R,'rev-parse',f'{H}:{f}'],capture_output=True).stdout
    print('blob-equal D/H', a==b and a!=b'', f)
