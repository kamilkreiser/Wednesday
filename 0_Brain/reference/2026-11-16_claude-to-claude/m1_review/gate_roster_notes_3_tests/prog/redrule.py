# the script's RED rule, each condition, over my by-hand logs; rows read from the script at N3
import re,sys
Q='/private/tmp/r3qa/'; S=open(Q+'c/scripts/red-controls-roster.sh').read().split('\n')
for ln in map(int,sys.argv[1:]):
  name,target,test,text,item=S[ln-1].strip().strip('"').split('|'); t=open(f'{Q}logs/R_{ln}.log',errors='replace').read()
  tree=f'Compiling coagent-roster v0.0.1 ({Q}n/crates/coagent-roster)'
  print(f':{ln} {name} {item} | exit not 0:',re.findall(r'^exit=(\d+)$',t,re.M),'| "test … FAILED":',f'test {test} ... FAILED' in t,'| banner:',re.findall(r'RED CONTROL BUILD \(roster\)[^\n]*',t),'| text:',text in t,'| compile line of the tree:',t.count(tree),'| Compiling',len(re.findall(r'^\s+Compiling ',t,re.M)),'| Finished',re.findall(r'Finished .* in (\S+)',t),'| target',re.findall(r'Running \S+ \((\S+?)/debug',t))
  m=re.search(r'panicked at ([^\n]+):\n([^\n]*)',t); print('   first panic',m[1],'|',m[2]); print('   text in a planted log without the panic line:',text in t.replace(m[0],''),'(control: False)')
