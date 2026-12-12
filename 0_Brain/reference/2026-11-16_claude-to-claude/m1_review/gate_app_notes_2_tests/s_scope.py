"""Cell (D): scope and protected bytes of H..N3. Read verbs only; every check has a control."""
import difflib, hashlib, re, subprocess
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H, T, W, N, M = '6c2db79743a91bd9483d8204f16cd0c192c45782', '9127ca523dd259b33b5f838b632767626ca7de88', 'b54c08c7b1e4091ee0b8fa56c2e63ee35a01ea1f', 'e87103bedca836c86cdde01270a19e0cfeabe861', '1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
A3 = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_APP-NOTES_ADDENDUM-3_fix-round-after-no-go.md'
A = 'apps/desktop'; S = A + '/src-tauri'
def g(*a): return subprocess.run(['git', '-C', R, *a], capture_output=True, check=True).stdout
def show(s, p): return g('show', f'{s}:{p}')
bad = []
def ok(c, t):
    print('OK  ' if c else 'BAD ', t)
    if not c: bad.append(t)
def fires(c, t): ok(c, '  control fires: ' + t)
tests = {S + '/tests/sv_end_restart.rs', S + '/tests/sv_work_folder.rs'}
words = {A + '/README.md', S + '/src/launch/plan.rs', S + '/src/service/uninstall.rs', S + '/src/service/workfolder.rs'}
for a, b, n, want in ((H, N, 'H N3', tests | words | {'BACKLOG.md'}), (H, T, 'H T', tests), (T, W, 'T W', words), (W, N, 'W N3', {'BACKLOG.md'})):
    got = set(g('diff', '--name-only', a, b).decode().split()); ok(got == want, f'{n}: {len(got)} paths as named'); fires(got != want - {sorted(want)[0]}, 'one name dropped')
def lines(a, b, p):
    out = []; f = None; inh = False
    for l in g('diff', '-U0', a, b, '--', p).decode().split('\n'):
        if l.startswith('diff --git'): inh = False
        elif l.startswith('+++ '): f = l[6:]
        elif l.startswith('@@'): inh = True
        elif inh and l[:1] in '+-' and l: out.append((f, l[0], l[1:]))
    return out
doc = lambda x: re.match(r'\s*//[/!]', x[2]) is not None
ctl = [x for x in lines(M, H, S + '/src') if not doc(x)]
fires(len(ctl) > 100, f'M..H src prints {len(ctl)} non-doc lines')
pl = lines(H, N, S + '/src'); code = [x for x in pl if not doc(x)]
print('     changed src lines:', len(pl), 'of them not doc:', len(code))
for x in pl: print('     ', x[1], x[0].split('/src/')[1], '|', x[2][:170])
ok({x[0] for x in pl if doc(x)} == {S + '/src/launch/plan.rs', S + '/src/service/workfolder.rs'}, 'doc lines only in plan.rs and workfolder.rs')
ok(len(code) == 2 and all(x[0].endswith('uninstall.rs') and x[2].strip().startswith('UninstallError::Data => "') for x in code), 'the only non-doc lines: the one string of UninstallError::Data (- and +)')
ids = [S + '/src/service/mod.rs', S + '/src/service/state.rs', S + '/src/launch/mod.rs', S + '/src/launch/words.rs', S + '/src/plugin/checks.rs', S + '/src/client.rs', S + '/tests/sv_support/mod.rs', S + '/tests/ln_mac_script.rs', S + '/tests/ln_mac_names.rs', S + '/tests/ln_mac_start_standin.rs', A + '/ui/claude.js', S + '/build.rs', A + '/Cargo.toml', A + '/Cargo.lock', S + '/Cargo.toml', 'Cargo.toml', 'Cargo.lock', 'crates', 'scripts']
rp = lambda s, p: g('rev-parse', f'{s}:{p}').decode().strip()
ok(all(rp(H, p) == rp(N, p) for p in ids), f'{len(ids)} ids equal at H and N3'); wf = S + '/src/service/workfolder.rs'; fires(rp(H, wf) != rp(N, wf), f'workfolder.rs {rp(H, wf)[:12]} {rp(N, wf)[:12]}')
for p, n in ((S + '/tests/sv_end_restart.rs', 15282), ('BACKLOG.md', 465569)):
    a, b = show(H, p), show(N, p); ok(len(a) == n and b.startswith(a), f'{p}: H ({len(a)} bytes) a byte prefix of N3 ({len(b)})'); fires(not b.startswith(bytes([a[0] ^ 1]) + a[1:]), 'first byte flipped')
