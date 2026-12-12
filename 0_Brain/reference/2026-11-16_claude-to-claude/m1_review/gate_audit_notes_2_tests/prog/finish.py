"""Manifest of the evidence folder, its check, a last scan, then the closing STATUS lines (loop must be stopped first)."""
import os,sys,hashlib
sys.path.insert(0,'/private/tmp/qn2/prog')
from ev import PAT
R='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/'; E=R+'gate_audit_notes_2_tests'
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md'
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
fs=sorted(os.path.relpath(os.path.join(d,f),E) for d,_,x in os.walk(E) for f in x if f!='MANIFEST.sha256')
hit=[f for f in fs if PAT.search(open(E+'/'+f,'rb').read())]; big=[f for f in fs if os.path.getsize(E+'/'+f)>5_000_000]
V=R+'gate_AUDIT_NOTES_2_verdict.md'; v=open(V,'rb').read(); l1=v.split(b'\n')[0].decode()
print('files',len(fs),'scan hits',hit,'over 5 MB',big,'verdict hit',bool(PAT.search(v)))
assert not hit and not big and not PAT.search(v)
assert l1.encode()==b'VERDICT: NO GO \xe2\x80\x94 head 77bac8fe342578f5c97a4aa2c2ad16d639d9a031'
open(E+'/MANIFEST.sha256','w').write(''.join(f'{h(E+"/"+f)}  {f}\n' for f in fs))
m=[l.split('  ',1) for l in open(E+'/MANIFEST.sha256').read().splitlines()]; assert len(m)==len(fs) and all(h(E+'/'+f)==a for a,f in m); print('manifest verified',len(m))
open(S,'a').write(f'\nThe verdict is `{V}` ({len(v)} bytes, sha256 `{h(V)}`); evidence `gate_audit_notes_2_tests/`: {len(fs)} files and `MANIFEST.sha256`, each re-hashed equal; scan for secret-shaped strings: none but in `.hex`. NO GO reasons: N2 (four wrong forms of the rewritten name rule pass every test of the audit crate) and N3 (`htpasswd -b` forms the lane\'s orders name as masked are shown; older code). My status loop was stopped by its pid. Nothing removed, merged, pushed or sent.\n\nVERDICT WRITTEN: {l1}\n')
