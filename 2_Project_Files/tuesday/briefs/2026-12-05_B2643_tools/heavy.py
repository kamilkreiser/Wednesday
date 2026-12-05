#!/usr/bin/env python3
"""A heavy SLOT behind the load rule and the wave's counting lock (B2232 v3: B2172's v2 plus the stale-holder rule).

usage: python3 -I heavy.py <lane folder> <owner word> <label> <working folder> [K=V ...] -- <program> <arguments...>

- <lane folder> must hold logs/, dotnet-home/ and _quarantine/locks/ (make them first).
- <program> is the word `dotnet` (the project's own 10.0.404), the word `codeql` (the local 2.27.4) or an absolute path.
- SLOTS: <project>/.tools/heavy-slots holds the number of heavy slots (absent = 1). Slot 1 is EXACTLY
  <project>/.tools/wave1-heavy.lock.d (the name today's runner takes, so a kit still carrying it competes for slot 1
  and the total never exceeds SLOTS); slot k >= 2 is wave1-heavy.lock.d.<k>. Taken by mkdir, lowest free first.
- heavy-slots ABSENT (and no heavy-light-projects file): today's runner exactly - load1 under 7 first (waits up to
  30 minutes), then the one lock (waits up to 30 minutes).
- heavy-slots >= 2: when no heavy slot is held the job needs load1 under 7 (the slot-1 rule); when one or more are
  held it needs two load1 reads 120 s apart, both under 24 (s334's rule for slot 2 and above). 30 minutes in all.
- one job per checkout (on whenever heavy-slots >= 2 or heavy-light-projects exists): a job whose <working folder>
  is named by any held heavy slot or project lock is refused with exit 96 `BLOCKED: checkout busy`.
- light-project bypass: `dotnet test --project tests/<X>.Tests/<X>.Tests.csproj` whose <X>.Tests is listed in
  <project>/.tools/heavy-light-projects (one name a line) takes <project>/.tools/wave1-proj-<X>.Tests.lock.d instead of
  a heavy slot (load1 under 24, one read). A whole-solution test, any build, any restore, CodeQL: a heavy slot.
- writes owner.txt (line 1 as before plus `slot <k>`; line 2 `cwd <working folder>`), runs the ONE command in its own
  process group under a time bound (TIMEOUT=<seconds>, default 900). On time-out: SIGTERM to the whole group, up to
  15 s, SIGKILL, then `ORPHAN <pid> <cmd>` for any process left whose command line holds <working folder>/ (reported,
  not killed). Releases the lock by MOVING the folder into <lane folder>/_quarantine/locks/.
- every job: a closed local proxy (nothing leaves the machine), node reuse off, the build server off, the shared
  compiler off; the package cache is the project's own unless NUGET_PACKAGES=<folder> is given.
- prints one line `<label>: rc <n> (<s>s, lock waits <n>, load1 <x>) log <path>` (last line; ORPHAN lines before it);
  exit 0 only when the command's rc is 0.
- STALE HOLDER (v3; on whenever heavy-slots >= 2 or heavy-light-projects exists; the absent-file path is today's
  runner unchanged): before the checkout check and, while it waits, at most once a minute, every held
  wave1-heavy.lock.d[.<k>] / wave1-proj-*.lock.d folder is tested. It is MOVED into <lane folder>/_quarantine/locks/
  <name>.stale-<pid>-<YYYYmmdd-HHMMSS> only when (1) its owner pid is dead (os.kill(pid, 0) -> ProcessLookupError) OR
  alive but started after owner line 1's clock (a reused pid, by `ps -o lstart`), (2) `lsof +D` lists nothing,
  (3) owner.txt is over 600 s old, and (4) no process's command line holds the job's recorded program path (or its
  recorded arguments for a bare dotnet/codeql). Inode and owner bytes are re-read just before the rename and compared
  after it (a mismatch is renamed back). Log line `<time> <label> STALE <name>: dead pid <pid> (<why>) moved to <dst>`;
  a folder kept for doubt logs `<time> <label> SUSPECT <name>: <why>` once. A live holder is never moved.
- tests only: HEAVY_LOCK_ROOT=<folder> replaces <project>/.tools for the slot, light and lock files;
  HEAVY_TEST_LOAD_FILE=<file> is read instead of `uptime`; HEAVY_TEST_GAP=<s> replaces the 120 s gap.
"""
import datetime, os, re, shutil, signal, subprocess, sys, time

