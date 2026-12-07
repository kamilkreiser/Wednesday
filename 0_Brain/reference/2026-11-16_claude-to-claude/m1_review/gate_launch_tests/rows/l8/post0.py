import os
d=os.path.join('/private/tmp/ql2-68cd610/hm/l8/Library/Application Support/CoAgent','launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
n=os.path.join(d,'start-claude.command.new'); os.mkdir(n,0o700); open(os.path.join(n,'f'),'wb').write(b'inner\n')
