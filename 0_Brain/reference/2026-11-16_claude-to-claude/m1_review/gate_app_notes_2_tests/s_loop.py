"""loop.py <done-file>: one line to STATUS every 15 minutes (time, load, the newest log's last line) until the file exists."""
import os, subprocess, sys, time
S = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md'; L = '/private/tmp/qa2n/logs'
t = time.time()
while not os.path.exists(sys.argv[1]):
    time.sleep(3)
    if time.time() - t < 900: continue
    t = time.time(); f = max((os.path.join(L, n) for n in os.listdir(L)), key=os.path.getmtime)
    last = open(f, 'rb').read()[-400:].decode('utf-8', 'replace').strip().split('\n')[-1][:120]
    r = lambda *a: subprocess.run(a, capture_output=True, text=True).stdout.strip()
    open(S, 'a').write(f'IN PROGRESS: background run going, {r("date", "+%F %T %Z")}, {r("uptime").split("load")[-1]}, {os.path.basename(f)}: {last}\n')
