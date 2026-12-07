import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/s10/Library/Application Support/CoAgent','settings.json'); q='/private/tmp/ql2-68cd610/out/'+os.path.basename('/private/tmp/ql2-68cd610/rows/s10')+'_settings_prev.json'
os.rename(p,q)
c=bytes.fromhex('').replace(b'%%WS%%',os.fsencode('/private/tmp/ql2-68cd610/ws/s10/w'))
if False:
    t='/private/tmp/ql2-68cd610/out/'+os.path.basename('/private/tmp/ql2-68cd610/rows/s10')+'_target.json'; open(t,'wb').write(c); os.chmod(t,0o600); os.symlink(t,p)
elif True:
    os.mkdir(p,0o700)
else:
    open(p,'wb').write(c); os.chmod(p,384)
