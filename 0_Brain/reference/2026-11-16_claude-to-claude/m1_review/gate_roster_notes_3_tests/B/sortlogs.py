import os,re
L='/private/tmp/r3qa/logs/'; mine={'arrival.log','arrival_kill.log','B_trees.log','B_trees-r2.log','C_sort.log'}
d=re.compile(r'^2026-\d\d-\d\d \d\d:\d\d:\d\d AEDT$'); c={}
for f in sorted(os.listdir(L)):
  if f in mine: continue
  t=[x for x in open(L+f,errors='replace').read().split('\n') if x.strip()]
  if f in('N.log','W.log','E6.log'): k='PROGRAM STEP'
  elif f=='E_table.txt': k='DATA'
  elif f.startswith('prep_'): k='PREP'
  elif d.match(t[-1]) and re.match(r'^exit=\d+$',t[-2]): k='WHOLE'
  elif d.match(t[0]): k='CUT'
  else: k='NO KIND'
  c.setdefault(k,[]).append(f); print('|',f,'|',k,'|',t[-2] if k=='WHOLE' else '-','|',t[0] if d.match(t[0]) else '-','|',t[-1][:30] if d.match(t[-1]) else '-','|')
print({k:len(v) for k,v in c.items()},'total',sum(len(v) for v in c.values()))
