import re,os,glob,collections
Q='/private/tmp/qrn2-7c16ef9/'; s=open(Q+'c/scripts/red-controls-roster.sh').read()
def arr(n): return [l.strip().strip('"').split('|') for l in re.search(rf'^{n}=\((.*?)^\)',s,re.M|re.S).group(1).split('\n') if l.strip().startswith('"')]
R,E=arr('ROWS'),arr('EQUIV'); t=open(Q+'red.log').read()
v=re.findall(r'^(\S+)\s+(\S.*?)\s+(RED|NOT-RED)\s+([\w:]+)$',t,re.M)
print('script rows',len(R),'equiv',len(E),'| log rows',len(v),collections.Counter(x[2] for x in v),'same order/test:',[(r[0],r[2]) for r in R]==[(x[0],x[3]) for x in v])
c=t+"x  y  NOT-RED  planted::z\n"; print("control planted NOT-RED row seen",len(re.findall(r"^(\S+)\s+(\S.*?)\s+(RED|NOT-RED)\s+([\w:]+)$",c,re.M))-len(v))
print(t.split('\n')[0][:90]); print('lock',re.findall(r'^([0-9a-f]{64})',t,re.M),'exit',re.findall(r'^exit \d+',t,re.M)); print([l for l in t.split('\n') if 'GREEN' in l or 'property' in l or 'refused' in l and l.startswith('RED')])
d=Q+'tools/tmp/m3-roster/red/'; g=open(d+'green.log').read()
p=re.findall(r'Running .*?\((/.*?)\)',g); print('row logs',len(os.listdir(d)),'green Running',len(p),'under tc',sum(x.startswith(Q+'tc/') for x in p),'| green ok lines',len(re.findall(r'^test .* ok$',g,re.M)))
k=collections.defaultdict(list)
for i,r in enumerate(R): k[(r[0],r[1])].append(i)
for (a,b),l in k.items():
    if len(l)>1:
        x=open(f'{d}{a}.{b}.log').read(); print('pair',a,b,'rows',l,'log holds test of row',[i for i in l if f'test {R[i][2]} ... FAILED' in x],'compile lines',len(re.findall('Compiling coagent-roster',x)))
n0=[os.path.basename(f) for f in glob.glob(d+'*.log') if 'Compiling coagent-roster' not in open(f,errors='replace').read()]; print('logs without a roster compile line',n0)
