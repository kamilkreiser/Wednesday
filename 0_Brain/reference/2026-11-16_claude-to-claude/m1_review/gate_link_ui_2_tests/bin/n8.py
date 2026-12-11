import sys,re,hashlib,subprocess
# argv: repo H0 H plantfile needle...
repo,h0,h,plant=sys.argv[1:5]; needles=sys.argv[5:]
d=subprocess.run(['git','-C',repo,'diff',h0,h],capture_output=True,text=True).stdout.split('\n')
lines=[];f=None;ln=0
for x in d:
    if x.startswith('+++ '): f=x[6:]; continue
    m=re.match(r'@@ -\S+ \+(\d+)',x)
    if m: ln=int(m.group(1)); continue
    if x.startswith('+'): lines.append((f,ln,x[1:])); ln+=1
    elif x.startswith(' '): ln+=1
msgs=subprocess.run(['git','-C',repo,'log','--format=%B',h0+'..'+h],capture_output=True,text=True).stdout.split('\n')
lines+= [('COMMIT-MSG',i+1,x) for i,x in enumerate(msgs)]
lines+= [('PLANT',i+1,x) for i,x in enumerate(open(plant).read().split('\n'))]
print('added diff lines', sum(1 for l in lines if l[0] not in('COMMIT-MSG','PLANT')), 'blank', sum(1 for l in lines if l[0] not in('COMMIT-MSG','PLANT') and not l[2].strip()), 'commit-msg lines', sum(1 for l in lines if l[0]=='COMMIT-MSG'), 'plant lines', sum(1 for l in lines if l[0]=='PLANT'))
for n in needles:
    hh=hashlib.sha256(n.encode()).hexdigest()[:12]
    hits=[l for l in lines if n.lower() in l[2].lower()]
    real=[l for l in hits if l[0]!='PLANT']; pl=[l for l in hits if l[0]=='PLANT']
    print('needle',hh,'hits',len(real),'plant-hits',len(pl), ' '.join('%s:%d'%(l[0],l[1]) for l in real[:8]))
cs=re.compile(r'[0-9]{1,8}(-[a-z]{1,32}){3}')
for l in lines:
    if cs.search(l[2]): print('code-shape', '%s:%d'%(l[0],l[1]))
