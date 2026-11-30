import subprocess, json, sys
r=subprocess.run(['git','--no-optional-locks','-C','/Volumes/Laptop-DEV/FRIDAY','-c','core.quotePath=false','log','--all','--no-renames','--diff-filter=A','--name-only','--format=@%h %aI','--','0_Brain/reference/2026-11-16_claude-to-claude','2_Project_Files/friday/briefs_drafts'],capture_output=True,text=True,check=True).stdout
m={}; cur=None
for l in r.split('\n'):
    if l.startswith('@'): cur=l[1:].split(' ')
    elif l:
        if l not in m or cur[1]<m[l][1]: m[l]=cur
json.dump(m,open(sys.argv[1],'w'))
print(len(m),'paths; earliest',min(v[1] for v in m.values()))
