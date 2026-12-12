import re,sys
Q='/private/tmp/qrn2-7c16ef9/'
rows=[l.strip().strip('"').split('|') for l in open(Q+'n/scripts/red-controls-roster.sh').read().split('\n')[160:164]]
for n,(c,tg,test,txt,item) in zip(range(161,165),rows):
    t=open(Q+f'R_{n}.log',errors='replace').read()
    failed=bool(re.search(rf'^test {re.escape(test)} \.\.\. FAILED',t,re.M)) or (test+' ... FAILED' in t); L=t.split('\n')
    pk=next((i for i,l in enumerate(L) if 'panicked at' in l),None)
    print(n,item,c,tg,'\n   FAILED',failed,'| banner',bool(re.search(rf'RED CONTROL BUILD \(roster\).*{c}',t)),'| text in log',txt in t,'| compile',re.findall(r'Compiling coagent-roster.*',t),'\n   Compiling',len(re.findall(r'^\s*Compiling ',t,re.M)),re.findall(r'Finished .*',t),'|',L[pk] if pk is not None else None,'|',L[pk+1][:200] if pk is not None else None,'| result',re.findall(r'^test result.*',t,re.M))
