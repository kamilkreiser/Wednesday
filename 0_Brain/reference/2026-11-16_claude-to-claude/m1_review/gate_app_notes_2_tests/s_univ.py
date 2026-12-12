"""Cell (W): never every only always nothing, no + noun, in the added lines of git diff H N3."""
import re, subprocess
R='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
d=subprocess.run(['git','-C',R,'diff','-U0','6c2db79743a91bd9483d8204f16cd0c192c45782','e87103bedca836c86cdde01270a19e0cfeabe861'],capture_output=True,text=True,check=True).stdout
P=re.compile(r'\b(never|every|only|always|nothing|none|no [a-z`]+)\b',re.I); f=None; n=0
def hits(l): return [(m.group(0),l[max(0,m.start()-50):m.end()+50]) for m in P.finditer(l)]
for l in d.splitlines():
    if l.startswith('+++ '): f=l[6:].split('/')[-1]; continue
    m=re.match(r'@@ -\S+ \+(\d+)',l)
    if m: n=int(m.group(1)); continue
    if l.startswith('+'):
        for w,c in hits(l[1:]): print(f'{f}:{n} [{w}] …{c}…')
        n+=1
print('control (planted):',[w for w,_ in hits('it is never so, and no row says it')])
