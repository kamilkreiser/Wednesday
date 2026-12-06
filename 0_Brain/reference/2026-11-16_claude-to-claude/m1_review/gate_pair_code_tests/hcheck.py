import subprocess, sys, hashlib, re
G='/private/tmp/qa-pc-6eef74/gho'
B='33b6c12a6f381f27a660978216197a40717cb49d'; H='c5aba93db422445af036387e7ad9a30c516a6482'
def git(*a, check=True):
    r = subprocess.run(['git','-C',G,*a], capture_output=True)
    if check and r.returncode: raise RuntimeError(r.stderr.decode())
    return r
t0=__import__('time').time()
owned = set("""crates/coagent-daemon/src/ipc.rs crates/coagent-daemon/src/engine.rs crates/coagent-daemon/src/link.rs crates/coagent-daemon/src/invite.rs
crates/coagent-daemon/tests/pc_code.rs crates/coagent-daemon/tests/pc_code_win.rs crates/coagent-daemon/tests/ds_service.rs crates/coagent-daemon/build.rs
scripts/red-controls-daemon.sh crates/coagent-relay/src/client.rs crates/coagent-relay/src/tls.rs crates/coagent-relay/tests/learn_pin.rs
crates/coagent-relay/red-controls/run.py crates/coagent-relay/README.md docs/DAEMON.md BACKLOG.md""".split())
names = git('diff','--name-only',B,H).stdout.decode().split()
print('changed paths:', len(names)); out=[n for n in names if n not in owned]; print('outside owned list:', out)
ctl = git('diff','--name-only','740903a',B).stdout.decode().split()
print('control 740903a..BASE reports main.rs outside list:', 'crates/coagent-daemon/src/main.rs' in ctl and 'crates/coagent-daemon/src/main.rs' not in owned)
hunk = git('diff','-U0',B,H,'--','crates/coagent-daemon/tests/ds_service.rs').stdout.decode()
hl=[l for l in hunk.splitlines() if l.startswith('@@')]; ch=[l for l in hunk.splitlines() if l[:1] in '+-' and not l.startswith(('+++','---'))]
print('ds_service hunks:', len(hl), 'changed lines:', ch)
prot = """tree 71a06b593ca95e23c47f74b039333f2b0d8a276b crates/coagent-crypto
tree b391f9e873415aa1e8479a57ec87a60b835f2094 crates/coagent-proto
tree 4f72ab6774c943cc1980b701a53cc16fa4b0284e crates/coagent-ipc
tree abf4c63fc62665efb3b536a4951568b2d76531d1 crates/coagent-relay/tests
32b7d6aaa7747b6f3ae4cafa6936f679231dfbe47e48c31820e0cd53d58cc7ce crates/coagent-relay/src/server.rs
062259f43876830b9a7c80a11841adf122dce65da8d99aef3c4d1e95067a38e9 crates/coagent-relay/src/state.rs
bf8361de0aeb6528f196ef7ac685292ff0a8849456c1fdbe4957cefb0bca1539 crates/coagent-relay/src/frame.rs
5ce667744b345d3baf9ad7b9f8a4b82d7a0ffea44ef9fe08915977f42d7c0ae2 crates/coagent-relay/src/limits.rs
161088ecbc09327f9873d66f24208c2292f8fdf725d734449860556efb1b9623 crates/coagent-relay/src/lib.rs
b9e19b781d629bc506f080e0a5d625d914fc979bdba17de9e409f8db9f5257fd crates/coagent-relay/src/meter.rs
f674b3708b58b33e6e5da99483673eb11bff80307a3d61adf304885e159812cf crates/coagent-relay/src/bucket.rs
31203a0f976b60c8fa88fd70c8162dc0e803a903a5f58c817880c07f487cd976 crates/coagent-relay/src/cut.rs
1221ea19c7f1af38315f21ffd5e6191c1f953c1952592defda7a345722647ac5 crates/coagent-relay/src/gate_r2_meter.rs
f23d1826683ba73866e00830a1e72ef120e4efe5944b2a7ce4cd09f0cbb2b9e8 crates/coagent-relay/src/gate_r2_state.rs
d01f951d73aa1c0d8871dca06c4914c813747ab41db44f1ee8381cdf95d695da crates/coagent-relay/Cargo.toml
7c7c7ab609c45693060211779e9bf51a1f00227d127280458a4a66209723185a crates/coagent-daemon/Cargo.toml
109b88afd7fd140a16f4454c1ab9285ec7ca2d20cb91b9473f1401f4c2658709 crates/coagent-daemon/src/main.rs
08ed3f585cf09a22bc0e1cc93a7e0b953cb43c37ee7107a66db6336282d0e5c9 crates/coagent-daemon/tests/common/mod.rs
428ccb53bf97eb4562a57ec049f17cc2cca2a5835346a3de03c6ca2372ed8683 crates/coagent-daemon/tests/mitm.rs
0838564d69dc873315d7128159860fc3211562b412d46c55ddf5a686a4d5e4c8 crates/coagent-daemon/tests/invites.rs
08a15f8549f9ff376ad25a9f6bfe19d5620447efaef08dbbb5a88fd30d5cbe05 crates/coagent-relay/red-controls/OUTPUT.txt
961c92eda61f5dc18e6e5ba95682f6087a3e6bff7139d71b76cba42bd6964bba Cargo.toml
cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94 Cargo.lock"""
def val(sha, path, kind):
    if kind=='tree':
        r=git('rev-parse','--verify','-q',f'{sha}:{path}',check=False)
        return r.stdout.decode().strip() if r.returncode==0 else None
    r=git('cat-file','-e',f'{sha}:{path}',check=False)
    if r.returncode: return None
    return hashlib.sha256(git('show',f'{sha}:{path}').stdout).hexdigest()
