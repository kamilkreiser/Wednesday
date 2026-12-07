#!/usr/bin/env python3
# pr5_fill.py - fills the three placeholders of the PAIR-RESTART landing order (ADDENDUM-5) from the
# merge check's own output file. Usage: pr5_fill.py <HH:MM of a fresh ls-remote that showed main fcfe303f and pair-restart d0da59ae>
# Refuses unless the output file ENDS with the OK line for d0da59ae and MERGE_CHECK_EXIT 0. One-off, 2026-12-07.
import sys,re
L='d0da59aec5c374bf5ac842114ee28b52375f5e95'
out=[l for l in open('/private/tmp/mc-pr4d0.out').read().splitlines() if l.strip()]
ok='MERGE CHECK OK pair-restart '+L
assert len(out)>=2 and out[-2]==ok and out[-1]=='MERGE_CHECK_EXIT 0', ('merge check not OK; last lines:',out[-3:])
t=sys.argv[1]; assert re.fullmatch(r'\d\d:\d\d',t)
p='/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-5_landing-fcfe303.md'
s=open(p).read()
for k,v in (('{{MC_OK_LINE}}',ok),('{{MC_EXIT_LINE}}','MERGE_CHECK_EXIT 0'),('{{LSREMOTE_TIME}}',t)):
    assert s.count(k)==1,(k,s.count(k)); s=s.replace(k,v)
assert '{{' not in s and '}}' not in s
open(p,'w').write(s); print('filled; bytes',len(s.encode()))
