# cell L and the spelling half of F: runs the emitted files. usage: celll.py expect | run
import os,sys,json,subprocess,re
Q='/private/tmp/qapn-6c2db79'; LF=Q+'/lf'
J=json.load(open(Q+'/probe_rows.json'))
NAME=b'CoAgent did not start Claude Code: the name of a variable that begins ANTHROPIC_, in any letter case, holds a line break or byte 1, which CoAgent cannot remove.\n'
MOVED=b'CoAgent did not start Claude Code: the work folder is no longer the folder CoAgent checked (it was replaced by a link or moved). Press Check again.\n'
B={b'PATH':b'/usr/bin:/bin',b'HOME':(Q+'/home').encode(),b'TMPDIR':(Q+'/tmpd').encode()}
PL=Q+'/lf/planted_ran'
L8={b'LANG':b'en_US.UTF-8',b'LC_ALL':b'en_US.UTF-8'}
keptN2={b'ANTHROPICS':b'a',b'ANTHROPIC':b'b',b'anthropic':b'c',b'MY_ANTHROPIC_KEY':b'd',b'XANTHROPIC_A':b'e',b'ANTHROPIC-X':b'h',b'CLAUDE_CONFIG_DIRX':b'f',b'MY_CLAUDECODE':b'g',b'TRY_LC_LINE':b'a\nanthropic_smuggled=1\nAnthropic_Fake=2'}
fixed={b'claude_config_dir':b'1',b'ClaudeCode':b'2',b'claude_code_entrypoint':b'3',b'CLAUDE_CONFIG_DIR':b'4',b'CLAUDECODE':b'5',b'CLAUDE_CODE_ENTRYPOINT':b'6'}
BR=lambda body:{b'BASH_FUNC_[%%':b'() { return 1; }'} if body is None else body
# (row, env, expected: 'NAME' or 'RUN', gone, kept)
ROWS=[
('x2',{b'ANTHROPIC_NL\nX':b'v'},'NAME',[],[]),
('x3',{b'ANTHROPIC_A\x01B':b'v'},'NAME',[],[]),
('x5',{b'ANTHROPIC_\n':b'v'},'NAME',[],[]),
('x6',{b'QA_V':b'x\nANTHROPIC_Z=1\n',b'ANTHROPIC_QV':b'1'},'RUN',[b'ANTHROPIC_QV'],[b'QA_V']),
('x7',{b'ANTHROPIC_QW':b'a\x01b=c'},'RUN',[b'ANTHROPIC_QW'],[]),
('x8',{b'ANTHROPIC_NL\nX':b'v',b'ANTHROPIC_OK':b'1',b'QA_KEEP':b'k'},'NAME',[],[]),
('lc1',{b'anthropic_nl\nx':b'v'},'NAME',[],[]),
('lc2',{b'anthropic_x':b'v'},'RUN',[b'anthropic_x'],[]),
('n2',{**keptN2,b'anthropic_real':b'1',b'aNtHrOpIc_':b'2'},'RUN',[b'anthropic_real',b'aNtHrOpIc_'],list(keptN2)),
('n3',{b'Anthropic_$(/usr/bin/touch '+PL.encode()+b')':b'1',b'anthropic_sp ace*':b'2',b'anthropic_\xff':b'3'},'RUN',[b'Anthropic_$(/usr/bin/touch '+PL.encode()+b')',b'anthropic_sp ace*',b'anthropic_\xff'],[]),
('n7',fixed,'RUN',list(fixed),[]),
('n9',{**L8,b'AAA_COAGENT_BYTES':b'a\xffb',b'anthropic_x':b'1',b'ANTHROPIC_UP':b'2'},'RUN',[b'anthropic_x',b'ANTHROPIC_UP'],[b'AAA_COAGENT_BYTES']),
('n9-x2',{**L8,b'AAA_COAGENT_BYTES':b'a\xffb',b'ANTHROPIC_NL\nX':b'v'},'NAME',[],[]),
('f-x2',{b'ANTHROPIC_NL\nX':b'v',b'BASH_FUNC_[%%':b'() { return 1; }'},'NAME',[],[]),
]
def sh(f,env,**k): return subprocess.run(['/bin/sh',f] if isinstance(f,str) else ['/bin/sh']+f,env={**B,**env},capture_output=True,cwd=Q+'/lf',timeout=60,**k)
def clear():
    for n in ('rec_env','rec_pwd'):
        if os.path.exists(LF+'/'+n): os.replace(LF+'/'+n,LF+'/old_'+n)
