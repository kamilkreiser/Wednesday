"""Assembles the verdict from verdict_body.md, the logs, g.out and STATUS. usage: build.py <MG sha> [write]"""
import re,sys,os,glob,subprocess
sys.path.insert(0,'/private/tmp/qn2/prog')
from ev import PAT
Q='/private/tmp/qn2/'; N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031'; MG=sys.argv[1]; assert re.fullmatch('[0-9a-f]{40}',MG)
REV='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/'
E=REV+'gate_audit_notes_2_tests/'
ST=open('/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md').read()
v1=open(REV+'gate_AUDIT_NOTES_verdict.md','rb').read().split(b'\n')[0]
dash=b'\xe2\x80\x94'; assert v1.count(dash)==1
L1='VERDICT: NO GO '+v1[v1.index(dash):v1.index(dash)+3].decode()+' head '+N
L2=f"`main` was not `M`: origin's `main` read {MG} at both of this seat's reads (17:33 and the last read, section (G)); every result below is of `N` itself, and no merge was made."
def whole(m):
    s=open(f'{Q}whole_{m}.log',errors='replace').read()
    r=[tuple(map(int,x)) for x in re.findall(r'^test result: \w+\. (\d+) passed; (\d+) failed; (\d+) ignored',s,re.M)]
    ex=re.findall(r'^STEP .*exit (\d+)',s,re.M); bad=[l for l in s.split('\n') if 'panicked at' in l or re.match(r'^test .* FAILED$',l)]
    t=re.search(rf'\(M\) {m} whole crate: start (\S+)',ST)[1],re.search(rf'\(M\) {m} whole crate: end (\S+?),',ST)[1]
    print(m,len(r),[sum(x[i] for x in r) for i in range(3)],'exits',ex,'bad',bad[:5],t,'own tree',f'(/private/tmp/qn2/{m}/crates/coagent-audit)' in s or 'reused target')
    assert ex==['0'] and not bad and sum(x[1] for x in r)==0
    return '{} / {} / {} ({}-{})'.format(*[sum(x[i] for x in r) for i in range(3)],*t)
b=open(Q+'prog/verdict_body.md').read()
def rep(o,n):
    global b
    assert b.count(o)==1,(o,b.count(o)); b=b.replace(o,n)
rep('@@YA@@',whole('ya')); rep('@@Y1@@',whole('y1')); rep('@@MG8@@','`'+MG[:8]+'`')
rep('@@G@@',open(Q+'prog/g_words.md').read().strip())
rep('@@MR@@',open(Q+'prog/mr_words.md').read().strip())
rep('@@CUT@@','Nothing that RULED 1 forbids to cut was cut; of what it allows, the whole-crate run of Y3 was not made.')
rep('@@DU@@','`Q` holds '+subprocess.run(['du','-sh',Q],capture_output=True,text=True).stdout.split()[0]+'.')
hx=sorted(os.path.relpath(p,E) for p in glob.glob(E+'**/*.hex',recursive=True)); d={}
for p in hx: d.setdefault(os.path.dirname(p),[]).append(os.path.basename(p)[:-4])
rep('@@HEX@@','\n'.join(f'- `{k}/`: '+', '.join(f'`{x}`' for x in v) for k,v in d.items()))
rep('Whole in STATUS, lines 29-97; what became of each item:','The list whole is Appendix B; what became of each item:')
rep('The run table is in STATUS, lines 117-152 (32 rows).','The run table (32 rows) is Appendix A.')
rep('The `htpasswd` sentence clause by clause is in STATUS ("(W) the words").','The `htpasswd` sentence clause by clause is Appendix C.')
rep('three `cd` in my own shell that wrote nothing; some notes written by heredoc; one `cd` into `/private/tmp` and back.','four `cd` in the seats\' own shells (two by each seat), none of which wrote anything; some notes written by heredoc, and some of the check\'s own notes changed by `sed -i`.')
def cut(a,z): i=ST.index(a); return ST[i:ST.index(z,i)].strip()
A=cut('## (E) RUN TABLE','IN PROGRESS: (E) table written'); B=cut('## BLIND LIST','BLIND LIST complete:'); C=cut('**The htpasswd sentence** (`docs/AUDIT.md`','**The other added sentences.**')
b+='\n## Appendix A: the run table of (E), as written 14:38 to 14:41 (`wt` = the lane\'s worktree)\n'+A.split('\n',1)[1]+'\n\n## Appendix B: the BLIND LIST, as written before 14:37:05\n'+B.split('\n',1)[1]+'\n\nBLIND LIST complete: 2026-12-12 14:37:05 AEDT\nAFTER-BLIND first opened: 2026-12-12 14:37:05 AEDT\n\n## Appendix C: the `htpasswd` sentence clause by clause ([n] = line n of `rd/items.hex`)\n'+C+'\n'
out=L1+'\n'+L2+'\n'+b.lstrip('\n')
assert '@@' not in out.replace('@@ -771,2 +771,7 @@',''),re.findall('@@.{0,20}',out)
m=PAT.search(out.encode()); assert not m,(m,out[max(0,m.start()-80):m.start()])
p=REV+'gate_AUDIT_NOTES_2_verdict.md' if 'write' in sys.argv else Q+'prog/verdict_try.md'
open(p,'w').write(out); print('wrote',p,len(out),'bytes',out.count('\n'),'lines'); print(out[:420])
