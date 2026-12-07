# writes the stand-ins Q/sa/claude-<v> and Q/sa/fake-open (mode 0700)
import os, sys
Q='/private/tmp/ql3-2f27833'; SA=Q+'/sa'
HEAD='#!/usr/bin/python3 -I\n'
COMMON=r'''
import os, sys, json, time
REC='/private/tmp/ql3-2f27833/sa/rec.jsonl'
def rec(kind, extra=None):
    d={'kind':kind,'prog':os.fsencode(sys.argv[0]).hex(),'argv':[os.fsencode(a).hex() for a in sys.argv[1:]],
       'cwd':os.getcwdb().hex(),'pwd':os.environb.get(b'PWD',b'').hex(),
       'env':[[k.hex(),v.hex()] for k,v in os.environb.items()],'pid':os.getpid(),'t':time.time()}
    if extra: d.update(extra)
    with open(REC,'a') as f: f.write(json.dumps(d)+'\n')
if sys.argv[1:]==['--version']:
    rec('version')
    MODE
    sys.exit(0)
rec('run')
sys.exit(0)
'''
def standin(name, mode_code):
    p=os.path.join(SA,'claude-'+name)
    body=HEAD+COMMON.replace('MODE', mode_code)
    with open(p,'w') as f: f.write(body)
    os.chmod(p,0o700)
pr=lambda t:"sys.stdout.write(%r); sys.stdout.flush()"%t
standin('a', pr('2.1.333 (Claude Code)\n'))
standin('b', pr('2.1.333 (Claude Code)\n'))
standin('b294', pr('2.1.294 (Claude Code)\n'))
standin('v1', pr('2.1.333 (Claude Code)\n'))
standin('v2', pr('2.1.337 (Claude Code)\n'))
standin('v3', pr('2.1.300 (Claude Code)\n'))
standin('v4', pr('2.1.294 (Claude Code)\n'))
standin('v5', pr('garbage\n'))
standin('v6', pr('2.1.333 (Claude Code)\n')+"; sys.exit(1)")
standin('v7', "open('/private/tmp/ql3-2f27833/sa/v7.pid','w').write(str(os.getpid())); time.sleep(30); "+pr('2.1.333 (Claude Code)\n'))
standin('v8', "sys.stdout.write('9'*(1<<20)); sys.stdout.flush()")
standin('v10', "sys.stdout.buffer.write(b'2.1.333 \\xff\\xfe (Claude Code)\\n'); sys.stdout.flush()")
# V9: a mode-0700 file that is not a program
p=os.path.join(SA,'claude-v9'); open(p,'wb').write(b'this is not a program\n'); os.chmod(p,0o700)
# a different program for F11 place 2
standin('f11b', pr('2.1.333 (Claude Code)\n'))
fo=HEAD+r'''
import os, sys, json, time, subprocess
SA='/private/tmp/ql3-2f27833/sa'
d={'argv':[os.fsencode(a).hex() for a in sys.argv[1:]],'env':[[k.hex(),v.hex()] for k,v in os.environb.items()],'t':time.time()}
with open(SA+'/open.jsonl','a') as f: f.write(json.dumps(d)+'\n')
a=sys.argv[1:]
if len(a)!=3 or a[0]!='-b' or a[1]!='com.apple.Terminal':
    sys.stderr.write('fake-open: refused arguments\n'); sys.exit(3)
path=a[2]
homes=json.load(open(SA+'/homes.json'))
row=None
for h,r in homes.items():
    if os.fsencode(path).startswith(bytes.fromhex(h)+b'/'): row=r
if row is None: sys.stderr.write('fake-open: no row for this file\n'); sys.exit(4)
pre=row+'/pre_exec.py'
if os.path.exists(pre): subprocess.run(['/usr/bin/python3','-I',pre],check=True)
penv=json.load(open(row+'/penv.json'))
env={bytes.fromhex(k):bytes.fromhex(v) for k,v in penv}
# QA-LAUNCH-3: run the file as a CHILD with the row's environment (argv [path], as execve did), record its
# exit code, stdout and stderr (hex), and exit 0 whatever the file does, as /usr/bin/open does.
t0=time.time()
r=subprocess.run([path],executable=path,env=env,stdin=subprocess.DEVNULL,capture_output=True)
with open(SA+'/fo_run.jsonl','a') as f:
    f.write(json.dumps({'row':row,'file':os.fsencode(path).hex(),'exit':r.returncode,'stdout':r.stdout.hex(),
                        'stderr':r.stderr.hex(),'secs':time.time()-t0})+'\n')
sys.exit(0)
'''
open(SA+'/fake-open','w').write(fo); os.chmod(SA+'/fake-open',0o700)
print('ok')
