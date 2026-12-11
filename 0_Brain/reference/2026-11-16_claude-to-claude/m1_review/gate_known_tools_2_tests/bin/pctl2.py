import sys
sys.argv.append('--dups-numbered')
sys.path.insert(0,'/private/tmp/qkt2-88fd7ba/bin'); import pcmp
Q='/private/tmp/qkt2-88fd7ba/pout/'
x,_,_=pcmp.load(Q+'v3_p0.tsv')
lines=open(Q+'v3_p1.tsv',encoding='utf-8').read().split('\n')
pre='STATE\tmcp__plugin_coagent_link__inbox_read:open:noexcl:star\t'
idx=[i for i,l in enumerate(lines) if l.startswith(pre)]; print('occurrences',len(idx))
lines[idx[1]]=pre+'GRANT-ERR PLANTED'
open(Q+'ctl2.tsv','w',encoding='utf-8').write('\n'.join(lines))
h,_,_=pcmp.load(Q+'ctl2.tsv')
res,looser,outside,f1bad,dbad,out=pcmp.grade(x,h,'v3',quiet=True)
print('control R1-corrected:', 'fired' if any(k[1].endswith('#2') for k in outside) else 'DID NOT FIRE', [k for k in outside])
