# makes one mutant tree from an archive of N; args: name. Prints counts. The edit text lives here.
import sys,os,subprocess,re
Q='/private/tmp/qrn2-7c16ef9'; name=sys.argv[1]; repo=os.environ['repo'];N=os.environ['N']
lib='crates/coagent-roster/src/lib.rs'; loop='                for k in removed {\n'
if name=='x9':
    L=open(os.environ['R']+'/gate_roster_notes_tests/M/x9.diff').read().split('\n')
    old=[l[2:] for l in L if l.startswith('< ')]; new=[l[2:] for l in L if l.startswith('> ')]
    assert len(old)==len(new)==1; E=(lib,old[0]+'\n',new[0]+'\n')
else:
    p='if roster.removed_key_seen(&candidate.sign_pub, &candidate.noise_static)'
    E={'y2':(lib,loop,'                for k in removed.iter().take(2) {\n'),
     'yl':(lib,loop,'                for k in removed.iter().rev().take(1) {\n'),
     'yp':('crates/coagent-roster/src/proposal.rs',p,'if roster.removed_keys.values().take(1).any(|(n, s)| s == &candidate.sign_pub || n == &candidate.noise_static)'),
     'y4':(lib,loop,'                if !removed.is_empty() {\n                    valid.removed_keys.clear();\n                }\n'+loop),
     'y5':(lib,'                        .find(|m| &m.key_id == k)\n                    {\n','                        .find(|m| &m.key_id == k && m.role == Role::Guest)\n                    {\n'),
     'reach':(lib,'    let mut role_changed = Vec::new();\n    for m in &cur.members {\n','    if removed_now.len() > 1 {\n        eprintln!("QA-REACH removed_now={}", removed_now.len());\n    }\n    let mut role_changed = Vec::new();\n    for m in &cur.members {\n')}[name]
d=f'{Q}/{name}'; os.mkdir(d)
a=subprocess.Popen(['git','-C',repo,'archive',N],stdout=subprocess.PIPE); subprocess.run(['tar','-x','-C',d],stdin=a.stdout,check=True)
f=f'{d}/{E[0]}'; b=open(f).read(); o=b.count(E[1]); n0=b.count(E[2]); assert o==1 and (b+E[1]).count(E[1])==2,o
c=b.replace(E[1],E[2]); open(f,'w').write(c)
k = 0 if name not in('y4','reach') else 'contained in new'
print(name,'old before',o,'control doubled 2; new before',n0,'; new after',c.count(E[2]),'old after',c.count(E[1]),'' if k==0 else '(the old text is part of the new)')
