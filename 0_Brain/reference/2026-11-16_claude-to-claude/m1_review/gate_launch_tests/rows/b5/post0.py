import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/b5/Library/Application Support/CoAgent','plugin/.mcp.json'); d=bytearray(open(p,'rb').read()); d[0]^=0x01; m=os.stat(p).st_mode
open(p,'wb').write(bytes(d))
