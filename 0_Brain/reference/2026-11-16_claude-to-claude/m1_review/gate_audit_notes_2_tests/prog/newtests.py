import subprocess,re,sys
repo='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
def count(a,b):
    d=subprocess.run(['git','-C',repo,'diff','-U0',a,b,'--','crates'],capture_output=True,check=True).stdout.decode()
    add=[l[1:] for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
    t=[i for i,l in enumerate(add) if l.strip()=='#[test]']; ig=sum(l.strip()=='#[ignore]' for l in add)
    names=[]
    for i in t:
        for l in add[i+1:i+5]:
            m=re.match(r'\s*fn (\w+)',l)
            if m: names.append(m.group(1)); break
    return len(t),ig,names
print('X..N',count('7cacbcfd41d53a6f151aad16a73a9f774667f0a1','77bac8fe342578f5c97a4aa2c2ad16d639d9a031'))
c=count('82617aeec08413eade5180d3596ca2eebd44e22b','190b740a40f5fed5a84cadeaf1ee7ae92a881c1e'); print('control B..H',c[0],c[1])
