import re,glob,os
D='/private/tmp/qrn2-7c16ef9/n/crates/coagent-daemon/tests'
names=set()
for f in glob.glob(D+'/**/*.rs',recursive=True):
    t=open(f).read()
    # names given to a daemon or a folder of the run: any call on run./r. whose first argument is a string, and join("...") of a run root
    for m in re.finditer(r'(?:\.(?:start\w*|daemon\w*|spawn\w*|add\w*|launch\w*|host\w*|join\w*)|\bdir)\(\s*"([^"\n]{1,60})"',t): names.add(m.group(1))
names=[n for n in names if not re.search(r'\s|:|\{',n)]
names.sort(key=len,reverse=True)
b='/private/tmp/qrn2-7c16ef9/tools/tmp/m1-daemon/'+'0'*8+'/'
print(len(b),names[:25]); 
s=[n for n in names if '/' not in n and '.' not in n]
n=s[0]; p=b+n+'/ipc/daemon.sock'; print(n,len(p)); print('name length that would pass 103:',103-len(b)-len('/ipc/daemon.sock'))
print('project own prefix',len("/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools"),'ours',len('/private/tmp/qrn2-7c16ef9/tools'))