P = '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2'
TOOLS = os.environ.get('HEAVY_LOCK_ROOT') or P + '/.tools'
LOCK = TOOLS + '/wave1-heavy.lock.d'
PROGRAMS = {'dotnet': P + '/.tools/dotnet/dotnet',
            'codeql': '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/codeql/codeql/codeql'}
GAP = float(os.environ.get('HEAVY_TEST_GAP', '120'))

lane, owner, label, cwd = sys.argv[1:5]
rest = sys.argv[5:]
i = rest.index('--')
extra = dict(kv.split('=', 1) for kv in rest[:i])
args = rest[i + 1:]
exe = PROGRAMS.get(args[0], args[0])
if not os.path.isabs(exe):
    sys.exit('the program must be dotnet, codeql or an absolute path')
tmo = int(extra.pop('TIMEOUT', '900'))
for d in ('logs', 'dotnet-home', '_quarantine/locks'):
    if not os.path.isdir(os.path.join(lane, d)):
        sys.exit('missing folder: ' + os.path.join(lane, d))
CWD = os.path.realpath(cwd)


def load1():
    f = os.environ.get('HEAVY_TEST_LOAD_FILE')
    if f:
        return float(open(f).read().split()[0])
    out = subprocess.run(['uptime'], env={'LC_ALL': 'C', 'PATH': '/usr/bin:/bin'}, capture_output=True, text=True).stdout
    return float(out.split('load averages:')[1].split()[0])


def now():
    return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def read_slots():
    try:
        s = open(TOOLS + '/heavy-slots').read().strip()
    except FileNotFoundError:
        return 1
    n = int(s)  # a broken file stops the job; it never silently means 1
    if n < 1:
        sys.exit('heavy-slots must be 1 or more')
    return n


def slot_dir(k):
    return LOCK if k == 1 else '%s.%d' % (LOCK, k)


def light_project():
    """<X>.Tests when this job is `dotnet test --project .../<X>.Tests.csproj` and <X>.Tests is listed, else None."""
    if os.path.basename(exe) != 'dotnet' or len(args) < 4 or args[1] != 'test':
        return None
    a = args[2:]
    if a.count('--project') != 1 or '--solution' in a:
        return None
    j = a.index('--project')
    if j + 1 >= len(a) or not a[j + 1].endswith('.csproj'):
        return None
    x = os.path.basename(a[j + 1])[:-len('.csproj')]
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', x):
        return None
    try:
        names = [n.strip() for n in open(TOOLS + '/heavy-light-projects')]
    except FileNotFoundError:
        return None
    return x if x in names else None


def checkout_busy(own):
    """owner line of any held heavy slot or project lock (other than own) whose cwd is this job's checkout."""
    try:
        names = os.listdir(TOOLS)
    except FileNotFoundError:
        return None
    for n in sorted(names):
        if not re.fullmatch(r'wave1-heavy\.lock\.d(\.\d+)?|wave1-proj-.+\.lock\.d', n):
            continue
        d = TOOLS + '/' + n
        if own and os.path.realpath(d) == os.path.realpath(own):
            continue
        try:
            lines = open(d + '/owner.txt').read().splitlines()
        except Exception:
            continue
        if ('cwd ' + CWD) in lines:
            return (lines[0] if lines else n).strip()
    return None


def ps_rows():
    out = subprocess.run(['/bin/ps', '-axww', '-o', 'pid=,pgid=,stat=,command='],
                         env={'LC_ALL': 'C', 'PATH': '/usr/bin:/bin'}, capture_output=True, text=True).stdout
    rows = []
    for line in out.splitlines():
        p = line.split(None, 3)
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            rows.append((int(p[0]), int(p[1]), p[2], p[3] if len(p) > 3 else ''))
    return rows


def group_alive(pg):
    return any(g == pg and 'Z' not in st for _, g, st, _ in ps_rows())


def signal_group(pg, sig):
    try:
        os.killpg(pg, sig)
    except (ProcessLookupError, PermissionError):
        pass


