# P1/P2/P3 for QA-GATE-BIND-B (bd53c1). git read verbs only, on the seat's own clone `gho`.
import subprocess, sys, re, hashlib, os
G = os.environ['QB'] + '/gho'
BASE, HEAD, MID = '945087df630682d89bba4751ab79371842472471', '55f64a18260b95eb1620e4128dc0f0cfd6708fea', '1e459db'
def git(*a, check=True):
    r = subprocess.run(['git', '--no-optional-locks', '-C', G] + list(a), capture_output=True)
    if check and r.returncode: raise SystemExit('git %s: rc %d %s' % (a, r.returncode, r.stderr.decode()))
    return r
def show(c, p): return git('show', '%s:%s' % (c, p)).stdout
OWNED = ['crates/coagent-daemon/src/gate.rs', 'crates/coagent-daemon/tests/gbb_gate.rs', 'crates/coagent-daemon/build.rs',
         'crates/coagent-mcp/build.rs', 'scripts/red-controls-daemon.sh', 'docs/DAEMON.md', 'BACKLOG.md']
def names(a, b): return git('diff', '--name-only', a, b).stdout.decode().split()
def p1_scope(a, b):
    out = [n for n in names(a, b) if n not in OWNED]
    return out
print('P1 names head:', names(BASE, HEAD))
print('P1 unowned (head):', p1_scope(BASE, HEAD))
print('P1 CONTROL 86c79db..945087d unowned:', p1_scope('86c79db', BASE))
# build.rs: head minus the two added lines == base; lines at end of RED
for p in ['crates/coagent-daemon/build.rs', 'crates/coagent-mcp/build.rs']:
    b, h = show(BASE, p).decode().split('\n'), show(HEAD, p).decode().split('\n')
    add = [i for i, l in enumerate(h) if l in ('    // lane GATE-BIND-B (the owner\'s ruling, CLARIFICATIONS C-34): the ask\'s text names no requester', '    "card_names_requester",')]
    h2 = [l for i, l in enumerate(h) if i not in add]
    print('P1', p, 'added idx', add, 'head-minus-added == base bytes:', '\n'.join(h2).encode() == show(BASE, p), 'next line after added:', repr(h[add[-1]+1]), 'line before:', repr(h[add[0]-1]))
# red script: added lines are consecutive, after GB-5 row, start with GATE-BIND-B comment
def added_lines(a, b, p):
    d = git('diff', '-U0', a, b, '--', p).stdout.decode().split('\n')
    hunks = [l for l in d if l.startswith('@@')]
    return hunks, [l for l in d if l.startswith('-') and not l.startswith('---')], [l for l in d if l.startswith('+') and not l.startswith('+++')]
hk, rm, ad = added_lines(BASE, HEAD, 'scripts/red-controls-daemon.sh')
hs = show(HEAD, 'scripts/red-controls-daemon.sh').decode().split('\n')
i = [k for k, l in enumerate(hs) if '|GB-5"' in l][0]
print('P1 red script hunks', hk, 'removed', len(rm), 'added', len(ad), '; line after GB-5 row:', repr(hs[i+1][:40]), '; GBB-3 row followed by:', repr(hs[i+7]))
# DAEMON.md hunks inside §8
dm = show(HEAD, 'docs/DAEMON.md').decode().split('\n')
heads = [(k+1, l) for k, l in enumerate(dm) if re.match(r'^## ', l)]
hk, rm, ad = added_lines(BASE, HEAD, 'docs/DAEMON.md')
print('P1 DAEMON.md hunks', hk)
db = show(BASE, 'docs/DAEMON.md').decode().split('\n')
bh = [(k+1, l) for k, l in enumerate(db) if re.match(r'^## ', l)]
def sect(hl, n):
    s = [x for x in hl if x[0] <= n]; return s[-1] if s else None
for h in hk:
    m = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', h)
    ob, oc, nb, nc = int(m[1]), int(m[2] or 1), int(m[3]), int(m[4] or 1)
    print('   hunk', h.split('@@')[1], 'base section', sect(bh, ob), 'head section', sect(heads, nb), 'head section of last line', sect(heads, nb + max(nc,1) - 1))
