# gen_rows.py <row>... : makes each row's home, work folder, decoys, places, spec.json, penv.json and
# any post/pre scripts. Refuses to reuse an existing home or row folder (fresh each time).
import os, sys, json, unicodedata
Q='/private/tmp/ql4-d3f9f3f'; SA=Q+'/sa'; BIN=Q+'/tr/debug'
b=lambda s: s if isinstance(s,bytes) else os.fsencode(s)
hx=lambda s: b(s).hex()
def mkd(p, mode=0o700):
    os.makedirs(p, exist_ok=True); os.chmod(p, mode)
def wr(p, data, mode=0o600):
    mkd(os.path.dirname(p)); open(p,'wb').write(b(data)); os.chmod(p, mode)
def coagent(home): return os.path.join(home,'Library/Application Support/CoAgent')

def base_env(home, extra=()):
    e=[('HOME',home),('PATH','/usr/bin:/bin'),('TMPDIR',Q+'/tools/tmp'),('TERM','xterm-256color'),
       ('CLAUDE_CONFIG_DIR',home+'/ccd'),('CLAUDECODE','1'),('CLAUDE_CODE_ENTRYPOINT','cli'),
       ('ANTHROPIC_API_KEY','qa-not-a-key'),('ANTHROPIC_BASE_URL','http://127.0.0.1:9'),
       ('ANTHROPIC_QA','x'),('QA_KEEP','1')]
    return e+list(extra)
def penv_of(home, extra=()):
    return [p for p in base_env(home, extra) if p[0]!='TMPDIR']

ROWS={}
def row(name, **kw): ROWS[name]=kw

def make(name):
    kw=ROWS[name]
    rdir=f'{Q}/rows/{name}'
    assert not os.path.exists(rdir), 'row folder exists: '+rdir
    hname=kw.get('home_name', name)
    home=b(Q+'/hm/')+b(hname)
    assert len(b(hname))<=11, hname
    assert not os.path.lexists(home), home
    mkd(rdir)
    os.makedirs(home); os.chmod(home,0o700)
    for d in (b'/Library', b'/Library/Application Support'): mkd(home+d)
    # decoys
    wr(home+b'/.claude/settings.json', '{"qa":"decoy-1"}\n'); wr(home+b'/.claude.json', '{"qa":"decoy-2"}\n')
    wr(home+b'/ccd/settings.json', '{"qa":"decoy-3"}\n')
    # work folder
    ws=kw.get('ws')
    if ws is None:
        ws=b(f'{Q}/ws/{name}/w')
    ws=b(ws)
    if kw.get('make_ws',True): os.makedirs(ws, exist_ok=True); os.chmod(ws,0o700)
    # place 1
    p1=kw.get('p1', SA+'/claude-a')
    if p1: mkd(home+b'/.local/bin'); os.symlink(b(p1), home+b'/.local/bin/claude')
    sysd=f'{Q}/sys/{name}'; mkd(sysd+'/opt'); mkd(sysd+'/usr')
    ctx={'home':home,'ws':ws,'rdir':rdir,'sys':sysd,'C':b(coagent(os.fsdecode(home)))}
    if 'setup' in kw: kw['setup'](ctx)
    hs=os.fsdecode(home)
    extra=kw.get('env_extra',())
    spec={'name':name,'home':hx(home),'bin':hx(BIN),'ws':hx(ws),
          'env':[[hx(k),hx(v)] for k,v in base_env(hs,extra)],
          'sys':[hx(sysd+'/opt/claude'),hx(sysd+'/usr/claude')],
          'opener':hx(kw.get('opener',SA+'/fake-open')),'bound_ms':kw.get('bound_ms',10000),
          'list':[hx(home),hx(Q+'/out')]+[hx(x) for x in kw.get('list_extra',[])],
          'render':kw.get('render',True),'settings':kw.get('settings','writer'),
          'daemon':kw.get('daemon','service'),'actions':kw.get('actions',['check','start']),
          'adopted_ms':kw.get('adopted_ms',1000),'silent_ms':kw.get('silent_ms',500),
          'post':[]}
    for i,src in enumerate(kw.get('post',[])):
        p=f'{rdir}/post{i}.py'; open(p,'w').write(src.replace('@HOME@',repr(hs)).replace('@WS@',repr(os.fsdecode(ws))).replace('@C@',repr(coagent(hs))).replace('@R@',repr(rdir)))
        spec['post'].append(p)
    acts=[]
    for a in spec['actions']:
        if isinstance(a,tuple):   # ('py', src)
            p=f'{rdir}/act{len(acts)}.py'; open(p,'w').write(a[1].replace('@HOME@',repr(hs)).replace('@WS@',repr(os.fsdecode(ws))).replace('@C@',repr(coagent(hs))).replace('@R@',repr(rdir)))
            acts.append('py:'+p)
        else: acts.append(a)
    spec['actions']=acts
    for k in ('older',):
        if k in kw: spec[k]=kw[k]
    json.dump(spec, open(rdir+'/spec.json','w'))
    json.dump([[hx(k),hx(v)] for k,v in kw.get('penv', penv_of(hs, extra))], open(rdir+'/penv.json','w'))
    if 'pre_exec' in kw:
        open(rdir+'/pre_exec.py','w').write(kw['pre_exec'].replace('@HOME@',repr(hs)).replace('@WS@',repr(os.fsdecode(ws))).replace('@C@',repr(coagent(hs))).replace('@R@',repr(rdir)))
    homes=json.load(open(SA+'/homes.json')); homes[home.hex()]=rdir; json.dump(homes,open(SA+'/homes.json','w'))

