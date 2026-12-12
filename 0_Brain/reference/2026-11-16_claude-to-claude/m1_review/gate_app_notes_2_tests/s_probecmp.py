"""The probe's answers in each mutant copy against N3's (pf_run.log)."""
import re
L='/private/tmp/qa2n/logs/'
def t(f): return open(L+f+'.log',encoding='utf-8',errors='replace').read()
def rules(s): return dict(re.findall(r'^QA\t([\w-]+)\t(None|Some\(\w+\))$',s,re.M))
def end(s,n):
    m=re.search(r'test '+n+r' \.\.\. (.*?)\nok$',s,re.S|re.M); return [l[3:] for l in m.group(1).splitlines() if l.startswith('QA\t')] if m else None
n=rules(t('pf_run')); print('N3 rows',len(n))
for k in('bm1p','p1','p2'):
    s=t(k+'_run'); r=rules(s); print(k,'rows',len(r),'same set',set(r)==set(n),'| differ:',{a:(n[a],r[a]) for a in n if r.get(a)!=n[a]},'|',re.findall(r'test result: .*',s),'| compiled in run:',len(re.findall('Compiling',s)),'| build compiled:',re.findall(r'Compiling coagent-app v0\.0\.1 \(([^)]*)\)',t(k+'_build')))
for x in('zz_end_no_record','zz_end_other_settings'):
    a,b=end(t('pf_run'),x),end(t('p3_run'),x); print('p3',x,'same as N3:',a==b)
    if a!=b: [print('   N3:',i,'| mutant:',j) for i,j in zip(a or [],b or []) if i!=j]; print('   lines',len(a or []),len(b or []))
s=t('p3_run'); print(re.findall(r'test result: .*',s),re.findall(r'panicked.*',s),'build compiled:',re.findall(r'Compiling coagent-app v0\.0\.1 \(([^)]*)\)',t('p3_build')))