def kill_tree(proc):
    """TERM the job's whole process group, up to 15 s, KILL; return [(pid, cmd)] still holding <working folder>/."""
    pg = proc.pid  # start_new_session: the job is its own session and group leader
    signal_group(pg, signal.SIGTERM)
    gate.write('%s %s time-out: SIGTERM to group %d\n' % (now(), label, pg)); gate.flush()
    end = time.time() + 15
    while time.time() < end:
        proc.poll()
        if not group_alive(pg):
            break
        time.sleep(0.5)
    if group_alive(pg):
        signal_group(pg, signal.SIGKILL)
        gate.write('%s %s time-out: SIGKILL to group %d\n' % (now(), label, pg)); gate.flush()
    proc.wait()
    for _ in range(25):
        if not group_alive(pg):
            break
        time.sleep(0.2)
    me = (os.getpid(), os.getppid())
    keys = {CWD.rstrip('/') + '/', os.path.abspath(cwd).rstrip('/') + '/'}
    if '/' in keys:
        return []
    return [(pid, cmd) for pid, _, st, cmd in ps_rows()
            if pid not in me and 'Z' not in st and any(k in cmd for k in keys)]


HELD = re.compile(r'wave1-heavy\.lock\.d(\.\d+)?|wave1-proj-.+\.lock\.d')
STALE_AGE = 600
SUSPECTS = set()
_last_sweep = [0.0]


def _alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def _started(pid):
    out = subprocess.run(['/bin/ps', '-p', str(pid), '-o', 'lstart='], env={'LC_ALL': 'C', 'PATH': '/usr/bin:/bin'},
                         capture_output=True, text=True).stdout.strip()
    try:
        return datetime.datetime.strptime(' '.join(out.split()), '%a %b %d %H:%M:%S %Y')
    except ValueError:
        return None


def _needle(line1):
    m = re.search(r'\| pid \d+ \| [^:|]+: (.*?) \| ', line1)
    if not m:
        return None
    prog, _, rest = m.group(1).strip().partition(' ')
    if prog.startswith('/'):
        return prog
    rest = rest.strip()
    return rest if len(rest) >= 20 else None