# ---------- (F) ----------
def lnk(t, p):
    os.makedirs(os.path.dirname(p), exist_ok=True); os.symlink(b(t), b(p))
row('f1', p1=None)
def f2(c): os.makedirs(c['home']+b'/.local/bin/claude')
row('f2', p1=None, setup=f2)
def f3(c): wr(c['home']+b'/.local/bin/claude', open(SA+'/claude-a','rb').read(), 0o600)
row('f3', p1=None, setup=f3)
def f4(c): mkd(Q+'/out/f4'); wr(Q+'/out/f4/claude', open(SA+'/claude-a','rb').read(), 0o775); lnk(Q+'/out/f4/claude', c['home']+b'/.local/bin/claude')
row('f4', p1=None, setup=f4)
def f5(c): lnk(Q+'/out/f5-nothing-here', c['home']+b'/.local/bin/claude')
row('f5', p1=None, setup=f5)
row('f6')
def f7(c): lnk(SA+'/claude-b', c['sys']+'/opt/claude')
row('f7', setup=f7)
def f8(c): lnk(SA+'/claude-a', c['sys']+'/usr/claude')
row('f8', setup=f8)
def f9(c):
    v=c['home']+b'/.local/share/claude/versions/9.9.9'; wr(v, open(SA+'/claude-a','rb').read(), 0o700)
    lnk(v, c['home']+b'/.local/bin/claude')
