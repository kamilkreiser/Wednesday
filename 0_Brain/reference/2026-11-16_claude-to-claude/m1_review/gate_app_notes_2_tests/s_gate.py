"""gate.py <label>: the slot rule before a heavy run. df floors, then two uptime reads at least 21 s apart,
both 1-minute loads below 8; else wait 5 minutes and read again. Every read is appended to STATUS.
Exit 0: go. Exit 3: a floor."""
import re, subprocess, sys, time
S = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_APP_NOTES_2.md'
def say(t):
    print(t, flush=True)
    with open(S, 'a', encoding='utf-8') as f: f.write(t + '\n')
run = lambda *a: subprocess.run(a, capture_output=True, text=True).stdout
now = lambda: run('date', '+%F %T %Z').strip()
while True:
    d = run('df', '-g', '/private/tmp', '/Volumes/Laptop-DEV').splitlines()[1:]; a = [int(x.split()[3]) for x in d]
    if a[0] < 8 or a[1] <= 5:
        say(f'\nSTOP Q-DISK: {d}'); sys.exit(3)
    t1 = now(); u1 = float(re.search(r'averages?: ([0-9.]+)', run('uptime')).group(1)); time.sleep(21)
    t2 = now(); u2 = float(re.search(r'averages?: ([0-9.]+)', run('uptime')).group(1))
    if u1 < 8 and u2 < 8:
        say(f'- slot before {sys.argv[1]}: {t1} load {u1}; {t2} load {u2}; free {a[0]} GiB on /private/tmp, {a[1]} GiB on Laptop-DEV: go'); sys.exit(0)
    say(f'- slot before {sys.argv[1]}: {t1} load {u1}; {t2} load {u2}: 8 or above, waiting 5 minutes'); time.sleep(300)
