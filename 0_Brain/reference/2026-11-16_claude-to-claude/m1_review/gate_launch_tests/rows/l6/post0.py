import os
d=os.path.join('/private/tmp/ql2-68cd610/hm/l6/Library/Application Support/CoAgent','launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
n=os.path.join(d,'start-claude.command.new'); open(n,'wb').write(b'stale\n'); os.chmod(n,0o600)
