import re,collections,sys
C=lambda s:collections.Counter(re.findall(r'^(.*): test$',s,re.M))
h=open(sys.argv[2]).read(); n=open(sys.argv[1]).read(); a,b=C(h),C(n)
print('H',sum(a.values()),'N',sum(b.values()),'H-N',dict(a-b),'N-H',dict(b-a)); print('control (one name added to a copy of H):',dict(C(h+'planted_name: test\n')-b))
