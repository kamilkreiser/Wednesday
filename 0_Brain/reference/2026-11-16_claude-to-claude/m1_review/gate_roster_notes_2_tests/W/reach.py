import re,glob,os
L='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/rn/logs/'
for d,p in (('final/prop_head_','head'),('prop_base_','base')):
    for s in ('0xD3B07E5EED000001','0x0BADC0DE20261120','0x5EED0000DE9A0003','0x278597EEF8CFED8C','0x43B51BCA5697545A'):
        f=L+d+s+'.log'
        if not os.path.exists(f): print(p,s,'no log'); continue
        t=open(f).read(); c=lambda t:len(re.findall(r'^reach: ',t,re.M))
        print(p,s,re.findall(r"second holder forks after a first holder's pairs = (\d+)",t),'reach lines',c(t),'control +1:',c(t+'\nreach: planted\n'))
