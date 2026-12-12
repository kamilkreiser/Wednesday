import re,os
a2=open(os.environ['BD']+'/2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-2_fix-round-after-no-go.md').read()
add=[l.rstrip('\n') for l in open('/private/tmp/qrn2-7c16ef9/added.txt')]
norm=lambda s:re.sub(r'\s+',' ',s.replace('`','')).strip()
A=norm(a2).replace('<date>','2026-12-12')
for i,l in enumerate(add,1):
    if not l.strip(): continue
    if norm(l) not in A: print(i,'NOT VERBATIM IN a2:',l.strip()[:150])