def ops(a, b): return [(t, j1 + 1, j2) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
a, b = (show(s, S + '/tests/sv_work_folder.rs').decode().splitlines(keepends=True) for s in (H, N))
o = ops(a, b); ok(o == [('insert', 76, 82), ('insert', 96, 99)], f'sv_work_folder.rs: {o}')
c = list(b); c[9] = 'x' + c[9]; fires(any(t == 'replace' for t, *_ in ops(a, c)), 'a changed old line is a replace')
pa, pb = (show(s, S + '/src/launch/plan.rs').decode() for s in (H, N))
def item(t, n):
    ls = t.splitlines(keepends=True); i = [k for k, l in enumerate(ls) if re.match(r'pub (?:const|static|fn) ' + n + r'\b', l)]
    assert len(i) == 1, (n, i); i = i[0]; j = i
    if 'fn ' in ls[i]:
        while ls[j].rstrip('\n') != '}': j += 1
    else:
        while not ls[j].rstrip('\n').endswith(';'): j += 1
    return ''.join(ls[i:j + 1]), i, ls
for n in ('MAC_REMOVE', 'MAC_MOVED_LINE', 'never_passed', 'NEVER_PASS', 'NEVER_PASS_PREFIX', 'PC_PASS', 'pc_env', 'pc_version_env', 'pass_list'):
    try: x, y = item(pa, n)[0], item(pb, n)[0]; ok(x == y, f'plan.rs {n} byte-equal ({len(x)} chars)')
    except AssertionError as e: ok(False, f'plan.rs {n}: not found once {e}')
def docof(t):
    _, i, ls = item(t, 'MAC_REMOVE'); j = i
    while ls[j - 1].startswith('///'): j -= 1
    return ''.join(ls[j:i])
fires(docof(pa) != docof(pb), "MAC_REMOVE's doc differs")
RX = re.compile(r'^\s*pub\b|\bunsafe\b|remove_|Command::new|std::process')
ad = [x for p in ('.',) for x in lines(H, N, p) if x[1] == '+']; print('     added lines:', len(ad))
hit = [x for x in ad if RX.search(x[2])]; ok(not hit, f'no pub/unsafe/remove_/process in added lines {[(h[0], h[2][:80]) for h in hit]}')
fires(all(RX.search(s) for s in ('pub fn a() {}', '    pub fn a() {}', 'unsafe {', '  fs::remove_file(p)', 'Command::new("x")', '    std::process::exit(1)')), 'six planted lines')
t = open(A3, encoding='utf-8').read().splitlines(keepends=True)
def blk(n):
    i = [k for k, l in enumerate(t) if l == f'~~~ {n}\n']; assert len(i) == 1; j = i[0] + 1; k = j
    while t[k] != '~~~\n': k += 1
    return ''.join(t[j:k])
for n, p in (('WF', wf), ('UN', S + '/src/service/uninstall.rs'), ('PL', S + '/src/launch/plan.rs'), ('RM81', A + '/README.md'), ('RM87', A + '/README.md'), ('SW-A', S + '/tests/sv_work_folder.rs'), ('SW-B', S + '/tests/sv_work_folder.rs')):
    h, x = show(H, p).decode(), show(N, p).decode(); o_, n_ = blk(n + '-OLD'), blk(n + '-NEW'); r = (h.count(o_), h.count(n_), x.count(o_), x.count(n_)); ok(r == (1, 0, 1 if n == 'SW-B' else 0, 1), f'{n}: old,new at H, old,new at N3 = {r}')
for p, ns in ((wf, ['WF']), (S + '/src/service/uninstall.rs', ['UN']), (S + '/src/launch/plan.rs', ['PL']), (A + '/README.md', ['RM81', 'RM87']), (S + '/tests/sv_work_folder.rs', ['SW-A', 'SW-B'])):
    h = show(H, p).decode()
    for n in ns: h = h.replace(blk(n + '-OLD'), blk(n + '-NEW'))
    ok(h == show(N, p).decode(), f'{p}: N3 = H with the order\'s blocks, byte for byte')
bl = blk('BL-APPEND').encode(); ap = show(N, 'BACKLOG.md')[465569:]; sha = lambda d: hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest()
ok(ap == bl and len(ap) == 2076 and ap.count(b'\n') == 5 and sha(ap) == 'c7477495c9be9b7528e91dbf704f4437016f52ad', f'BACKLOG append = BL-APPEND, {len(ap)} bytes, blob {sha(ap)[:12]}'); fires(sha(show(H, 'BACKLOG.md')) == rp(H, 'BACKLOG.md'), "the blob formula gives H's own id")
er = show(N, S + '/tests/sv_end_restart.rs')[15282:].decode(); e3 = blk('ER-APPEND'); sq = lambda s: re.sub(r'\s+', '', s)
ok(sq(er) == sq(e3), f'row e = ER-APPEND but for white space ({er.count(chr(10))} lines, the order {e3.count(chr(10))})'); fires(sq(er) != sq(e3.replace('"e: the line"', '"e: line"')), 'one changed message')
print('RESULT:', 'all as named' if not bad else bad)
