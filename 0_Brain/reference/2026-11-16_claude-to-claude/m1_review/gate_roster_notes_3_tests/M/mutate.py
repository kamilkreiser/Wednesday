# mutate.py <name> : applies one edit by text to Q/<tree>; counts printed
import sys,re
Q='/private/tmp/r3qa'; EV2='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_roster_notes_2_tests/M/'
lib='crates/coagent-roster/src/lib.rs'; prop='crates/coagent-roster/src/proposal.rs'
FOR='                for k in removed {\n'; FIND='                        .find(|m| &m.key_id == k)\n'; LET='            if let Applied::Advanced { removed, .. } = &change {\n'
INS='                        valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub));\n'
own={
 'a1':(lib,FOR,"                if !removed.is_empty()\n                    && self.current.signed.body.removed.last().map(|r| r.at_version)\n                        != Some(self.current.signed.body.version)\n                {\n                    valid.removed_keys.clear();\n                }\n"+FOR),
 'a2':(lib,FIND,"                        .find(|m| &m.key_id == k && (m.role == Role::Guest || self.current.removed_keys.is_empty()))\n"),
 'a3':(lib,FOR,"                for k in removed.iter().take(3) {\n"),
 'o1':(lib,FOR,"                if removed.len() > 1 {\n                    valid.removed_keys.clear();\n                }\n"+FOR),
 'o2':(lib,LET+FOR,"            if let Applied::Advanced { removed, added, .. } = &change {\n                for k in removed.iter().filter(|_| added.is_empty()) {\n"),
 'o3':(lib,INS,"                        if valid.removed_keys.len() < 3 {\n                            valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub));\n                        }\n")}
files={'qm1':'y4','qm3':'y5','y2':'y2','x9':'x9','yl':'yl','yp':'yp'}
def edit(n):
  if n in own: return own[n]
  L=open(EV2+files[n]+'.diff',encoding='utf-8').read().split('\n'); assert L[0].startswith('diff -r --no-dereference ')
  p=prop if 'proposal.rs' in L[0] else lib
  lt=''.join(l[2:]+'\n' for l in L[2:] if l.startswith('< ')); gt=''.join(l[2:]+'\n' for l in L[2:] if l.startswith('> '))
  m=re.match(r'^(\d+)(?:,\d+)?([ac])',L[1])
  if m[2]=='c': return p,lt,gt
  old=open(f'{Q}/n/{p}').read().split('\n')[int(m[1])]+'\n'; assert not lt
  return p,old,gt+old
if __name__=='__main__':
  n=sys.argv[1]; tree=sys.argv[2] if len(sys.argv)>2 else n
  p,o,w=edit(n); f=f'{Q}/{tree}/{p}'; s=open(f,encoding='utf-8').read()
  b=(s.count(o),s.count(w)); print(n,p,'before old/new',b,'control doubled',(s+o).count(o) if not o.startswith('zz') else 0)
  assert b==(1,0); t=s.replace(o,w); open(f,'w',encoding='utf-8').write(t); print('after new/old',(t.count(w),t.count(o)))
