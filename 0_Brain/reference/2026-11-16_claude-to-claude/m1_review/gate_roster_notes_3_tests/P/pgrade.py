import re
Q='/private/tmp/r3qa/logs/'; base=None
for i,m in zip(range(1,8),('N3','A-I','A-J','A-K','O-1','O-2','O-3')):
  t=open(f'{Q}P_p{i}.log').read(); b=open(f'{Q}P_p{i}_build.log').read()
  a=dict((x,(int(p),int(q))) for x,p,q in re.findall(r'QA3 (\S+) asked (\d+) back (\d+)',t)); base=base or a
  L=set(re.findall(r'QA3 (\S+ \S+ \S+ \S+): (.*)',t)); base_l=globals().setdefault('bl',L)
  print(f'P_p{i} {m}: compile line of the copy {b.count(f"Compiling coagent-roster v0.0.1 (/private/tmp/r3qa/p{i}/crates/coagent-roster)")}, light run Compiling {t.count("Compiling ")}; asked {sum(x[0] for x in a.values())} back {sum(x[1] for x in a.values())}; back where:',{k:f'{v[1]} of {v[0]}' for k,v in a.items() if v[1]},'| answers unlike N3:',len(L-base_l),'| p12',[r for k,r in re.findall(r'QA3 (starts-between [^:]+): (.*)',t)],'| p13',[r[:20] for k,r in re.findall(r'QA3 (other-place [^:]+): (.*)',t)],'|',re.findall(r'test result: [^;]+; \d+ failed',t))