def rec():
    if not os.path.exists(LF+'/rec_env'): return None,None
    return dict(r.split(b'=',1) for r in open(LF+'/rec_env','rb').read().split(b'\0') if b'=' in r),open(LF+'/rec_pwd','rb').read().rstrip(b'\n').decode()
def passes(env):
    o=sh(['-c','/usr/bin/env -0'],env); g=dict(r.split(b'=',1) for r in o.stdout.split(b'\0') if b'=' in r); return {k:(k in g and g[k]==env[k]) for k in env}
def run(name,f,env):
    clear(); o=sh(f,env); e,p=rec(); return o.returncode,o.stderr,e,p
line=lambda b: 'NAME line' if b==NAME else 'MOVED line' if b==MOVED else ('empty' if not b else 'hex '+b.hex() if any(c<32 for c in b.rstrip(b'\n')) else repr(b.decode('utf8','replace')))
esc=lambda k:k.decode('latin1').encode('unicode_escape').decode()
if sys.argv[1]=='expect':
    for n,env,w,g,k in ROWS: print('expect',n,[esc(x) for x in env],'->','exit 1, NAME line, stand-in not run' if w=='NAME' else f'exit 0; gone {[esc(x) for x in g]}; kept {[esc(x) for x in k]}; nothing planted runs')
    print('expect sx (work folder swapped for a link): exit 1, MOVED line, not run; the same with a planted [')
    print('expect sx-real (swapped for another REAL folder): exit 0, the stand-in runs in it (what BL-8 w1 says the doc denies)')
    print('controls that must fire: no LC_ALL=C lets anthropic_x through in n9; literal ANTHROPIC_ lets anthropic_x through; compare cut runs the stand-in after sx')
    print('extra: planted functions /usr/bin/env, /usr/bin/sed, cd, echo, exec, set, exit, and BASH_ENV: what the file then does (no expectation but: cd cannot get past the compare)')
    sys.exit()
base=LF+'/base.command'; t=open(base,'rb').read(); bad=[]
def wr(n,b):
    assert b!=t,n; open(LF+'/'+n,'wb').write(b); return LF+'/'+n
print('sh:',os.readlink('/private/var/select/sh'),'| en_US.UTF-8 in locale -a:',b'en_US.UTF-8' in subprocess.run(['/usr/bin/locale','-a'],capture_output=True).stdout.split())
for n,env,w,g,k in ROWS:
    ps=passes(env); rc,er,e,p=run(n,base,env); planted=os.path.exists(PL)
    seen=[esc(x) for x in env if e and x in e]
    if w=='NAME': ok=rc==1 and er==NAME and e is None and not planted
    else: ok=rc==0 and e is not None and not any(x in e for x in g) and all(e.get(x)==env[x] for x in k) and not planted
    if not ok: bad.append(n)
    print(f"{'OK ' if ok else 'BAD'} {n}: exit {rc}; stderr {line(er)}; stand-in {'saw '+str(seen) if e is not None else 'not run'}; planted command ran: {planted}; not passed by this shell: {[esc(x) for x in ps if not ps[x]]}")
