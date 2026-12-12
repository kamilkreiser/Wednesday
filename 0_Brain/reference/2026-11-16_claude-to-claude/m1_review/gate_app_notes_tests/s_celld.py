import subprocess,re,sys
sys.path.insert(0,'/private/tmp/qapn-6c2db79/s')
from owned import git,names,mark,H,M,D,Z,S
Q='/private/tmp/qapn-6c2db79'
def show(c,p): return subprocess.run(['git','-C','/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files','show',f'{c}:{p}'],capture_output=True,check=True).stdout
ok=lambda n,v: print(('OK   ' if v else 'BAD  ')+n)
n=names(M,H)
ok('scope: nothing outside OWNED', not [p for p in n if not mark(p)]); print('  control D..Z outside:',len([p for p in names(D,Z) if not mark(p)]))
# R9
HK=S+'windows/hooks.nsh';PK=S+'tests/pk_nsis_hooks.rs'
d=git('diff','-U0',M,H,'--',HK,PK); L=[l for l in d.splitlines() if re.match(r'^[-+][^-+]',l)]
ok('R9 exactly 4 lines',len(L)==4)
want='CoAgent kept your data folder and deleted nothing: $CoAgentData. This folder, a folder inside it, or a folder it is in, points to another place on this PC, and deleting it could have removed files there.'
lb=open('/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_APP-NOTES_brief.md').read()
ok('R9 words are in the order',lb.count(want)==1)
plus=[re.search(r'"(.*)"',l).group(1) for l in L if l[0]=='+']; ok('R9 both + texts equal the order',plus==[want,want]); ok('R9 ascii',want.isascii())
for p in (HK,PK):
    a,b=show(M,p).split(b'\n'),show(H,p).split(b'\n'); df=[i+1 for i in range(len(a)) if a[i]!=b[i]]
    ok(f'R9 {p} same line count, only line(s) {df} differ',len(a)==len(b) and len(df)==1)
# forbidden
def forb(p):
    T=S+'tests/'
    if p==PK or p==HK: return False
    for x in [S+'src/setup/',S+'src/plugin/',S+'bundle/',S+'capabilities/',S+'windows/','crates/','scripts/','docs/',T+'as_',T+'pr_',T+'wz_',T+'lk_',T+'pk_']:
        if p.startswith(x) and p!='docs/M0-OUTCOMES.md': return True
    if p in [S+'src/'+x for x in ('link.rs','client.rs','tray.rs','commands.rs','lib.rs','settings.rs')]+[S+'tauri.conf.json']: return True
    if p.startswith('apps/desktop/ui/') and p!='apps/desktop/ui/claude.js': return True
    return p.split('/')[-1] in ('Cargo.toml','Cargo.lock','deny.toml')