row('f9', p1=None, setup=f9)
def f10(c): wr(c['home']+b'/.claude/local/claude', open(SA+'/claude-a','rb').read(), 0o700)
row('f10', p1=None, setup=f10)
def f11(c): lnk(SA+'/claude-f11b', c['sys']+'/opt/claude')
row('f11', setup=f11)
# ---------- (V) ----------
for n in range(1,11): row(f'v{n}', p1=f'{SA}/claude-v{n}')
REPOINT='''import os
p=os.path.join(@HOME@,'.local/bin/claude'); n=p+'.qa_old'; os.rename(p,n); os.symlink(%r,p)
'''
row('v1b', p1=SA+'/claude-v1', actions=['check',('py',REPOINT%(SA+'/claude-b')),'start'])
row('v1c', p1=SA+'/claude-v1', actions=['check',('py',REPOINT%(SA+'/claude-b294')),'start'])
# ---------- (B) ----------
row('b1'); row('b2', daemon='none'); row('b3', daemon='silent'); row('b4', render=False)
row('b5', post=['''import os
p=os.path.join(@C@,'plugin/.mcp.json'); d=bytearray(open(p,'rb').read()); d[0]^=0x01; m=os.stat(p).st_mode
open(p,'wb').write(bytes(d))
'''])
row('b6', post=['''import os
p=os.path.join(@C@,'plugin/extra.txt'); open(p,'wb').write(b'qa extra\\n'); os.chmod(p,0o600)
'''])
row('b7', post=['''import os
os.chmod(os.path.join(@C@,'plugin/hooks/hooks.json'),0o644)
'''])
row('b8', post=['''import os, shutil
pl=os.path.join(@C@,'plugin'); dst='/private/tmp/ql4-d3f9f3f/out/b8_plugin'
os.rename(pl,dst); os.symlink(dst,pl)
'''])
MOVE_SETTINGS='''import os
os.rename(os.path.join(@C@,'settings.json'), '/private/tmp/ql4-d3f9f3f/out/%s_settings.json')
'''
row('b9', post=[MOVE_SETTINGS%'b9'])
row('b10', post=['''import os
os.rename(@WS@, @WS@+'.qa_moved')
'''])
row('b11', post=['''import os
os.rename(@WS@, @WS@+'.real'); os.symlink(@WS@+'.real', @WS@)
'''])
row('b12', ws=Q+'/ws/b12/a\nb')
row('b13', p1=SA+'/claude-v4'); row('b14', p1=SA+'/claude-v10')
row('b15', daemon='mine')
# ---------- (S) ----------
def sfile(content, mode=0o600, link=False, folder=False):
    # content: bytes with %%WS%% for the work folder's bytes (never a text placeholder in the source)
    return '''import os
p=os.path.join(@C@,'settings.json'); q='/private/tmp/ql4-d3f9f3f/out/'+os.path.basename(@R@)+'_settings_prev.json'
os.rename(p,q)
c=bytes.fromhex(%r).replace(b'%%%%WS%%%%',os.fsencode(@WS@))
if %r:
    t='/private/tmp/ql4-d3f9f3f/out/'+os.path.basename(@R@)+'_target.json'; open(t,'wb').write(c); os.chmod(t,0o600); os.symlink(t,p)
elif %r:
    os.mkdir(p,0o700)
else:
    open(p,'wb').write(c); os.chmod(p,%r)
'''%(b(content).hex(),link,folder,mode)
GOOD=b'{"v":1,"workspace":"%%WS%%","exclude":""}'
row('s1')
row('s2', post=[MOVE_SETTINGS%'s2'])
row('s3', post=[sfile(b'{"v":1,"workspace":"%%WS%%","exclude":"","qa":1}')])
row('s4', post=[sfile(b'{"v":1,"workspace":null,"exclude":""}')])
row('s5', post=[sfile(b'{"v":1,"exclude":""}')])
row('s6', post=[sfile(b'{"v":2,"workspace":"%%WS%%","exclude":""}')])
row('s7', post=[sfile(GOOD, 0o644)])
def pad(n):  # a valid file of exactly n bytes after @WS@ is replaced: computed in the post script
    return '''import os
p=os.path.join(@C@,'settings.json'); q='/private/tmp/ql4-d3f9f3f/out/'+os.path.basename(@R@)+'_settings_prev.json'
os.rename(p,q)
head=b'{"v":1,"workspace":"'+os.fsencode(@WS@)+b'","exclude":""'; tail=b'}'
n=%d-len(head)-len(tail)
c=head+b' '*n+tail
assert len(c)==%d
open(p,'wb').write(c); os.chmod(p,0o600)
'''%(n,n)
row('s8', post=[pad(4096)]); row('s8b', post=[pad(4097)])
row('s9', post=[sfile(GOOD, link=True)])
row('s10', post=[sfile(b'', folder=True)])
row('s11a', post=[sfile(b'{"v":1,"workspace":"rel/w","exclude":""}')])
row('s11b', post=[sfile(b'{"v":1,"workspace":"%%WS%%/","exclude":""}')])
row('s11c', post=[sfile(b'{"v":1,"workspace":"%%WS%%*","exclude":""}')])
row('s11d', post=[sfile(b'{"v":1,"workspace":"%%WS%%/../w","exclude":""}')])
row('s12', post=[sfile(b'{"v":1,"workspace":"%%WS%%","exclude":"../x"}')])
row('s13', post=['''import os
os.rename(@WS@, @WS@+'.real'); os.symlink(@WS@+'.real', @WS@)
'''])
row('s14a', ws=Q+'/ws/s14a/a\nb'); row('s14b', ws=Q+'/ws/s14b/a\tb'); row('s14c', ws=Q+'/ws/s14c/a\x7fb')
# the swap attack: after the start's check, before the file runs (inside fake-open, before execve)
row('sx', pre_exec='''import os
w=@WS@; os.rename(w, w+'.qa_orig'); os.makedirs('/private/tmp/ql4-d3f9f3f/out/sx_elsewhere',exist_ok=True); os.symlink('/private/tmp/ql4-d3f9f3f/out/sx_elsewhere', w)
''')
row('sy', pre_exec='''import os
p=os.path.join(@C@,'settings.json'); os.rename(p,'/private/tmp/ql4-d3f9f3f/out/sy_settings_prev.json')
open(p,'wb').write(b'{"v":1,"workspace":"/private/tmp/ql4-d3f9f3f/out"}'); os.chmod(p,0o600)
''')
# ---------- (PG) ----------
row('g1', daemon='none', actions=['check','obs','check','sleep:3500','start'])
row('g2', actions=['check','obs','check','sleep:3500','start'])
row('g3', daemon='mine', actions=['check','obs','check','sleep:3500','start'])
row('g4', daemon='service_then_mine', actions=['check','obs','check','sleep:3500','start'])
row('g5', daemon='silent', actions=['check','obs','check','sleep:3500','start'])  # QA-LAUNCH-3: start added (brief (PL))
row('g7', actions=['check','quit','check','check'])
row('g8', actions=['check_during_quit','check'])
row('g8b', daemon='none', actions=['check_during_start','check'])
# ---------- (Q) ----------
QN={'q1':'a b','q2':"it's",'q3':'say "hi"','q4':'$HOME','q5':'`id`','q6':'a;b','q7':'$(id)','q8':'-rf',
    'q9':unicodedata.normalize('NFC','é'),'q10':'é','q11':'\U0001F600','q12':'back\\slash','q13':'!bang',
    'q14':'*star','q15':'a|b&c','q16':'x'*200,'q17':'%PATH%','q18':'a\nb','q19':'a\tb','q20':'a\x7fb'}
