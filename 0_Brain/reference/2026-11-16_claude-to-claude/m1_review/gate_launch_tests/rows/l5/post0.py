import os
d=os.path.join('/private/tmp/ql2-68cd610/hm/l5/Library/Application Support/CoAgent','launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
v='/private/tmp/ql2-68cd610/out/victim'; open(v,'wb').write(b'victim bytes\n'); os.chmod(v,0o600)
os.symlink(v, os.path.join(d,'start-claude.command.new'))
