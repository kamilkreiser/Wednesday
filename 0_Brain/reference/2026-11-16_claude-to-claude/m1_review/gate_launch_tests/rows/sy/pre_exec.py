import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/sy/Library/Application Support/CoAgent','settings.json'); os.rename(p,'/private/tmp/ql2-68cd610/out/sy_settings_prev.json')
open(p,'wb').write(b'{"v":1,"workspace":"/private/tmp/ql2-68cd610/out"}'); os.chmod(p,0o600)
