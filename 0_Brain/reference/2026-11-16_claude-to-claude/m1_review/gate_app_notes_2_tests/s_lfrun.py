"""(L): runs the emitted launch files against the stand-in. Prints one line per row, expected beside got."""
import os, subprocess, sys
Q = '/private/tmp/qa2n'; L = Q + '/lf'; O = L + '/out'
sys.path.insert(0, Q + '/prog')
NAME = b'CoAgent did not start Claude Code: the name of a variable'; MOVED = b'CoAgent did not start Claude Code: the work folder is no longer'
B = {b'PATH': b'/usr/bin:/bin', b'HOME': (Q + '/home').encode(), b'TMPDIR': (Q + '/tmpd').encode()}
bad = []; miss = []; k = [0]
def sh(argv, env): return subprocess.run(argv, env={**B, **env}, capture_output=True, cwd=L)
def words(e):
    if e == b'': return 'nothing'
    if e.count(b'\n') == 1 and e.startswith(NAME): return 'NAME line'
    if e.count(b'\n') == 1 and e.startswith(MOVED): return 'MOVED line'
    if any(c < 32 for c in e.rstrip(b'\n')): return 'hex ' + e.hex()
    return 'other: ' + repr(e.decode('utf-8', 'replace'))
def run(f, env):
    for n in ('env', 'pwd'):
        if os.path.exists(f'{L}/rec/{n}'): os.rename(f'{L}/rec/{n}', f'{L}/rec/{n}.{k[0]}')
    k[0] += 1; r = sh(['/bin/sh', f], env); ran = os.path.exists(L + '/rec/pwd')
    ino = os.stat(open(L + '/rec/pwd', 'rb').read().rstrip(b'\n')).st_ino if ran else None
    seen = {x.split(b'=')[0] for x in open(L + '/rec/env', 'rb').read().split(b'\0') if x} if ran else set()
    return r.returncode, words(r.stderr), words(r.stdout), ran, ino, seen
def row(n, f, env, want, note=''):
    c, e, o, ran, ino, seen = run(f, env); got = (c, e if not want[1].startswith('~') else ('~' + want[1][1:] if want[1][1:] in e else e), ran)
    if got != want: bad.append(n)
    print(f'{"OK  " if got == want else "DIFF"} {n}: exit {c}; stderr {e}; stdout {o}; stand-in {"ran" if ran else "not run"} | expected {want} {note}'); return ino, seen
def order(env):
    return [x.split(b'=')[0] for x in sh(['/bin/sh', '-c', '/usr/bin/env -0'], env).stdout.split(b'\0') if x]
fn = lambda n, b: {b'BASH_FUNC_' + n + b'%%': b'() { ' + b + b'; }'}
BRK = {b'ANTHROPIC_A\nB': b'1'}
ino = lambda p: os.stat(p).st_ino
def swap(n, how):
    p = f'{L}/wk/{n}'; os.rename(p, p + '.aside')
    if how == 'link': os.symlink(L + '/other', p)
    if how == 'real': os.mkdir(p)
print('== shell:', os.readlink('/private/var/select/sh'), '| locales:', [x for x in subprocess.run(['locale', '-a'], capture_output=True, text=True).stdout.split() if x in ('en_US.UTF-8', 'en_US.ISO8859-1', 'C')])
R1, X1 = (1, 'MOVED line', False), (0, 'nothing', True)
print('== the folder compare (workfolder.rs:24-28)')
i, _ = row('base', O + '/base.command', {}, X1); print('     ran in its own folder:', i == ino(L + '/wk/base'))
old = ino(L + '/wk/sx'); swap('sx', 'link'); row('sx', O + '/sx.command', {}, R1, '(a link at the path)')
old = ino(L + '/wk/real'); swap('real', 'real'); i, _ = row('sx-real', O + '/real.command', {}, X1, '(another real folder at the path)'); print('     ran in the other folder:', i == ino(L + '/wk/real') and i != old)
swap('gone', 'none'); row('gone', O + '/gone.command', {}, (1, '~No such file or directory', False), "(nothing at the path: the shell's own message)")
p = L + '/wk/upl/up'; os.rename(p, p + '.aside'); os.symlink(L + '/other', p); row('up-link', O + '/upl.command', {}, R1, '(a folder ABOVE replaced by a link)')
p = L + '/wk/upr/up'; os.rename(p, p + '.aside'); os.makedirs(p + '/w'); row('up-real', O + '/upr.command', {}, X1, '(a folder ABOVE replaced by a real one)')
t = open(O + '/cut.command', 'rb').read(); a = t.index(b'case "$(/bin/pwd -P)" in'); z = t.index(b'esac\n', a) + 5; open(L + '/cutc.command', 'wb').write(t[:a] + t[z:]); swap('cut', 'link')
i, _ = row('CONTROL compare cut', L + '/cutc.command', {}, X1); (miss.append('cut') if i != ino(L + '/other') else print('     control fires: the stand-in ran in the link\'s folder'))
print('== a function named echo (plan.rs:220-221, README:87)')
for n, b in (('silent', b':'), ('exit0', b'exit 0')):
    r = sh(['/bin/sh', '-c', 'echo x; /usr/bin/true'], fn(b'echo', b)); f = r.stdout == b''; print(f'     control {n}: this shell takes the function in place of echo: {f}')
    if not f: miss.append('echo')
