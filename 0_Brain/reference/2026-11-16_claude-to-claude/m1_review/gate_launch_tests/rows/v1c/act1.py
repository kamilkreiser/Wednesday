import os
p=os.path.join('/private/tmp/ql2-68cd610/hm/v1c','.local/bin/claude'); n=p+'.qa_old'; os.rename(p,n); os.symlink('/private/tmp/ql2-68cd610/sa/claude-b294',p)
