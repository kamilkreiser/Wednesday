"""keepalive.py <pid of the chain>: one STATUS line every 15 minutes until that pid is gone."""
import os, subprocess, sys, time
ST = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_LOCK.md"
L = "/private/tmp/qal-c2fcc7/logs"
pid, n = int(sys.argv[1]), 0
while True:
    time.sleep(5); n += 5
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        break
    if n % 900 == 0:
        logs = [os.path.join(L, x) for x in os.listdir(L) if x.endswith(".log")]
        last = max(logs, key=os.path.getmtime)
        with open(last, errors="replace") as f:
            line = (f.read().strip().splitlines() or [""])[-1][:120]
        sh = lambda *a: subprocess.run(a, capture_output=True, text=True).stdout.strip()
        with open(ST, "a") as f:
            f.write(f"IN PROGRESS: alive {sh('date', '+%F %T %Z')}; {sh('uptime').split('load')[-1]}; {os.path.basename(last)}: {line}\n")
