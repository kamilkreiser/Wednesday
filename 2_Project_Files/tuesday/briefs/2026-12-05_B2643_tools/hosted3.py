#!/usr/bin/env python3
"""The hosted run of one head of datasecau/OXPd_2, read to its end (kit B1974: hosted2.py of kit B1961 unchanged but for TWO more options, --guard-linux N and --guard-windows N, the file counts of the two release-guard lines, defaults 10 and 11 as hosted2.py; kit B1861: kit B1835's reader, unchanged but for ONE more option, --hardened-scan, which also requires the second scan's new proof lines: `NEUTRAL-EXPORT: listed` twice, `, wrong 0` twice, `NEUTRAL-SCAN-REACH:` once and `not among the stored objects 0` once; without the option it reads exactly as kit B1835's copy).

usage: python3 -I hosted2.py <sha40> <folder for the job logs> [--wait] [--total N] [--rules N] [--skipped-linux N] [--skipped-windows N] [--unit N] [--floor N] [--hardened-scan] [--guard-linux N] [--guard-windows N]

Changed from kit B1820's copy (measured on main bb914334 at drafting: that copy printed FAIL 3 on a green main):
`succeeded: <total - skipped>` and `skipped: <skipped>` are required per leg (defaults 0), because the secret store's
tests skip by operating system (4 on linux, 19 on windows at main bb914334); a check run named `CodeQL` or starting
`Analyze (` is printed and is not a failure (code scanning is the coordinator's to read); any other run beside the four
still fails.

Reads by `gh api -X GET` only, under the project's own login. --wait reads the check RUNS (never suites) of the head
every 60 s for at most 30 minutes until the four jobs linux, windows, secret-scan, rules are completed. Then, per job:
its attempt and steps, its log by GET with --allow-escape-sequences (return code asserted, byte count not 0), the
runner's echo of each step's own script left out of every count, and the count of each proof line beside the count
required. --total N is the test total required on both legs (default 192); --rules N the file count of the
`RULES: clean (N files)` line (default 46).
Last line: `HOSTED <sha40>: PASS` (exit 0) or `HOSTED <sha40>: FAIL <n> (<the rows that differ>)` (exit 1).
The NEUTRAL-SCAN line and the commits-scanned line are printed whole: their numbers depend on every branch the origin
holds at the time of the run, so they are compared with the local line by the reader, not by this program.
"""
import json, os, re, subprocess, sys, time