# BACKLOG prefix
bb, hb = show(BASE, 'BACKLOG.md'), show(HEAD, 'BACKLOG.md')
print('P1 BACKLOG base is byte prefix of head:', hb.startswith(bb), 'base lines', bb.count(b'\n'), 'head lines', hb.count(b'\n'), 'added bytes', len(hb)-len(bb))
flip = bytearray(hb); k = len(bb)//2; flip[k] ^= 1
print('P1 CONTROL one flipped byte inside the base part (offset %d): prefix test ->' % k, bytes(flip).startswith(bb))
# P2
PROT = '''961c92eda61f5dc18e6e5ba95682f6087a3e6bff7139d71b76cba42bd6964bba  Cargo.toml
cd92a00c34d64befb242c730efa51c9ee0b722ff43d1ea23ee05d2541555ef94  Cargo.lock
5e4349e029542fc8a4d98b266e74c6a1241542faaaaa6d02fbb8a11314c03ce1  scripts/check.sh
bb4e2552e6e2c7a0e9424d99ca4c9911d5b291593017591f5270892b8706a4c0  crates/coagent-daemon/src/main.rs
872906287524e5bb466b15cdef0664968922e852a3725dddcf98bf8d237958d9  crates/coagent-daemon/src/release.rs
c627983c169d9b82add075d320daa2a9b77582697c121009c92734f41b2c816d  crates/coagent-daemon/src/release_audit.rs
915428cf52e3a01c7a070826ecb58b1f1f2574292ef0b3acce69e659d40ab475  crates/coagent-daemon/src/activity.rs
4f374ab2b2d2470e30344cb69eceef66e5a2e5c93b861efd951e801d8f4857f8  crates/coagent-daemon/src/watch.rs
a438237a1a3ddcf21a0c376192aa572c457cbd9ebbce18ac033a3c6b061de51f  crates/coagent-daemon/src/audit.rs
450c8ed56c14e389953cce335125a62e0b99cded01e118f983603c46d01f0334  crates/coagent-daemon/src/limits.rs
908e5708a8e802f35e410aa55a349706a95e74f124d1648ca5a0a986066d3b3c  crates/coagent-daemon/src/store.rs
efdf4a4abe554cc2e8e7f1cd780c9375ac124284ffec2f950362dea230c01bda  crates/coagent-daemon/src/link.rs
220b978055d6c20a97d7e7d04e260d605b3760e29fdfa65c2e9ba8f235243ee5  crates/coagent-daemon/src/recovery.rs
d85f56a597484b7c64f85ee293bba4b987b21ce60ddfdb85e8d6eda3176c1c51  crates/coagent-daemon/src/datadir.rs
ee80cadb45ed5491c5730507c09d7e40ea4f9aeeacfc2138484eacc2610f3d95  crates/coagent-daemon/src/ipc.rs
b27c3dbda832694bf764684bbcd9e75176730c48a49a204db3a30ecb270d9436  crates/coagent-daemon/src/engine.rs
1ee5785a1412318dc71e69602f4c8842eb41d9769ec793cbf88f7a1600290ba0  crates/coagent-daemon/tests/release_audit.rs
968da82e9d67a993b1a468e828dff221d04516e5a64cf936289e2f48d5e84ece  crates/coagent-daemon/tests/gb_call_bound.rs
a83ebcae35b3cd24c2da55f4626771841ea7d9f366bdd08fa366d27d2751638b  crates/coagent-daemon/tests/p1p_support/mod.rs
85dcbd1080ec0fc2c45305458eff6124978412f95441c477342aa1e0d6e81a27  crates/coagent-daemon/tests/la_support/mod.rs
a07dac6ae1584034f32402bbf36c04d45d9d8a55e3933b4716147ffea3dbce58  crates/coagent-mcp/src/main.rs
8375470f3ae299b3215fc25d2ebf91475f658d1208f4d5b93ef6597550358015  crates/coagent-hook/src/main.rs
35476e5634ae55d2c91d872c0ea63dc6cf62fbc29ca76633bdbdb62fdc1dcce7  crates/coagent-hook/build.rs
c79504722cc5617cf3ec9d1ea6bd00a4a522e281ac151604679eb36ee396af59  crates/coagent-policy/src/engine.rs
6ac4bcb4db92ab36270b61194e5b2efc14c12452ac4790aeda054638e0f80dd4  crates/coagent-policy/src/owner_mode.rs'''
bad = 0; n = 0
for line in PROT.split('\n'):
    h, p = line.split('  '); n += 1
    for c in (BASE, HEAD):
        if hashlib.sha256(show(c, p)).hexdigest() != h: bad += 1; print('P2 MISMATCH', c[:7], p)
print('P2 protected: %d paths, %d mismatches at base+head' % (n, bad))
print('P2 tree tests/gate base', git('rev-parse', BASE + ':crates/coagent-daemon/tests/gate').stdout.decode().strip(), 'head', git('rev-parse', HEAD + ':crates/coagent-daemon/tests/gate').stdout.decode().strip())
r = git('show', BASE + ':nonexistent', check=False); print('P2 CONTROL missing path: rc', r.returncode, r.stderr.decode().strip())
# P3
def nocomment(b): return [l for l in b.decode().split('\n') if not re.match(r'^\s*//', l)]
import difflib
def ncdiff(a, b):
    return [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and not l.startswith(('+++', '---'))]
for p in ['crates/coagent-daemon/src/gate.rs', 'crates/coagent-daemon/build.rs', 'crates/coagent-mcp/build.rs']:
    print('P3', p, 'base->head non-comment diff:', ncdiff(nocomment(show(BASE, p)), nocomment(show(HEAD, p))))
for p in ['crates/coagent-daemon/src/gate.rs', 'crates/coagent-daemon/build.rs', 'crates/coagent-mcp/build.rs', 'crates/coagent-daemon/tests/gbb_gate.rs']:
    print('P3', p, '1e459db->55f64a1 non-comment diff:', ncdiff(nocomment(show(MID, p)), nocomment(show(HEAD, p))))
rs = [n for n in names(MID, HEAD) if n.endswith('.rs')]; print('P3 .rs touched by 1e459db..55f64a1:', rs)
# controls
g = show(HEAD, 'crates/coagent-daemon/src/gate.rs')
c1 = g.replace(b'halt: false,\n        },\n        Decision::Ask', b'halt: true,\n        },\n        Decision::Ask', 1)
print('P3 CONTROL code byte changed:', c1 != g, ncdiff(nocomment(show(BASE, 'crates/coagent-daemon/src/gate.rs')), nocomment(c1)))
c2 = g.replace(b'    // stay as they are.\n', b'    stay as they are.\n', 1)
print('P3 CONTROL // removed from a comment line:', c2 != g, ncdiff(nocomment(show(BASE, 'crates/coagent-daemon/src/gate.rs')), nocomment(c2)))