print('     control without it:', sh(['/bin/sh', '-c', 'echo x'], {}).stdout)
row('name, no function', O + '/base.command', BRK, (1, 'NAME line', False))
row('name, echo silent', O + '/base.command', {**BRK, **fn(b'echo', b':')}, (1, 'nothing', False))
row('name, echo other text', O + '/base.command', {**BRK, **fn(b'echo', b'/usr/bin/printf hello')}, (1, "~hello", False))
row('name, echo exit 0', O + '/base.command', {**BRK, **fn(b'echo', b'exit 0')}, (0, 'nothing', False))
swap('sxe', 'link'); row('moved, no function', O + '/sxe.command', {}, R1)
row('moved, echo silent', O + '/sxe.command', fn(b'echo', b':'), (1, 'nothing', False))
row('moved, echo exit 0', O + '/sxe.command', fn(b'echo', b'exit 0'), (0, 'nothing', False))
print('== a function named cd (mine, BL-7)')
row('cd fails without a word', O + '/base.command', fn(b'cd', b'return 1'), (1, 'nothing', False))
row('cd exit 0', O + '/base.command', fn(b'cd', b'exit 0'), (0, 'nothing', False))
row('cd does nothing', O + '/base.command', fn(b'cd', b':'), R1)
swap('gonee', 'none'); row('gone, cd fails without a word', O + '/gonee.command', fn(b'cd', b'return 1'), (1, 'nothing', False))
print('== the locale sentence (plan.rs:214-217), on a copy without LC_ALL=C')
t = open(O + '/base.command', 'rb').read(); n = t.count(b'LC_ALL=C '); open(L + '/nolc.command', 'wb').write(t.replace(b'LC_ALL=C ', b'')); print('     taken out:', n)
P = {b'anthropic_x': b'1', b'ANTHROPIC_UP': b'2', b'Anthropic_Mid': b'3', b'CLAUDECODE': b'4', b'CLAUDE_CONFIG_DIR': b'5', b'CLAUDE_CODE_ENTRYPOINT': b'6', b'claudecode': b'7', b'claude_config_dir': b'8', b'Claude_Code_Entrypoint': b'9'}
CAP = {b'CLAUDECODE', b'CLAUDE_CONFIG_DIR', b'CLAUDE_CODE_ENTRYPOINT'}
U, I8 = ({b'LANG': x, b'LC_ALL': x} for x in (b'en_US.UTF-8', b'en_US.ISO8859-1'))
def loc(label, l, kept, val, stops):
    env = {**l, **P, kept: val}; od = order(env); at = od.index(kept)
    c, e, o, ran, _, seen = run(L + '/nolc.command', env); thr = {x for x in P if x in seen}
    want = {x for x in P if od.index(x) > at and x not in CAP} if stops else set(); good = thr == want and ran
    if not good: bad.append(label)
    s = lambda v: sorted(x.decode() for x in v)
    print(f'{"OK  " if good else "DIFF"} {label}: listed before: {s(x for x in P if od.index(x) < at)}; after: {s(x for x in P if od.index(x) > at)}; through: {s(thr)} | expected {s(want)}; exit {c}; stderr {e}')
    c, e, o, ran, _, seen = run(O + '/base.command', env); left = [x for x in P if x in seen]; print(f'     control, the file as emitted: through {left}, stderr {e}, kept name there: {kept in seen}')
    if left or not ran: miss.append('emitted ' + label)
for kept in (b'B', b'AAA_COAGENT_BYTES', b'zz_bytes', b'QA_KEEP_1', b'D22', b'K7', b'Wq'): loc('lone byte FF in ' + kept.decode(), U, kept, b'a\xffb', True)
loc('a valid letter (C3 A9) in B, UTF-8', U, b'B', b'caf\xc3\xa9', False)
loc('byte E9 in B, an 8-bit locale', I8, b'B', b'caf\xe9', False)
loc('byte FF in B, no locale variable set', {}, b'B', b'a\xffb', False)
for own in (b'ANTHROPIC_OWN', b'CLAUDECODE'):
    env = {**U, own: b'a\xffb'}; c, e, o, ran, _, seen = run(L + '/nolc.command', env); print(f'NOTE the name whose OWN value holds the byte, {own.decode()}: through {own in seen}; exit {c}; stderr {e}')
print('RESULT: rows unlike expected:', bad, '| controls silent:', miss)
