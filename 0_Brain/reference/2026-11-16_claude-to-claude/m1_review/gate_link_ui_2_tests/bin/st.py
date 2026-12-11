# usage: python3 -B st.py "<new last line>" < body  (body appended before last line)
import sys
p='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_LINK_UI_2.md'
L=open(p).read().rstrip('\n').split('\n')
body=sys.stdin.read().rstrip('\n')
L=L[:-1]+([body,''] if body else [])+[sys.argv[1]]
open(p,'w').write('\n'.join(L)+'\n')
