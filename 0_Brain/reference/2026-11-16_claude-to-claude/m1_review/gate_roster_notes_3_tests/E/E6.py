import re,glob,collections
L='/private/tmp/rn3-bfbcfe/logs/'; Q='/private/tmp/r3qa/'
mine=collections.Counter(re.findall(r'^(\S+): test$',open(Q+'list_n3.txt').read(),re.M))
src=re.findall(r'#\[test\]\s+fn (\w+)',open(Q+'n/crates/coagent-roster/tests/rn_removed_keys.rs').read())
for p in sorted(glob.glob(L+'*.log')):
  t=open(p,errors='replace').read(); n=p.split('/')[-1]
  l=collections.Counter(re.findall(r'^(\S+): test$',t,re.M))
  if sum(l.values())>50: print(n,'names',sum(l.values()),'lane-mine',list((l-mine).elements()),'mine-lane',list((mine-l).elements()))
  r=re.findall(r'^test (\S+)(?: - [^\n]*?)? \.\.\. ',t,re.M)
  tr=re.findall(r'test result: \w+\. (\d+) passed; (\d+) failed',t)
  if r: print(n,'tests',len(r),'not in my --list or crypto',[x for x in r if x not in mine][:0] , 'rn tests equal the source:',sorted(x for x in r if x.startswith('rn_'))==sorted(src),'totals',sum(int(a) for a,b in tr),sum(int(b) for a,b in tr),'panics',re.findall(r'panicked at [^\n]*?(rn_removed_keys\.rs:\d+:\d+)',t))
