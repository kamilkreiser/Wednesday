import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/s4/Library/Application Support/CoAgent','settings.json'); q='/private/tmp/ql2-68cd610/out/'+os.path.basename('/private/tmp/ql2-68cd610/rows/s4')+'_settings_prev.json'
os.rename(p,q)
c=bytes.fromhex('7b2276223a312c22776f726b7370616365223a6e756c6c2c226578636c756465223a22227d').replace(b'%%WS%%',os.fsencode('/private/tmp/ql2-68cd610/ws/s4/w'))
if False:
    t='/private/tmp/ql2-68cd610/out/'+os.path.basename('/private/tmp/ql2-68cd610/rows/s4')+'_target.json'; open(t,'wb').write(c); os.chmod(t,0o600); os.symlink(t,p)
elif False:
    os.mkdir(p,0o700)
else:
    open(p,'wb').write(c); os.chmod(p,384)
