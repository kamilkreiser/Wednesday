import re,sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
corr=[i for i,l in enumerate(L) if l.startswith('- Correction (')]
first=[i for i,l in enumerate(L) if re.match(r'- Correction \(lane GATE-BIND-B fix round,',l)]
new=[i for i,l in enumerate(L) if re.match(r'- Correction \(lane GATE-BIND-B second fix round,',l)]
print('first-round lines',[i+1 for i in first],'new lines',[i+1 for i in new])
def entry_first_words(l):
    m=re.match(r'\s*- (\[[ x]\] )?(.*)$',l); return m.group(2) if m else None
def find(q):
    return [i+1 for i,l in enumerate(L) if i not in corr and not l.startswith('  ') and entry_first_words(l) is not None and entry_first_words(l).startswith(q)]
def parse(l):
    m=re.search(r'\): in the entry "(.*?) …", "([^"]+)": ',l); return (m.group(1),m.group(2)) if m else None
for i in new:
    q,field=parse(L[i])
    hits=find(q); print('line',i+1,'field',field,'entry quote found at',hits,'count',len(hits))
    for k in (0,len(q)//2,len(q)-1):
        c=q[:k]+('#' if q[k]!='#' else '@')+q[k+1:]
        print('   control byte',k,'->',len(find(c)))
    h=hits[0]-1; block=[]
    j=h+1
    while j<len(L) and L[j].startswith('  '): block.append((j+1,L[j])); j+=1
    print('   field in that entry:',[n for n,l in block if l.strip().startswith('- '+field)])
    same=[j+1 for j in first if parse(L[j]) and parse(L[j])==(q,field)]
    loose=[j+1 for j in first if q in L[j] and '"%s"'%field in L[j]]
    print('   earlier correction lines naming same entry+field: parsed',same,'loose',loose)
    alln=[j+1 for j in corr if j<i and j not in new and q in L[j] and '"%s"'%field in L[j]]
    print('   (all earlier correction lines in file, any lane)',alln)
    print('   control other field:',[j+1 for j in first if parse(L[j])==(q,field+'x')])