for line in prot.splitlines():
    p=line.split()
    if p[0]=='tree': kind,v,path='tree',p[1],p[2]
    else: kind,v,path='file',p[0],p[1]
    vb,vh=val(B,path,kind),val(H,path,kind)
    print(f'{"EQ" if vb==v else "BASE-DIFF"} {"EQ" if vh==v else "HEAD-DIFF"} {kind} {path}')
print('control absent path at H:', val(H,'crates/coagent-relay/src/nonexistent.rs','file'))
lt=lambda s: set(git('ls-tree','--name-only',f'{s}:crates/coagent-relay/tests').stdout.decode().split())
print('relay tests tree H minus BASE:', sorted(lt(H)-lt(B)), 'BASE minus H:', sorted(lt(B)-lt(H)))
for n in lt(B):
    if git('rev-parse',f'{B}:crates/coagent-relay/tests/{n}').stdout!=git('rev-parse',f'{H}:crates/coagent-relay/tests/{n}').stdout: print('relay test changed:', n)
relsrc=git('ls-tree','--name-only',f'{B}:crates/coagent-relay/src').stdout.decode().split(); print('relay src names at BASE:', len(relsrc), relsrc)
ds=[l.split('\t')[1] for l in git('ls-tree','-r',B,'crates/coagent-daemon/src').stdout.decode().splitlines()]
own4={'crates/coagent-daemon/src/'+x for x in ['ipc.rs','engine.rs','link.rs','invite.rs']}
dif=[p for p in ds if p not in own4 and git('rev-parse',f'{B}:{p}').stdout!=git('rev-parse',f'{H}:{p}',check=False).stdout]
print('daemon src files (other than 4 owned) differing:', dif, 'of', len(ds)-4)
hd=set(l.split('\t')[1] for l in git('ls-tree','-r',H,'crates/coagent-daemon/src').stdout.decode().splitlines()); print('daemon src new at H:', sorted(hd-set(ds)))
bb=git('show',f'{B}:BACKLOG.md').stdout; hb=git('show',f'{H}:BACKLOG.md').stdout
print('BACKLOG base bytes', len(bb), 'head', len(hb), 'prefix:', hb[:len(bb)]==bb)
flip=bytearray(hb); flip[1000]^=1; print('control flipped byte detected:', bytes(flip)[:len(bb)]!=bb)
diff=git('diff','-U0',B,H).stdout.decode(errors='replace')
add=[l for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]
print('added lines', len(add), 'with unsafe:', [l for l in add if re.search(r'\bunsafe\b', l)])
print('seconds', round(__import__('time').time()-t0,1))
