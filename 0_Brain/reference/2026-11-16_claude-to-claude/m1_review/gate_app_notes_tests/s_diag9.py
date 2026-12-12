import subprocess
Q='/private/tmp/qapn-6c2db79';LF=Q+'/lf'
B={b'PATH':b'/usr/bin:/bin',b'HOME':(Q+'/home').encode(),b'TMPDIR':(Q+'/tmpd').encode()}
L8={b'LANG':b'en_US.UTF-8',b'LC_ALL':b'en_US.UTF-8'}
r=lambda a,e:subprocess.run(a,env=e,capture_output=True,cwd=LF)
t=open(LF+'/nolc.command','rb').read(); print('LC_ALL=C in the copy:',t.count(b'LC_ALL=C '),'in the file:',open(LF+'/base.command','rb').read().count(b'LC_ALL=C '))
def go(label,kept,file):
    E={**B,**L8,kept:b'a\xffb',b'anthropic_x':b'1',b'ANTHROPIC_UP':b'2'}
    order=[x.split(b'=')[0].decode() for x in r(['/bin/sh','-c','/usr/bin/env -0'],E).stdout.split(b'\0') if x]
    o=r(['/bin/sh',LF+'/'+file],E); e=open(LF+'/rec_env','rb').read().split(b'\0')
    print(label,file,'| order the file lists:',order,'| exit',o.returncode,'| stderr',o.stderr,'| through:',[n for n in ('anthropic_x','ANTHROPIC_UP',kept.decode()) if any(x.startswith(n.encode()+b'=') for x in e)])
for k in (b'AAA_COAGENT_BYTES',b'QA_KEEP_1',b'zz_bytes',b'B',b'C1',b'D22'):
    go(k.decode(),k,'nolc.command'); go(k.decode(),k,'base.command')
