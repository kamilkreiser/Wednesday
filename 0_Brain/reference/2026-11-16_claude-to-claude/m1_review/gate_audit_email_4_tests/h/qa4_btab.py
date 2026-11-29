# (b)(i) survivor table of my corpus cq, section I, by host kind x join class x local part (from qa4_diff --surv tsv)
import sys
from collections import defaultdict
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
g=defaultdict(lambda:[0]*5)
KEEP=set(['J'+c for c in '=~!$*+-_%']+['nothing','@'])
for sec,tpl,n,bs,hs,bd,hd,ex in rows:
    if sec!='I': continue
    hk,host,join,pl,dl=tpl.split('|'); port=':' in host.split('//')[1].replace('[::1]','').replace('[fe80::1%25en0]','')
    if join=='J:': jc='colon'
    elif join in KEEP: jc='kept-join (= ~ ! $ * + - _ % @ nothing)'
    elif join.startswith('fmt'): jc='format char'
    elif join.startswith('pct'): jc='percent form'
    elif join.startswith('json'): jc='JSON escape'
    elif join.startswith('b') and chr(int(join[1:],16)).isalnum(): jc='letter/digit'
    elif join.startswith('b') and int(join[1:],16)<0x20 or join=='b7f': jc='control byte'
    else: jc='other byte '+(repr(chr(int(join[1:],16))) if join.startswith('b') else join)
    k=(hk+(' +port' if port else ''),jc,dl); a=g[k]; a[0]+=int(n);a[1]+=int(bs);a[2]+=int(hs);a[3]+=int(bd);a[4]+=int(hd)
for k in sorted(g):
    a=g[k]
    if 'other byte' in k[1] and a[1]==a[2]==a[3]==a[4]==0: continue
    print(' | '.join(k),'|',a[0],'| shown',a[1],'->',a[2],'| domain',a[3],'->',a[4])
