import os
w='/private/tmp/ql2-68cd610/ws/sx/w'; os.rename(w, w+'.qa_orig'); os.makedirs('/private/tmp/ql2-68cd610/out/sx_elsewhere',exist_ok=True); os.symlink('/private/tmp/ql2-68cd610/out/sx_elsewhere', w)
