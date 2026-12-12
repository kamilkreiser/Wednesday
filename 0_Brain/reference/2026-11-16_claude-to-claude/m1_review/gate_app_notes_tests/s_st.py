# usage: st.py <text file> | st.py -l "<line>" ; inserts before the last line (the status line) of my STATUS; optional -s "<last line>"
import sys,subprocess
P='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES.md'
s=open(P).read().rstrip('\n').split('\n'); last=s.pop()
a=sys.argv[1:]; now=subprocess.run(['date'],capture_output=True,text=True).stdout.strip()
add=[]
while a:
    k=a.pop(0)
    if k=='-l': add.append('- '+now+': '+a.pop(0))
    elif k=='-s': last=a.pop(0)
    else:
        t=open(k).read()
        if '@@OWNED@@' in t: t=t.replace('@@OWNED@@',open('/private/tmp/qapn-6c2db79/owned.txt').read())
        add.append(t.rstrip('\n'))
while s and not s[-1].strip(): s.pop()
open(P,'w').write('\n'.join(s+add+['',last])+'\n')
