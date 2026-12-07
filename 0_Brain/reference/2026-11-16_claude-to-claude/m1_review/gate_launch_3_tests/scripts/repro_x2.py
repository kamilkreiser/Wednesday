# repro_x2.py <launch file>: run the lane's launch file with its program swapped for /usr/bin/env -0 (in a copy under Q/out),
# a parent environment holding ANTHROPIC_OK=1 and a name beginning ANTHROPIC_ that holds a newline; print which ANTHROPIC names arrive.
import os, sys, subprocess, re
src=open(sys.argv[1],'rb').read()
m=re.search(rb"exec /usr/bin/env (.*?)'([^']*)' '--plugin-dir'",src); assert m
cp=src.replace(b"'"+m.group(2)+b"' '--plugin-dir'", b"'/usr/bin/env' '-0' '--plugin-dir'",1)
cp=re.sub(rb"(exec /usr/bin/env .*?'/usr/bin/env' '-0') '--plugin-dir' '[^']*'", rb"\1", cp)
p='/private/tmp/ql3-2f27833/out/repro_x2.command'; open(p,'wb').write(cp); os.chmod(p,0o700)
env={b'PATH':b'/usr/bin:/bin',b'ANTHROPIC_OK':b'1',b'ANTHROPIC_NL\nX':b'v',b'HOME':b'/private/tmp/ql3-2f27833/out'}
r=subprocess.run(['/bin/sh',p],env=env,capture_output=True,cwd='/private/tmp/ql3-2f27833/out')
names=[rec.split(b'=',1)[0] for rec in r.stdout.split(b'\0') if rec.startswith(b'ANTHROPIC_')]
print('exit',r.returncode,'ANTHROPIC names reaching the program:',names)
