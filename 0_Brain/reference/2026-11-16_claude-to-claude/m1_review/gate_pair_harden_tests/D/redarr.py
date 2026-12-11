import sys,re,hashlib
def arr(t):
    m=re.search(r'const RED: &\[&str\] = &\[(.*?)\];',t,re.S); return m.group(1) if m else None
vals=[]
for f in sys.argv[1:]:
    a=arr(open(f).read()); vals.append(a); print(f.split('/')[-1], hashlib.sha256(a.encode()).hexdigest()[:16], len(re.findall(r'"[^"]+"',a)))
print('ALL EQUAL' if len(set(vals))==1 else 'DIFFER')
