import subprocess, re
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H='cf0e2bea9e9359dad177ee15093d2430eed1ba01'; D='d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'
def g(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,check=True).stdout.decode()
def hunks(p):
    out=g('diff','-U0',D,H,'--',p).splitlines(); hs=[]
    for l in out:
        m=re.match(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',l)
        if m: hs.append({'old':int(m.group(1)),'new':int(m.group(3)),'n':int(m.group(4) or 1),'minus':[],'plus':[]}); continue
        if hs and l.startswith('-') and not l.startswith('---'): hs[-1]['minus'].append(l[1:])
        if hs and l.startswith('+') and not l.startswith('+++'): hs[-1]['plus'].append(l[1:])
    return hs
def encl(lines, n):
    # nearest enclosing item header above line n (1-based) at H
    for i in range(n-1, -1, -1):
        m=re.match(r'^\s*(pub(\(crate\))? )?(async )?(fn|struct|impl|enum) ([A-Za-z_][A-Za-z0-9_]*)',lines[i])
        if m: return f'{m.group(4)} {m.group(5)} (:{i+1})'
    return '?'
for p in ['crates/coagent-daemon/src/engine.rs','crates/coagent-daemon/src/relay_child.rs']:
    L=g('show',f'{H}:{p}').splitlines()
    print('==',p)
    for h in hunks(p):
        print(f'  hunk +{h["new"]},{h["n"]} in {encl(L,h["new"])}; -lines {len(h["minus"])} +lines {len(h["plus"])}')
        for m in h['minus']: print('     - ', m.strip()[:140])
# relay_child: within spawn task? show the enclosing tokio::spawn line number
L=g('show',f'{H}:crates/coagent-daemon/src/relay_child.rs').splitlines()
print('relay_child spawn task starts at', [i+1 for i,l in enumerate(L) if 'tokio::spawn(async move {' in l and i>395][:1], '; select arms at', [i+1 for i,l in enumerate(L) if 'st = child.wait() =>' in l or '_ = stop_rx =>' in l])
for fn in ['fn relay_guard','fn guard_main','fn kill_pid','fn pid_alive','fn wait_pid_gone']:
    a=g('show',f'{D}:crates/coagent-daemon/src/relay_child.rs'); b=g('show',f'{H}:crates/coagent-daemon/src/relay_child.rs')
    def body(s):
        i=s.find(fn); 
        if i<0: return None
        j=s.find('\n}\n',i); return s[i:j]
    print(fn, 'present' if body(b) else 'absent', 'unchanged' if body(a)==body(b) else 'CHANGED')
# dn_cert
for h in hunks('crates/coagent-daemon/tests/dn_cert.rs'): print('dn_cert hunk', h['new'], 'minus', h['minus'], 'plus', len(h['plus']))
da=[l for l in g('show',f'{D}:crates/coagent-daemon/tests/dn_cert.rs').splitlines() if 'assert' in l]
ha=[l for l in g('show',f'{H}:crates/coagent-daemon/tests/dn_cert.rs').splitlines() if 'assert' in l]
print('dn_cert assertion lines D', len(da), 'H', len(ha), 'identical in order', da==ha)
# DAEMON.md hunks with section headers
L=g('show',f'{H}:docs/DAEMON.md').splitlines()
def sect(n):
    for i in range(n-1,-1,-1):
        if L[i].startswith('#'): return f'{L[i][:60]} (:{i+1})'
for h in hunks('docs/DAEMON.md'):
    print(f'DAEMON.md hunk +{h["new"]},{h["n"]} under {sect(h["new"])}; minus: {[m[:50] for m in h["minus"]]}')
print('DAEMON.md next header after new section:', [f'{i+1}:{l}' for i,l in enumerate(L) if l.startswith('## ') and i>600][:1])
# added lines src: unsafe/pub/pkill
add=[]
for p in ['crates/coagent-daemon/src/engine.rs','crates/coagent-daemon/src/relay_child.rs']:
    for h in hunks(p): add+= [(p,l) for l in h['plus']]
print('src added lines', len(add), 'unsafe', [l for p,l in add if 'unsafe' in l], 'pub', [l for p,l in add if re.search(r'^\s*pub\b',l)], 'pkill/killall/pgrep', [l for p,l in add if re.search(r'pkill|killall|pgrep',l)])
print('control pub fn in relay_child at H:', len([l for l in L if 0]) or len([l for l in g('show',f'{H}:crates/coagent-daemon/src/relay_child.rs').splitlines() if re.search(r'^\s*pub (async )?fn',l)]), '; kill_pid found:', 'fn kill_pid' in g('show',f'{H}:crates/coagent-daemon/src/relay_child.rs'))
tadd=[]
for p in g('diff','--name-only',D,H,'--','crates/coagent-daemon/tests').split():
    for h in hunks(p): tadd+=h['plus']
print('test added lines', len(tadd), 'unsafe', [l for l in tadd if 'unsafe' in l])