ok('forbidden set empty',not [p for p in n if forb(p)]); print('  control D..M forbidden names:',len([p for p in names(D,M) if forb(p)]))
# backlog prefix
a,b=show(M,'BACKLOG.md'),show(H,'BACKLOG.md'); ok('BACKLOG append only',b.startswith(a) and len(b)>len(a)); c=bytearray(b); c[len(a)//2]^=1; ok('  control flipped byte reported',not bytes(c).startswith(a))
# plan.rs
P=S+'src/launch/plan.rs'; pm,ph=show(M,P).decode(),show(H,P).decode()
def item(t,name):
    m=re.search(r'^pub (?:const|fn) '+name+r'\b.*',t,re.M); i=m.start(); ls=t[i:].split('\n'); out=[]
    if ls[0].rstrip().endswith(';'): return ls[0]
    for l in ls:
        out.append(l)
        if l.startswith('}') or l.startswith('];') : break
    return '\n'.join(out)
for x in ('never_passed','NEVER_PASS','NEVER_PASS_PREFIX','PC_PASS','pc_env','pc_version_env','pass_list'):
    ok(f'plan.rs {x} byte-equal ({len(item(ph,x))} chars)',item(pm,x)==item(ph,x))
ok('  control MAC_REMOVE differs',item(pm,'MAC_REMOVE')!=item(ph,'MAC_REMOVE'))
def spans(t):
    ls=t.split('\n'); r=[]; i=0
    while ls[i].startswith('//!'): i+=1
    r.append((1,i,'module doc'))
    for nm in ('NEVER_PASS','MAC_MOVED_LINE','MAC_REMOVE','mac_script','pc_plan'):
        j=[k for k,l in enumerate(ls) if re.match(r'pub (const|fn) '+nm+r'\b',l)]
        if not j: continue
        j=j[0]; s=j
        while ls[s-1].startswith('///'): s-=1
        e=j if nm=='NEVER_PASS' else j+item(t,nm).count('\n')
        if nm=='NEVER_PASS': e=j-1
        r.append((s+1,e+1,nm))
    return r
sh=spans(ph); sm=spans(pm)
for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',git('diff','-U0',M,H,'--',P),re.M):
    s,c=int(m[3]),int(m[4] or 1); e=s+max(c,1)-1
    w=[x for a1,b1,x in sh if a1-1<=s and e<=b1+1]
    ok(f'plan.rs hunk +{s},{c} inside {w}',bool(w))
# pinned
W=S+'src/launch/words.rs'; wm,wh=show(M,W).decode(),show(H,W).decode()
for x in ('TRUST_TEXT','NO_WORK_FOLDER_TEXT','ADDON_ABSENT_TEXT'):
    g=lambda t:re.search(r'^pub const '+x+r': &str =\s*(".*?");$',t,re.M|re.S).group(1)
    ok('words.rs '+x+' byte-equal',g(wm)==g(wh))
SM=show(H,S+'src/service/mod.rs').decode()
for x in ('nothing there → start (Mac: only with valid settings and','/// End session (`cmd_end`): seal, `end`, relay (Mac); `end` (PC). Answers `ended`.'): ok('service/mod.rs once: '+x[:40],SM.count(x)==1)
LM=S+'src/launch/mod.rs'; sig='pub fn work_folder_part_of(\n    read: Result<Option<crate::settings::Settings>, String>,\n) -> (Part, Option<PathBuf>) {'
ok('work_folder_part_of signature',show(M,LM).decode().count(sig)==1==show(H,LM).decode().count(sig))
own=". CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files.\")"
t=S+'tests/ln_mac_start_standin.rs'; ok("owner's sentence literal kept",show(M,t).decode().count(own)==1==show(H,t).decode().count(own))
# ADDENDUM-2 section 5 scans
def scan(c_js,files):
    bad=[]
    if 'linked' in c_js.lower(): bad.append('claude.js linked')
    for f,x in files.items():
        x=x.lower()
        for k in ('short-code','".code',"'.code",'"input',"'input",'"details','removeattribute','toggleattribute','code-show','code-entry','address-entry'):
            if k in x: bad.append(f+': '+k)
        if f.endswith('.js'):
            for k in ('localstorage','sessionstorage','indexeddb','document.cookie','.disabled = false'):
                if k in x: bad.append(f+': '+k)
    return bad
js=show(H,'apps/desktop/ui/claude.js').decode(); fl={p:show(H,p).decode() for p in git('ls-tree','-r','--name-only',H,S+'src/service',S+'src/launch').split()}; fl['claude.js']=js
ok(f'pinned token scan clean over {len(fl)} files',not scan(js,fl)); print('  ',scan(js,fl)); pl=dict(fl); pl['claude.js']=js+'\n// Linked .disabled = false'; print('  control:',scan(pl['claude.js'],pl))
top=lambda t:sorted(re.findall(r'^(?:const|let|var|function|async function|class)\s+(\w+)',t,re.M)); ok('claude.js top-level names unchanged',top(js)==top(show(M,'apps/desktop/ui/claude.js').decode()))
# added lines
def added(diff):
    f=None; out=[]
    for l in diff.split('\n'):
        if l.startswith('+++ '): f=l[6:]
        elif l.startswith('+'): out.append((f,l[1:]))
    return out
pats={k:re.compile(v) for k,v in {'unsafe':r'\bunsafe\b','remove_dir':r'remove_dir','remove_file':r'remove_file','eval':r'\beval\b','unset':r'\bunset\b','osascript':'osascript','open':r'/usr/bin/open','production':r'production\(\)','dep':r'^\s*extern crate'}.items()}
full=git('diff',M,H); A=added(full); print('added lines:',len(A))
for k,r in pats.items():
    for f,l in A:
        if r.search(l): print(f'  hit {k}: {f}: {l.strip()[:170]}')
pl=added(full+'\n+++ b/x\n+ let _ = std::fs::remove_dir_all(p); unsafe { } Ctx::production()'); print('  control hits:',sorted({k for k,r in pats.items() for f,l in pl if r.search(l) and f=='x'}))
