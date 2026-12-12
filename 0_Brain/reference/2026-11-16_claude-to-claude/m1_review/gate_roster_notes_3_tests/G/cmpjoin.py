import re,collections
L='/private/tmp/r3qa/logs/'
def per(f):
  t=open(L+f,errors='replace').read(); d=collections.Counter(); cur=None
  for r,p,x,i in re.findall(r'(?:Running (\S+(?: \S+)?) \(|Doc-tests \S+)|test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored',t): pass
  cur='';o=[]
  for m in re.finditer(r'Running ([^\n]+?) \(\S*?/build/(coagent-\w+)/|Doc-tests (\S+)|test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored',t):
    if m[4] is None: cur=(m[2] or m[3].replace('_','-'))+' '+(m[1] or 'doc')
    else: o.append((cur,int(m[4]),int(m[5]),int(m[6])))
  return o,collections.Counter(re.findall(r'^test (\S+)(?: - [^\n]*?)? \.\.\. ok$',t,re.M)),t
s,_,_=per('S_suite.log'); a,na,_=per('GA_suite.log'); b,nb,_=per('GB_tests.log')
print('S binaries',len(s),'tree A',len(a),'same binaries with the same counts',sorted(s)==sorted(a),'| control, one dropped',sorted(s)[1:]==sorted(a))
r=lambda o: sorted(x for x in o if x[0].startswith('coagent-roster')); print('roster binaries: S',len(r(s)),sum(x[1] for x in r(s)),'tree B',len(r(b)),sum(x[1] for x in r(b)),'equal',r(s)==r(b))
lst=collections.Counter(re.findall(r'^(\S+): test$',open('/private/tmp/r3qa/list_n3.txt').read(),re.M)); print('names of my list not ok on tree A',list((lst-na).elements()))
print('tree B by crate',{c:sum(x[1] for x in b if x[0].startswith(c)) for c in ('coagent-roster','coagent-audit')})
