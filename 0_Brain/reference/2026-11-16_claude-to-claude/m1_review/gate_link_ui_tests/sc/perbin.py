import re,sys,collections
def per(path):
    cur='?'; c=collections.Counter(); f=collections.Counter(); res={}
    for l in open(path,errors='replace'):
        m=re.search(r'Running (\S+)',l)
        if m and l.strip().startswith('Running'): cur=m[1].split('/')[-1]; cur=re.sub(r'-[0-9a-f]{16}$','',cur) if '(' not in cur else cur
        if l.strip().startswith('Running'):
            m2=re.search(r'Running (?:unittests )?(\S+)',l); cur=m2[1]
        if 'Doc-tests' in l: cur='Doc-tests'
        if re.search(r'control [^ ]+ fired',l,re.I): c[cur]+=1
        if re.search(r'fired',l,re.I): f[cur]+=1
        m=re.search(r'test result: \w+\. (\d+) passed',l)
        if m: res.setdefault(cur,[]).append(int(m[1]))
    return c,f,res
a=per(sys.argv[1]); b=per(sys.argv[2])
keys=sorted(set(a[0])|set(b[0])|set(a[2])|set(b[2])|set(a[1])|set(b[1]))
for k in keys:
    if a[0][k]!=b[0][k] or a[1][k]!=b[1][k] or a[2].get(k)!=b[2].get(k):
        print(f'{k}: ruleA H {a[0][k]} M {b[0][k]} | fired-any H {a[1][k]} M {b[1][k]} | results H {a[2].get(k)} M {b[2].get(k)}')
