# builds the verdict from the parts under Q; every @X@ must be filled by fill.json
import json,re
Q='/private/tmp/qapn-6c2db79/'; rd=lambda n:open(Q+n,encoding='utf8').read().rstrip('\n')
F=json.load(open(Q+'fill.json'))
t=rd('verdict_head.md')
for k,f in {'@@BLIND@@':'blind_out.md','@@CMP@@':'s/cmp.md','@@CELLD@@':'celld.txt','@@CELLL@@':'celll_show.txt','@@ITEMS@@':'items.md','@@WORDS@@':'words.md','@@FIND@@':'findings.md','@@OWNER@@':'owner.md'}.items():
    assert t.count(k)==1,k
    b=rd(f)
    if f.endswith('.txt'): b='```\n'+b+'\n```'
    t=t.replace(k,b)
for k,v in F.items(): t=t.replace('@'+k+'@',v)
t=t.replace('{DASH}','—')
left=re.findall(r'@[A-Z0-9]+@',t); assert not left,left
assert not re.search(r'(?m)^(<<<<<<<|=======$|>>>>>>>)',t)
open('/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_APP_NOTES_verdict.md','w',encoding='utf8').write(t+'\n')
print(t.split('\n')[0]); print(len(t))
