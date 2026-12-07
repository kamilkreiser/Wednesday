import os, shutil
pl=os.path.join('/private/tmp/ql2-68cd610/hm/b8/Library/Application Support/CoAgent','plugin'); dst='/private/tmp/ql2-68cd610/out/b8_plugin'
os.rename(pl,dst); os.symlink(dst,pl)
