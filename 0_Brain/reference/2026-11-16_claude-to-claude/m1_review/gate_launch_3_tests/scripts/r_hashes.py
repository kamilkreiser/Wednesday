# R2/R7 record: hashes, sizes, mtimes, names and pids only (never contents, never environment values).
import os, sys, json, hashlib, subprocess, stat
H=os.path.expanduser('~'); out={'tag':sys.argv[1]}
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def fileinfo(p):
    try: st=os.lstat(p)
    except FileNotFoundError: return 'absent'
    if not stat.S_ISREG(st.st_mode): return {'type':'not a regular file'}
    return {'sha256':sha(p),'size':st.st_size,'mtime':st.st_mtime}
for rel in ('.claude/settings.json','.claude/settings.local.json'): out[rel]=fileinfo(os.path.join(H,rel))
cj=fileinfo(os.path.join(H,'.claude.json')); out['.claude.json']={k:cj[k] for k in ('sha256','size')} if isinstance(cj,dict) and 'sha256' in cj else cj
def listing(root):
    rows=[]
    if not os.path.lexists(root): return None
    for dp,dn,fn in os.walk(root):
        dn.sort()
        for n in sorted(dn+fn):
            p=os.path.join(dp,n); st=os.lstat(p); rel=os.path.relpath(p,root)
            t='l' if stat.S_ISLNK(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'f' if stat.S_ISREG(st.st_mode) else 'o'
            rows.append([rel,t,st.st_size if t=='f' else 0, sha(p) if t=='f' else (os.readlink(p) if t=='l' else '')])
    return rows
pl=listing(os.path.join(H,'.claude/plugins'))
out['plugins_listing_sha256']=hashlib.sha256(json.dumps(pl).encode()).hexdigest() if pl is not None else 'absent'
out['plugins_entries']=len(pl) if pl is not None else 0
json.dump(pl, open(sys.argv[2]+f'/r_plugins_listing_{sys.argv[1]}.json','w'))
out['claude_top_names']=sorted(os.listdir(os.path.join(H,'.claude')))
la=subprocess.run('ls -la ~/Library/LaunchAgents | shasum -a 256',shell=True,capture_output=True,text=True).stdout.split()[0]
out['launchagents_sha256']=la
co=os.path.join(H,'Library/Application Support/CoAgent'); out['real_CoAgent_exists']=os.path.lexists(co)
l=listing(co) if os.path.lexists(co) else None
out['real_CoAgent_listing_sha256']=hashlib.sha256(json.dumps(l).encode()).hexdigest() if l is not None else 'absent'
out['pids_named_claude']=sorted(int(x) for x in subprocess.run(['pgrep','-x','claude'],capture_output=True,text=True).stdout.split())
out['pids_plugin_dir']=sorted(int(x) for x in subprocess.run(['pgrep','-f','plugin-dir'],capture_output=True,text=True).stdout.split())
json.dump(out, open(sys.argv[2]+f'/r_record_{sys.argv[1]}.json','w'), indent=1)
print(json.dumps({k:(v if k!='claude_top_names' else f'{len(v)} names') for k,v in out.items()})[:1500])