def stale_test(d):
    """(True, pid, why, raw, inode) when the four tests pass; (False, None, why, None, None) otherwise."""
    try:
        ino = os.stat(d).st_ino
        raw = open(d + '/owner.txt', 'rb').read()
        age = time.time() - os.stat(d + '/owner.txt').st_mtime
    except OSError as e:
        return False, None, 'no readable owner.txt (%s)' % type(e).__name__, None, None
    line1 = (raw.decode('utf-8', 'replace').splitlines() or [''])[0]
    pids = re.findall(r'\| pid (\d+) \|', line1)
    if len(pids) != 1 or int(pids[0]) <= 1:
        return False, None, 'owner line 1 holds no single pid', None, None
    pid = int(pids[0])
    if _alive(pid):
        m = re.search(r'\| (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)$', line1.strip())
        st = _started(pid)
        if not (m and st and st > datetime.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M:%S')):
            return False, None, 'pid %d alive (started %s; owner clock %s)' % (pid, st, m.group(1) if m else None), None, None
        why = 'reused: pid %d now a process started %s, after the owner clock %s' % (pid, st, m.group(1))
    else:
        why = 'ProcessLookupError'
    r = subprocess.run(['/usr/sbin/lsof', '+D', d], env={'LC_ALL': 'C', 'PATH': '/usr/bin:/bin:/usr/sbin'},
                       capture_output=True, text=True)
    if r.stdout.strip() or r.returncode != 1 or r.stderr.strip():
        return False, None, 'lsof +D rc %d, %d bytes listed' % (r.returncode, len(r.stdout)), None, None
    if age <= STALE_AGE:
        return False, None, 'pid %d %s but owner.txt only %.0f s old' % (pid, why, age), None, None
    nd = _needle(line1)
    if nd is None:
        return False, None, 'no program text to test for an orphaned job', None, None
    hits = [c for p, _, _, c in ps_rows() if p != os.getpid() and nd in c]
    if hits:
        return False, None, 'pid %d %s but %d process(es) still run %r' % (pid, why, len(hits), nd), None, None
    return True, pid, why, raw, ino


def sweep(force=False):
    """move every held slot / project lock whose holder is dead (stale_test); return how many were moved."""
    if not force and time.time() - _last_sweep[0] < 60:
        return 0
    _last_sweep[0] = time.time()
    moved = 0
    try:
        names = sorted(os.listdir(TOOLS))
    except FileNotFoundError:
        return 0
    for n in names:
        d = TOOLS + '/' + n
        if not HELD.fullmatch(n) or not os.path.isdir(d):
            continue
        ok, pid, why, raw, ino = stale_test(d)
        if not ok:
            if (n, why) not in SUSPECTS and 'alive' not in why:
                SUSPECTS.add((n, why))
                gate.write('%s %s SUSPECT %s: %s\n' % (now(), label, n, why)); gate.flush()
            continue
        dst = '%s/_quarantine/locks/%s.stale-%d-%s' % (lane, n, pid, datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
        try:
            if os.stat(d).st_ino != ino or open(d + '/owner.txt', 'rb').read() != raw or os.path.lexists(dst):
                continue
            os.rename(d, dst)
        except OSError:
            continue  # another runner moved or took it first
        if open(dst + '/owner.txt', 'rb').read() != raw:
            try:
                os.rename(dst, d)
            except OSError:
                pass
            gate.write('%s %s STALE-RACE %s: owner changed in the move; renamed back\n' % (now(), label, n)); gate.flush()
            continue
        gate.write('%s %s STALE %s: dead pid %d (%s) moved to %s\n' % (now(), label, n, pid, why, dst)); gate.flush()
        print('STALE %s: dead pid %d moved to %s' % (n, pid, dst))
        moved += 1
    return moved


SLOTS = read_slots()
X = light_project()
REFUSE = SLOTS >= 2 or os.path.exists(TOOLS + '/heavy-light-projects')
gate = open(lane + '/logs/gate.log', 'a')
if REFUSE:
    sweep(force=True)
    other = checkout_busy(None)
    if other:
        gate.write('%s %s refused: checkout busy (%s)\n' % (now(), label, other)); gate.flush()
        print('BLOCKED: checkout busy', other); sys.exit(96)

TODAY = X is None and SLOTS == 1
if TODAY:  # today's runner, unchanged
    k, held = 1, LOCK
    t0 = time.time()
    while True:
        l = load1()
        gate.write('%s %s load1 %s\n' % (now(), label, l)); gate.flush()
        if l < 7:
            break
        if time.time() - t0 > 1800:
            print('BLOCKED: load', l); sys.exit(97)
        time.sleep(20)
    t0 = time.time(); waited = 0
    while True:
        try:
            os.mkdir(LOCK); break
        except FileExistsError:
            waited += 1
            if time.time() - t0 > 1800:
                try:
                    print('BLOCKED: lock held', open(LOCK + '/owner.txt').read().strip())
                except Exception:
                    print('BLOCKED: lock held')
                sys.exit(98)
            time.sleep(5)
elif X is None:  # counting lock
    t0 = time.time(); waited = 0; l = None
    while True:
        free = [n for n in range(1, SLOTS + 1) if not os.path.isdir(slot_dir(n))]
        if len(free) < SLOTS and sweep():  # a dead holder's slot is freed before the free list is used
            continue
        if not free:
            if time.time() - t0 > 1800:
                print('BLOCKED: lock held (all %d slots)' % SLOTS); sys.exit(98)
            waited += 1; time.sleep(5); continue
        k = free[0]
        if len(free) == SLOTS:  # nothing heavy running: the slot-1 rule
            l = load1()
            gate.write('%s %s load1 %s (slot-1 rule)\n' % (now(), label, l)); gate.flush()
            ok = l < 7
        else:  # joining a running heavy job: two reads GAP apart, both under 24
            l = load1()
            gate.write('%s %s load1 %s (slot-2 rule, read 1 of 2)\n' % (now(), label, l)); gate.flush()
            ok = l < 24
            if ok:
                time.sleep(GAP)
                l = load1()
                gate.write('%s %s load1 %s (slot-2 rule, read 2 of 2)\n' % (now(), label, l)); gate.flush()
                ok = l < 24
        if not ok:
            if time.time() - t0 > 1800:
                print('BLOCKED: load', l); sys.exit(97)
            time.sleep(20); continue
        try:
            os.mkdir(slot_dir(k)); held = slot_dir(k); break
        except FileExistsError:
            waited += 1
else:  # light project: its own lock, never a heavy slot
    k = 'proj-' + X
    held = TOOLS + '/wave1-proj-%s.lock.d' % X
    t0 = time.time(); waited = 0; l = None
    while True:
        if os.path.isdir(held):
            if sweep():
                continue
            if time.time() - t0 > 1800:
                print('BLOCKED: lock held', held); sys.exit(98)
            waited += 1; time.sleep(5); continue
        l = load1()
        gate.write('%s %s load1 %s (light project %s)\n' % (now(), label, l, X)); gate.flush()
        if l >= 24:
            if time.time() - t0 > 1800:
                print('BLOCKED: load', l); sys.exit(97)
            time.sleep(20); continue
        try:
            os.mkdir(held); break
        except FileExistsError:
            waited += 1

rc = 99
log = '%s/logs/%s.log' % (lane, label)
try:
    with open(held + '/owner.tmp', 'w') as h:
        h.write('%s | pid %d | %s: %s %s | slot %s | %s\ncwd %s\n'
                % (owner, os.getpid(), label, args[0], ' '.join(args[1:])[:200], k, now(), CWD))
    os.replace(held + '/owner.tmp', held + '/owner.txt')
    if REFUSE:  # a same-checkout job that acquired at the same moment: at most one of the two runs
        other = checkout_busy(held)
        if other:
            gate.write('%s %s refused after taking slot %s: checkout busy (%s)\n' % (now(), label, k, other)); gate.flush()
            print('BLOCKED: checkout busy', other); sys.exit(96)
    gate.write('%s %s lock taken after %d waits%s\n' % (now(), label, waited, '' if TODAY else ' (slot %s)' % k))
    gate.flush()
    env = dict(os.environ)
    env.update({'DOTNET_ROOT': P + '/.tools/dotnet', 'PATH': P + '/.tools/dotnet:' + os.environ['PATH'],
                'DOTNET_CLI_HOME': lane + '/dotnet-home', 'HOME': lane + '/dotnet-home',
                'NUGET_PACKAGES': P + '/.tools/nuget-packages',
                'DOTNET_CLI_TELEMETRY_OPTOUT': '1', 'DOTNET_NOLOGO': '1', 'TESTINGPLATFORM_TELEMETRY_OPTOUT': '1',
                'HTTP_PROXY': 'http://127.0.0.1:9', 'HTTPS_PROXY': 'http://127.0.0.1:9', 'http_proxy': 'http://127.0.0.1:9',
                'https_proxy': 'http://127.0.0.1:9', 'ALL_PROXY': 'http://127.0.0.1:9',
                'MSBUILDDISABLENODEREUSE': '1', 'DOTNET_CLI_USE_MSBUILD_SERVER': '0', 'UseSharedCompilation': 'false'})
    env.pop('CI', None)
    env.update(extra)
    orphans = []
    with open(log, 'wb') as f:
        proc = subprocess.Popen([exe] + args[1:], cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT,
                                start_new_session=True)
        try:
            rc = proc.wait(timeout=tmo)
        except subprocess.TimeoutExpired:
            rc = 124
            orphans = kill_tree(proc)
        except BaseException:
            kill_tree(proc)
            raise
    for pid, cmd in orphans:
        print('ORPHAN %d %s' % (pid, cmd))
        gate.write('%s %s ORPHAN %d %s\n' % (now(), label, pid, cmd)); gate.flush()
    print('%s: rc %d (%.0fs, lock waits %d, load1 %s) log %s' % (label, rc, time.time() - t0, waited, l, log))
finally:
    dst = (lane + '/_quarantine/locks/' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f') + '-' + label
           + ('' if TODAY else '-slot%d' % k if isinstance(k, int) else '-' + k))
    shutil.move(held, dst)
sys.exit(0 if rc == 0 else 1)
