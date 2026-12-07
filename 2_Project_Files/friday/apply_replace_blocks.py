import re,sys
findings,target=sys.argv[1],sys.argv[2]
f=open(findings).read(); t=open(target).read()
blocks=re.findall(r'### REPLACE (\d+)[^\n]*\n<<<OLD\n(.*?)\nOLD>>>\n<<<NEW\n(.*?)\nNEW>>>',f,re.S)
print('blocks parsed',len(blocks),'; headings in file',len(re.findall(r'^### REPLACE ',f,re.M)))
assert len(blocks)==len(re.findall(r'^### REPLACE ',f,re.M))
for n,o,nw in blocks:
    c=t.count(o); assert c==1,(n,c)
for n,o,nw in blocks:
    c=t.count(o); assert c==1,('second pass',n,c)
    t=t.replace(o,nw)
open(target,'w').write(t)
print('applied',len(blocks),'final bytes',len(t.encode()),'lines',t.count('\n'))
print('braces left:',sorted(set(re.findall(r'\{\{[A-Z_0-9]+\}\}',t))))
