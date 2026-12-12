import re
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md'; L='/private/tmp/qa2n/logs/'
r=lambda f:open(L+f,encoding='utf-8').read()
b=[l for l in r('stepb.log').splitlines() if not re.match(r'\d{4}|exit',l)]; c=r('stepc.log').split('\n',1)[1].split('\nexit=')[0]
a=r('arrival.log').splitlines(); k=r('arrival_kill.log').splitlines()
t=f'''
### A. State on arrival (logs arrival, arrival_kill, arrival_kill2)
- A1 {a[0]} to {a[4]}: `{a[1]}`; `{a[2]}`; {a[3]}. Both as named: go on.
- A2: every folder listed; `Q/tools` holds its two links, cargo and rustup; `Q/io1` empty; `Q/thr/debug` holds `coagent` and `coagentd` (16:04). The whole listing is in arrival.log.
- A3 {k[0]}: one process, `{k[2]}`. `/bin/kill -TERM 49577` exit=0. Listed again 17:19:55: none. STATUS lines 601 to 603 are that loop's, not a seat's.
- Process listing for `cargo` and `rustc` under `/private/tmp/qa2n/`: none.

### B. The trees (Q/prog/stepb.py, log stepb, 17:19:30 to 17:19:55; trees compared by Q/prog/trees.py)
Compared: every tree named below. Re-made: none.
```
'''+'\n'.join(b)+f'''
```

### C. Every file of Q/logs (log stepc; my own new logs left out)
{c}
The one CUT file is run again as `m_o1_build-r2.log` into `Q/to1r`. No file of no kind, so no STOP Q9. I re-read the five `m_*_read.txt`: each result STATUS 588 to 598 gives is in its WHOLE suite log.

IN PROGRESS: D, QO1 build and whole suite (Q/o1 into Q/to1r), then QO2, QO3
'''
open(S,'a',encoding='utf-8').write(t)
