import subprocess, hashlib, re, sys
G='/private/tmp/qa-sv-4d3cea/gho'; B='6358137e6ba04f9b6d2cc01bcb77f9ec4f2b7c1d'; H='255e622c90cc886876d01ad4b195184914ad8aa3'
def show(rev, path):
    p = subprocess.run(['git','-C',G,'show',f'{rev}:{path}'], capture_output=True)
    if p.returncode != 0: raise FileNotFoundError(f'{rev}:{path}: {p.stderr.decode().strip()}')
    return p.stdout
def ls(rev):
    return subprocess.run(['git','-C',G,'ls-tree','-r','--name-only',rev],capture_output=True,text=True).stdout.split('\n')
A='apps/desktop/'
fixed=[A+'Cargo.toml',A+'Cargo.lock',A+'deny.toml',A+'src-tauri/Cargo.toml',A+'src-tauri/tauri.conf.json',A+'ui/index.html',A+'ui/app.css',A+'THIRD-PARTY-NOTICES.md',A+'src-tauri/tests/as_scan/mod.rs',A+'src-tauri/tests/as_daemon/mod.rs','Cargo.toml','Cargo.lock','deny.toml']
bl=ls(B)
for f in bl:
    m=re.match(r'^apps/desktop/src-tauri/tests/(as_[^/]*\.rs|pr_[^/]*\.rs)$',f)
    if m and not f.endswith(('as_client_has_six_commands.rs','as_handler_list_is_closed.rs')): fixed.append(f)
bad=0
for f in fixed:
    a=hashlib.sha256(show(B,f)).hexdigest(); b=hashlib.sha256(show(H,f)).hexdigest()
    print(('SAME ' if a==b else 'DIFF ')+a[:12]+' '+b[:12]+' '+f); bad+= a!=b
print('files compared', len(fixed), 'different', bad)
try:
    show(B,'apps/desktop/no_such_file'); print('CONTROL FAILED: absent path hashed')
except FileNotFoundError as e: print('control: absent path refused:', e)
for t in ['crates','docs','scripts','preview','apps/desktop/src-tauri/src/plugin','apps/desktop/templates']:
    x=subprocess.run(['git','-C',G,'rev-parse',f'{B}:{t}',f'{H}:{t}'],capture_output=True,text=True).stdout.split()
    print('tree', t, x[0][:12], x[1][:12], 'SAME' if x[0]==x[1] else 'DIFF')
bb=show(B,'BACKLOG.md'); hb=show(H,'BACKLOG.md')
print('BACKLOG base', len(bb), 'head', len(hb), 'prefix', hb.startswith(bb))
fl=bytearray(bb); fl[1000]^=1
print('control flipped byte prefix?', hb.startswith(bytes(fl)), '(must be False)')
# commands.rs: each base fn block verbatim at H
cb=show(B,A+'src-tauri/src/commands.rs').decode(); ch=show(H,A+'src-tauri/src/commands.rs').decode()
blocks=re.split(r'\n(?=(?:///|#\[tauri::command\]))', cb)
miss=[b[:60] for b in blocks if b not in ch and 'cmd_end' not in b]
print('commands.rs base blocks', len(blocks), 'missing at H (cmd_end excluded):', miss)
print('cmd_end line kept:', 'pub async fn cmd_end(' in ch)
# as_client_has_six_commands: base mutate blocks verbatim
tb=show(B,A+'src-tauri/tests/as_client_has_six_commands.rs').decode(); th=show(H,A+'src-tauri/tests/as_client_has_six_commands.rs').decode()
for name,src,hd in [('six',tb,th),('handler',show(B,A+'src-tauri/tests/as_handler_list_is_closed.rs').decode(),show(H,A+'src-tauri/tests/as_handler_list_is_closed.rs').decode())]:
    ms=re.findall(r'    // Red control \d+.*?println!\("red control \d+ fired: \{e\}"\);', src, re.S)
    print(name,'base red-control blocks',len(ms),'verbatim at H',sum(m in hd for m in ms))
print('--- red-control blocks, by the mutate( ... println! span')
for name in ['as_client_has_six_commands','as_handler_list_is_closed']:
    src=show(B,A+f'src-tauri/tests/{name}.rs').decode(); hd=show(H,A+f'src-tauri/tests/{name}.rs').decode()
    ms=re.findall(r'let m = mutate\(.*?println!\("red control \d+ fired[^\n]*\n', src, re.S)
    print(name,'base blocks',len(ms),'verbatim at H',sum(m in hd for m in ms), [re.search(r'red control (\d+)',m).group(1) for m in ms if m not in hd])
src=show(B,A+'src-tauri/tests/as_client_has_six_commands.rs').decode().split('\n'); hd=show(H,A+'src-tauri/tests/as_client_has_six_commands.rs').decode()
blk='\n'.join(src[207:223]); print('RC7/8 loop block (base 208-223) verbatim at H:', blk in hd, '| first line:', src[207].strip()[:50], '| last:', src[222].strip())