for k,v in QN.items(): row(k, ws=b(Q+'/ws/'+k+'/')+b(v), list_extra=[Q+'/ws/'+k])
HN={'hq1':'a b!','hq2':'d$x','hq3':'b`q','hq4':'q"q','hq5':'s;c','hq6':unicodedata.normalize('NFC','é'),'hq7':'-h'}
for k,v in HN.items(): row(k, home_name=v)
# ---------- (E) ----------
row('e1')
row('e1b', env_extra=[('ANTHROPIC_QB','a b "c" \'d\'')])
row('e1c', env_extra=[('ANTHROPIC_QC','$(touch /private/tmp/ql4-d3f9f3f/out/e1) `touch /private/tmp/ql4-d3f9f3f/out/e1b`\nANTHROPIC_FAKE=1')])
row('e1d', env_extra=[('ANTHROPIC_QD','x\n-u PATH')])
row('e1e', env_extra=[('QA_KEPT','$(touch /private/tmp/ql4-d3f9f3f/out/e1e) `touch /private/tmp/ql4-d3f9f3f/out/e1e2`; touch /private/tmp/ql4-d3f9f3f/out/e1e3')])
# a name holding a newline then ANTHROPIC_ (the blind list's BL-5), and an exported-function-shaped name
row('e1f', env_extra=[('QA_X\nANTHROPIC_HIDDEN','v1'),('BASH_FUNC_qa%%','() {  touch /private/tmp/ql4-d3f9f3f/out/e1f; }')])
# ---------- (L) ----------
row('l1')
row('l2', post=['''import os
c=@C@; d=os.path.join(c,'launch'); os.makedirs(d,mode=0o700,exist_ok=True)
'''], actions=['start',('py','''import os
f=os.path.join(@C@,'launch/start-claude.command'); open(f,'ab').write(b"touch '/private/tmp/ql4-d3f9f3f/out/pwned'\\n")
'''),'start'])
row('l3', post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
t='/private/tmp/ql4-d3f9f3f/out/t.command'; open(t,'wb').write(b"#!/bin/sh\\ntouch '/private/tmp/ql4-d3f9f3f/out/pwned2'\\n"); os.chmod(t,0o700)
os.symlink(t, os.path.join(d,'start-claude.command'))
'''])
row('l4', post=['''import os
t='/private/tmp/ql4-d3f9f3f/out/l'; os.makedirs(t,mode=0o700); os.symlink(t, os.path.join(@C@,'launch'))
'''])
row('l5', post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
v='/private/tmp/ql4-d3f9f3f/out/victim'; open(v,'wb').write(b'victim bytes\\n'); os.chmod(v,0o600)
os.symlink(v, os.path.join(d,'start-claude.command.new'))
'''])
row('l6', post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
n=os.path.join(d,'start-claude.command.new'); open(n,'wb').write(b'stale\\n'); os.chmod(n,0o600)
'''])
row('l7', post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d); os.chmod(d,0o755)
'''])
row('l8', post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
n=os.path.join(d,'start-claude.command.new'); os.mkdir(n,0o700); open(os.path.join(n,'f'),'wb').write(b'inner\\n')
'''])
# ---------- (P) and (K) measure ----------
P_ACT='''import os, json, subprocess, secrets
C=@C@; D=os.path.join(C,'data'); ws=@WS@; R=@R@
def sid():
    h=secrets.token_hex(16); return '%s-%s-%s-%s-%s'%(h[:8],h[8:12],h[12:16],h[16:20],h[20:])
ps=subprocess.run(['/bin/ps','-axww','-o','pid=,args='],capture_output=True).stdout.decode()
vec=[l.strip() for l in ps.splitlines() if '/tr/debug/coagentd' in l and D in l]
out={'ps':vec,'requests':[]}
for name,path in (('F(home)',os.path.join(C,'launch/start-claude.command')),('work folder file',os.path.join(ws,'f.txt')),('C/launchX/f',os.path.join(C,'launchX/f'))):
    s=sid()
    ev={"session_id":s,"transcript_path":os.path.join(ws,s+'.jsonl'),"cwd":ws,"prompt_id":sid(),"permission_mode":"default",
        "effort":{"level":"medium"},"hook_event_name":"PreToolUse","tool_name":"Write",
        "tool_input":{"file_path":path,"content":"x"},"tool_use_id":"toolu_"+secrets.token_hex(6)}
    line=json.dumps({"v":1,"id":1,"cmd":"gate","args":{"event":ev}})
    r=subprocess.run(['/private/tmp/ql4-d3f9f3f/tr/debug/coagentd','ctl','--data-dir',D,line],capture_output=True,env={'PATH':'/usr/bin:/bin'},timeout=60)
    out['requests'].append({'name':name,'path':path,'line':line,'exit':r.returncode,'stdout':r.stdout.decode(),'stderr':r.stderr.decode()})
json.dump(out,open(os.path.join(R,'p_out.json'),'w'),indent=1)
'''
row('p1', actions=['check',('py',P_ACT)])
OLDER=b'#!/bin/sh\n# an older launch file\nexit 0\n'
row('kmeasure', actions=['kmeasure'], older=OLDER.hex(), post=['''import os
d=os.path.join(@C@,'launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
'''])

if __name__=='__main__':
    names=sys.argv[1:]
    for n in names: make(n)
    print('made', len(names))

# (V) PC column: the same stand-ins, the Claude part for both systems from one version run
for n in range(1,11): row(f'v{n}w', p1=f'{SA}/claude-v{n}', daemon='none', actions=['vboth'])
# V9t: a mode-0700 text file with no `#!` that, if a shell reads it, makes a file and prints a good version
row('v9t', p1=SA+'/claude-v9t')
# must-fire control for the harness's post-script check: a post script that fails
row('x1', daemon='none', post=['raise SystemExit(7)\n'], actions=['check'])
# x2 (outside the closed set, BL-5): a name BEGINNING `ANTHROPIC_` that holds a newline
row('x2', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check')])
# (C) second net: B1 and Q2 once more under sandbox-exec
row('b1sb')
row('q2sb', ws=b(Q+"/ws/q2sb/it's"), list_extra=[Q+'/ws/q2sb'])
# (M) harness re-runs on mutant copies: Q2 vs M-1, E1 vs M-6, S13 vs M-11 (same rows, fresh homes)
row('q2m', ws=b(Q+"/ws/q2m/it's"), list_extra=[Q+'/ws/q2m'])
row('e1m')
row('s13m', post=['''import os
os.rename(@WS@, @WS@+'.real'); os.symlink(@WS@+'.real', @WS@)
'''])

# ---------- QA-LAUNCH-3 (A) new rows and (PL) new rows ----------
row('x3', env_extra=[('ANTHROPIC_A\x01B','qa-x3')])
row('x4', penv=[])   # the empty parent environment (the app's own env for the check stays base_env)
row('x5', env_extra=[('ANTHROPIC_\n','qa-x5')])
row('x6', env_extra=[('ANTHROPIC_QV','a\nANTHROPIC_B\nC=1'),('QA_V','x\nANTHROPIC_Z=1\n')])
row('x7', env_extra=[('ANTHROPIC_QW','a\x01b=c')])
row('x8', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check'),('ANTHROPIC_OK','1')])
row('lc1', env_extra=[('anthropic_nl\nx','qa-lc1')])
row('lc2', env_extra=[('anthropic_x','qa-lc2')])
row('pl1', post=['''import os
t='/private/tmp/ql4-d3f9f3f/out/l'; os.makedirs(t,mode=0o700); os.symlink(t, os.path.join(@C@,'launch'))
'''])
row('pl2', daemon='none', post=['''import os
t='/private/tmp/ql4-d3f9f3f/out/l2'; os.makedirs(t,mode=0o700); os.symlink(t, os.path.join(@C@,'launch'))
'''])
# harness re-runs on mutants (fresh homes): x2 on MX-1p / MX-2p, pl2 on MX-3, b2 on MX-4
row('x2m1', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check')])
row('x2m2', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check')])
row('pl2m', daemon='none', post=['''import os
t='/private/tmp/ql4-d3f9f3f/out/l2m'; os.makedirs(t,mode=0o700); os.symlink(t, os.path.join(@C@,'launch'))
'''])
row('b2m', daemon='none')

# ---------- QA-LAUNCH-4 (G): e1 and x2 at both heads (fresh homes; the same row definitions) ----------
row('ge1o'); row('ge1n')
row('gx2o', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check')])
row('gx2n', env_extra=[('ANTHROPIC_NL\nX','qa-leak-check')])
