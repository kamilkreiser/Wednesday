# evid.py: copies the evidence; a file that holds marker-shaped or secret-shaped text goes in as hex; MANIFEST last
import os,re,hashlib,sys
Q='/private/tmp/qapn-6c2db79/'; E='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_app_notes_tests/'
names='''blind_build_h.log tp2.log t1_h_1build.log t1_h_2suite.log list_h.txt t1_h_3nocapture.log t1_h_4clippy.log t1_h_5clippyv.log t1read_h.txt
t1_b_1build.log t1_b_2suite.log list_b.txt t1_b_3nocapture.log t1_b_5clippyv.log t1read_b.txt lists.txt diff_MH.txt celld.txt celll.txt diag9.txt names.txt owned.txt
expect_f.txt expect_l.txt mut_diffs.txt m_x1.log m_x2.log m_x3.log m_x4.log m_y1.log m_y2.log m_y3.log m_y2p.log m_pe.log m_y3p.log pf_build.log lf/answers.tsv lf2/answers.tsv'''.split()
names+=['s/'+n for n in sorted(os.listdir(Q+'s')) if re.search(r'\.(py|sh|rs)$',n)]
assert not os.listdir(E),'evidence folder not empty'
bad=re.compile(rb'(?m)^(<<<<<<<|=======$|>>>>>>>)|(?<![0-9a-fA-F])(?:[0-9a-fA-F]{32}|[0-9a-fA-F]{64})(?![0-9a-fA-F])|sk-ant-[A-Za-z0-9]|-----BEGIN [A-Z ]*PRIVATE')
ctl=[bad.search(b'x\n=======\n'),bad.search(b'a '+b'ab'*16+b' b'),bad.search(b'ab'*20)]; assert ctl[0] and ctl[1] and not ctl[2]
for n in names:
    if not os.path.exists(Q+n): print('ABSENT',n); continue
    b=open(Q+n,'rb').read(); out=n.replace('/','_')
    if len(b)>5_000_000:
        open(E+out+'.sha256.txt','w').write(f'{hashlib.sha256(b).hexdigest()} {len(b)} bytes, stays in {Q}{n}\n'); print('BIG',n); continue
    m=bad.search(b)
    if m or b'\0' in b: open(E+out+'.hex','w').write(b.hex()+'\n'); print('HEX',n,(m.group()[:12] if m else b'NUL'))
    else: open(E+out,'wb').write(b)
V=E[:-len('gate_app_notes_tests/')]+'gate_APP_NOTES_verdict.md'
m=[f'{hashlib.sha256(open(E+f,"rb").read()).hexdigest()}  {f}' for f in sorted(os.listdir(E))]
m.append(f'{hashlib.sha256(open(V,"rb").read()).hexdigest()}  ../gate_APP_NOTES_verdict.md')
open(E+'MANIFEST.sha256','w').write('\n'.join(m)+'\n'); print('files',len(m)-1)