# controls
f=wr('nolc.command',t.replace(b'LC_ALL=C ',b'')); rc,er,e,p=run('c',f,ROWS[11][1]); print('control no LC_ALL=C (n9 env): exit',rc,'anthropic_x through:',bool(e and b'anthropic_x' in e),'FIRED' if e and b'anthropic_x' in e else 'MISSED')
br=b'[Aa][Nn][Tt][Hh][Rr][Oo][Pp][Ii][Cc]_'; assert t.count(br)==2
f=wr('lit.command',t.replace(br,b'ANTHROPIC_')); rc,er,e,p=run('c',f,{b'anthropic_x':b'v'}); print('control literal prefix: exit',rc,'FIRED' if e and b'anthropic_x' in e else 'MISSED')
# SX
W=Q+'/ord'; other=Q+'/cfgp'
i=t.index(b'case "$(/bin/pwd -P)" in\n'); j=t.index(b'esac\n',i)+5; cut=wr('cut.command',t[:i]+t[j:])
os.rename(W,Q+'/ord_away')
try:
    os.symlink(other,W)
    for n,f,env in (('sx',base,{}),('sx with a planted [',base,{b'BASH_FUNC_[%%':b'() { return 1; }'}),('control compare cut',cut,{})):
        rc,er,e,p=run(n,f,env); ok=(rc==1 and er==MOVED and e is None) if n!='control compare cut' else (rc==0 and p==other)
        print(('OK ' if ok else 'BAD'),n,': exit',rc,'stderr',line(er),'stand-in ran in',p,'' if n[:2]=='sx' else ('FIRED' if ok else 'MISSED'));
        if not ok: bad.append(n)
    os.rename(W,Q+'/ord_link_used'); os.mkdir(W); rc,er,e,p=run('sx-real',base,{}); print('sx-real (another REAL folder at the path): exit',rc,'stderr',line(er),'stand-in ran in',p,'inode differs:',os.stat(W).st_ino!=os.stat(Q+'/ord_away').st_ino); os.rename(W,Q+'/ord_real_used')
finally: os.rename(Q+'/ord_away',W)
# planted [ : does this sh take it at all
o=sh(['-c','if [ a = a ]; then echo builtin; else echo function; fi'],{b'BASH_FUNC_[%%':b'() { return 1; }'}); print('planted [ taken from the environment by this /bin/sh:',o.stdout,'control without it:',sh(['-c','if [ a = a ]; then echo builtin; else echo function; fi'],{}).stdout)
# other functions
for fn,body in (('/usr/bin/env','() { :; }'),('/usr/bin/sed','() { :; }'),('/usr/bin/tr','() { :; }'),('/bin/pwd','() { echo x; }'),('cd','() { :; }'),('echo','() { :; }'),('exec','() { :; }'),('set','() { :; }'),('exit','() { :; }'),('case','() { :; }')):
    env={f'BASH_FUNC_{fn}%%'.encode():body.encode(),b'anthropic_x':b'v'}; rc,er,e,p=run(fn,base,env); env2={**env,b'ANTHROPIC_NL\nX':b'v'}; rc2,er2,e2,p2=run(fn,base,env2)
    print(f"function {fn}: plain: exit {rc}, stderr {line(er)}, {'ran, anthropic_x through: '+str(b'anthropic_x' in e) if e is not None else 'not run'} | with a newline name: exit {rc2}, stderr {line(er2)}, stand-in {'RAN' if e2 is not None else 'not run'}")
open(LF+'/benv','w').write('touch "'+LF+'/bash_env_read"\n'); run('benv',base,{b'BASH_ENV':(LF+'/benv').encode(),b'ENV':(LF+'/benv').encode()}); print('BASH_ENV or ENV read by /bin/sh <file>:',os.path.exists(LF+'/bash_env_read'))
# spellings
ans={}
for l in open(LF+'/answers.tsv').read().splitlines():
    n,k,a=l.split('\t',2); ans[(n,k)]=a
print('--- spellings')
for n,p,wp,wf in J['S']:
    rc,er,e,pw=run(n,f'{LF}/{n}.command',{}); pan=ans[(n,'panel')].startswith('true'); cl=ans[(n,'class')]
    panel='OK' if pan and cl=='None' else 'refused'; lock=panel=='OK' and rc!=0
    ok=(wp in ('either',panel)) and not lock and (wf=='not OK+exit1' or (wf=='runs')==(rc==0))
    if not ok: bad.append(n)
    print(f"{'OK ' if ok else 'DIFF'} {n}: class {cl}; real-path rule {ans[(n,'panel')]}; file exit {rc}, stderr {line(er)}; ran in {pw!r}; LOCKOUT: {lock}")
print('--- classes')
for n,k,p,w in J['F']:
    a=ans[(n,k)]; a=re.sub(r'^Some\((\w+)\)$',r'\1',a); print('OK  ' if a==w else 'DIFF',n,p,'expected',w,'got',a)
    if a!=w: bad.append(n)
print('rows unlike expected:',bad)