env = dict(os.environ, GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config')
R = 'repos/datasecau/OXPd_2'
sha, out = sys.argv[1], sys.argv[2]
wait = '--wait' in sys.argv
total = sys.argv[sys.argv.index('--total') + 1] if '--total' in sys.argv else '192'
rules = sys.argv[sys.argv.index('--rules') + 1] if '--rules' in sys.argv else '46'
skl = int(sys.argv[sys.argv.index('--skipped-linux') + 1]) if '--skipped-linux' in sys.argv else 0
skw = int(sys.argv[sys.argv.index('--skipped-windows') + 1]) if '--skipped-windows' in sys.argv else 0
unit = int(sys.argv[sys.argv.index('--unit') + 1]) if '--unit' in sys.argv else 53
floor = int(sys.argv[sys.argv.index('--floor') + 1]) if '--floor' in sys.argv else 53
guard_linux = int(sys.argv[sys.argv.index('--guard-linux') + 1]) if '--guard-linux' in sys.argv else 10
guard_windows = int(sys.argv[sys.argv.index('--guard-windows') + 1]) if '--guard-windows' in sys.argv else 11
assert re.fullmatch(r'[0-9a-f]{40}', sha), 'a full sha is required'
os.makedirs(out, exist_ok=True)
WANT = ('linux', 'windows', 'secret-scan', 'rules')


def get(path, raw=False):
    r = subprocess.run(['gh', 'api', '-X', 'GET', '--allow-escape-sequences', path], env=env, capture_output=True)
    assert r.returncode == 0, (path, r.returncode, r.stderr[:200])
    assert len(r.stdout) > 0, path
    return r.stdout if raw else json.loads(r.stdout)


t0 = time.time()
while True:
    runs = get('%s/commits/%s/check-runs' % (R, sha))['check_runs']
    by = {c['name']: c for c in runs}
    print(time.strftime('%H:%M:%S') + ' check runs %d: ' % len(runs) + ' | '.join('%s %s %s' % (c['name'], c['status'], c['conclusion']) for c in sorted(runs, key=lambda c: c['name'])), flush=True)
    done = all(n in by and by[n]['status'] == 'completed' for n in WANT)
    if done or not wait:
        break
    if time.time() - t0 > 1800:
        print('TIMEOUT after 30 minutes'); break
    time.sleep(60)
bad = []
for c in sorted(runs, key=lambda c: c['name']):
    print('RUN %s | %s | %s | app %s | started %s | completed %s | job %s' % (c['name'], c['status'], c['conclusion'], c['app']['slug'], c['started_at'], c['completed_at'], c['id']))
for n in WANT:
    if n not in by or by[n]['status'] != 'completed' or by[n]['conclusion'] != 'success' or by[n]['app']['slug'] != 'github-actions':
        bad.append('check run %s not completed success' % n)
others = sorted(c['name'] for c in runs if c['name'] not in WANT)
print('check runs beside the four: %d %s' % (len(others), others))
foreign = [o for o in others if not (o == 'CodeQL' or o.startswith('Analyze ('))]
if foreign:
    bad.append('a check run beside the four: %s' % foreign)
if len(runs) != len(set(c['name'] for c in runs)):
    bad.append('a job name twice among the check runs')
need = {
    'linux': [('total: ' + total, 2), ('succeeded: %d' % (int(total) - skl), 1), ('skipped: %d' % skl, 1), ('failed: 0', 1), ('0 Warning(s)', 1), ('0 Error(s)', 1), ('GUARD: clean (%d files)' % guard_linux, 1)],
    'windows': [('total: ' + total, 2), ('succeeded: %d' % (int(total) - skw), 1), ('skipped: %d' % skw, 1), ('failed: 0', 1), ('0 Warning(s)', 1), ('0 Error(s)', 1), ('GUARD: clean (%d files)' % guard_windows, 1)],
    'rules': [('Ran %d tests in' % unit, 1), ('UNIT-TEST FLOOR: ran %d, floor %d' % (unit, floor), 1), ('RULES: clean (%s files)' % rules, 1)],
    'secret-scan': [('PLANTED-CONTROL secret-scan: rc 1', 1),
                    ('PLANTED-CONTROL neutral-scan: planted in 11 places, found by name 1, found under a neutral name 25 of 25, rc 1', 1),
                    ('NEUTRAL-SCAN: stored objects', 1), ('objects of this commit not among them 0', 1), ('commits scanned.', 1), ('no leaks found', 3)],
}
if '--hardened-scan' in sys.argv:
    need['secret-scan'] += [('NEUTRAL-EXPORT: listed', 2), (', wrong 0', 2), ('NEUTRAL-SCAN-REACH:', 1), ('not among the stored objects 0', 1)]
for n in WANT:
    if n not in by or by[n]['status'] != 'completed':
        continue
    j = get('%s/actions/jobs/%d' % (R, by[n]['id']))
    steps_ok = all(s['conclusion'] in ('success', 'skipped') for s in j['steps'])
    log = get('%s/actions/jobs/%d/logs' % (R, by[n]['id']), raw=True)
    open('%s/job-%s.log' % (out, n), 'wb').write(log)
    kept, inside, dropped = [], False, 0
    for l in log.decode('utf-8', 'replace').split('\n'):
        body = re.sub(r'^\S+Z ', '', l.lstrip('﻿'))
        if body.startswith('##[group]Run '):
            inside = True
        if inside:
            dropped += 1
            if body.startswith('##[endgroup]'):
                inside = False
            continue
        kept.append(re.sub(r'\x1b\[[0-9;]*m', '', body).rstrip('\r'))
    print('JOB %s | run %s | attempt %s | %s | steps %d, every step success or skipped: %s | log bytes %d | echo lines left out %d' % (
        n, j['run_id'], j['run_attempt'], j['conclusion'], len(j['steps']), steps_ok, len(log), dropped))
    if j['run_attempt'] != 1:
        bad.append('%s attempt %s' % (n, j['run_attempt']))
    if not steps_ok:
        bad.append('%s a step not success or skipped' % n)
    for needle, exp in need[n]:
        cnt = sum(1 for l in kept if needle in l)
        print('   %-4s count %d (required %d) | %s' % ('OK' if cnt == exp else 'DIFF', cnt, exp, needle))
        if cnt != exp:
            bad.append('%s: %r count %d, required %d' % (n, needle, cnt, exp))
    if n == 'rules':
        ok = sum(1 for l in kept if l.strip() == 'OK')
        print('   %-4s count %d (required 2) | lines exactly OK' % ('OK' if ok == 2 else 'DIFF', ok))
        if ok != 2:
            bad.append('rules: lines exactly OK %d' % ok)
    if n in ('linux', 'windows'):
        print('   every total line: %s | skipped: %s' % ([l.strip() for l in kept if 'total:' in l], [l.strip() for l in kept if 'skipped:' in l]))
    if n == 'secret-scan':
        for l in kept:
            if 'NEUTRAL-SCAN:' in l or 'commits scanned.' in l or 'NEUTRAL-EXPORT:' in l or 'NEUTRAL-SCAN-REACH:' in l:
                print('   WHOLE | ' + l.strip())
    ctl = sum(1 for l in kept if 'NOT-A-LINE-OF-ANY-LOG' in l)
    print('   control NOT-A-LINE-OF-ANY-LOG count %d' % ctl)
print('HOSTED %s: PASS' % sha if not bad else 'HOSTED %s: FAIL %d (%s)' % (sha, len(bad), '; '.join(bad)))
sys.exit(0 if not bad else 1)
