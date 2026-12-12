import subprocess, hashlib, textwrap, re, json, sys
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H = '88fd7ba855d8a0b8364c385ab66a68178a434e87'
M = 'fc59c31c648cbfaf0d3c1846ca25af8904edc860'
MN = '1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac'
OUT = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/_scratch_KT4_sim_out.txt'
out = []
def p(*a):
    out.append(' '.join(str(x) for x in a))
def blob(rev, path):
    return subprocess.run(['git', '-C', R, 'show', rev + ':' + path], capture_output=True, check=True).stdout
def sha1(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
def subseq(small, big):
    i = 0
    for line in big:
        if i < len(small) and line == small[i]:
            i += 1
    return i == len(small), i

# ---------- control: my sha1 reproduces git's blob ids
for rev in (H, MN):
    ids = subprocess.run(['git', '-C', R, 'rev-parse', rev + ':BACKLOG.md'], capture_output=True, check=True).stdout.decode().strip()
    p('control blob id', rev[:8], sha1(blob(rev, 'BACKLOG.md')) == ids, ids)

# ---------- Item A: the merge result
bM, bH, bMN = blob(M, 'BACKLOG.md'), blob(H, 'BACKLOG.md'), blob(MN, 'BACKLOG.md')
p('sizes M H MN', len(bM), len(bH), len(bMN), 'lines', bM.count(b'\n'), bH.count(b'\n'), bMN.count(b'\n'))
p('H startswith M', bH.startswith(bM), 'MN startswith M', bMN.startswith(bM))
tail = bH[len(bM):]
p('lane tail bytes', len(tail), 'lines', tail.count(b'\n'), 'tail -c + offset', len(bM) + 1)
res = bMN + tail
p('result size', len(res), 'lines', res.count(b'\n'), 'sha1', sha1(res), 'check figure 8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67 equal', sha1(res) == '8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67')
L = lambda b: b.split(b'\n')
for name, b in (('M', bM), ('MN', bMN), ('H', bH)):
    p('subseq', name, subseq(L(b), L(res)))
p('control MN in H', subseq(L(bMN), L(bH)))
mk = re.compile(rb'^(<<<<<<<|=======$|>>>>>>>|\|\|\|\|\|\|\|)', re.M)
p('markers in result', len(mk.findall(res)))
p('non-ascii in result', sum(1 for c in res if c > 127) > 0)

# ---------- the new words
G = ("unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of "
     "JSON `true` is refused and an excluded name in the input is denied; in the owner's ALLOW a "
     "`dangerouslyDisableSandbox` of any other value but JSON `false`, and a hook working directory that is not "
     "absolute, are refused too ({cite}), while the both-agree view allows those two")
G_doc = G.format(cite='§10 rules 40 and 42')
G_rs = G.format(cite='docs/POLICY.md §10, rules 40 and 42')
G_bl = G.format(cite='docs/POLICY.md §10 rules 40 and 42')
OLDP = 'another refusal applies (a sandbox flag, a relative working directory, an excluded name)'
NB = ' '
PROTECT = ['a tool the gate has not been taught', 'JSON `true`', 'JSON `false`', 'rules 40 and 42', 'rows (b)', 'rows (a)', 'rows (f)']
def wrap(text, width, indent=''):
    for ph in PROTECT:
        text = text.replace(ph, ph.replace(' ', NB))
    lines = textwrap.wrap(text, width=width, initial_indent=indent, subsequent_indent=indent,
                          break_long_words=False, break_on_hyphens=False)
    return [l.replace(NB, ' ') for l in lines]

pol = blob(H, 'docs/POLICY.md').decode()
pl = pol.split('\n')
# P1 §3 row
o1 = 'allowed in both mode views for a bound session unless another refusal applies (a sandbox flag, a relative working directory, an excluded name) |'
n1 = 'allowed in both mode views for a bound session ' + G_doc + ' |'
p('P1 old count', pol.count(o1), 'new count', pol.count(n1), 'row line width after', len(pl[164].replace(o1, n1)))
# P2 §3a lines 267-270
o2 = '\n'.join(pl[266:270]) + '\n'
p('P2 old lines 267-270 count', pol.count(o2))
t2 = ('session with the link open, ' + G_doc + '. Whether APPROVE may offer "allow for this session" for them is the '
      "owner's decision, built later (BACKLOG). With a string `command` field either name is a terminal command (§3). "
      'Any other name under our prefix is strict until it is built and given its own line.')
assert ' '.join(l.strip() for l in pl[266:270]).replace(OLDP, 'X').replace('session with the link open, unless X.', '') != ''
n2l = wrap(t2, 112)
n2 = '\n'.join(n2l) + '\n'
p('P2 new lines', len(n2l), 'widths', [len(l) for l in n2l])
# P3 §11 lines 871-875
o3 = '\n'.join(pl[870:875]) + '\n'
p('P3 old lines 871-875 count', pol.count(o3))
old3 = ' '.join(l.strip() for l in pl[870:875])
p('P3 old joined', old3)
t3 = old3.replace('the two calls are allowed for a bound session with the link open, unless ' + OLDP[len('another refusal applies '):].join(['', '']) , 'XX')
t3 = old3.replace('the two calls are allowed for a bound session with the link open, unless another refusal applies (a sandbox flag, a relative working directory, an excluded name) (`t30`, rows (b));',
                  'the two calls are allowed for a bound session with the link open (`t30`, rows (b)), ' + G_doc + ';')
p('P3 replaced', t3 != old3)
n3l = wrap(t3, 115, '  ')
n3 = '\n'.join(n3l) + '\n'
p('P3 new lines', len(n3l), 'widths', [len(l) for l in n3l])
new = pol.replace(o1, n1).replace(o2, n2).replace(o3, n3)
for l in n2l + n3l:
    s = l.lstrip()
    if s.startswith(('- ', '|', '#', '* ', '+ ')) or re.match(r'^\d+\. ', s):
        p('BAD LINE START', l)
p('new POLICY bytes', len(new.encode()), 'lines', new.count('\n'), 'sha1', sha1(new.encode()))
norm = lambda s: re.sub(r'\s+', ' ', s)
for nm, s in (('H', pol), ('new', new)):
    p('POLICY', nm, 'old phrase', norm(s).count(OLDP), 'new phrase', norm(s).count(norm(G_doc)), 'taught phrase', s.count('a tool the gate has not been taught'),
      'relative working directory', norm(s).count('relative working directory'))
# t25 phrases
t25 = blob(H, 'crates/coagent-policy/tests/t25_owner_allow.rs').decode().split('\n')
lits = []
for line in t25[707:750]:
    s = line.strip()
    if s.startswith('"') and s.endswith('",'):
        lits.append(json.loads(s[:-1]))
p('t25 phrases', len(lits), 'found H', sum(pol.count(x) == 1 for x in lits), 'found new', sum(new.count(x) == 1 for x in lits), 'any in new', all(x in new for x in lits))
# t12: section 3a rows and sentence
def sec3a(s):
    st = s.find('\n## 3a. '); en = s[st + 1:].find('\n## ') + st + 1
    return s[st:en]
for nm, s in (('H', pol), ('new', new)):
    sec = sec3a(s)
    p('3a rows', nm, sum(1 for l in sec.split('\n') if l.startswith('| `')), 'sentence', 'A tool the gate has not been taught asks every time, on a red card.' in sec)
p('steps 7c 7d', '\n   7c. **' in new, '\n   7d. **' in new)

# P4 known.rs 107-108
kn = blob(H, 'crates/coagent-policy/src/known.rs').decode()
kl = kn.split('\n')
o4 = '\n'.join(kl[106:108]) + '\n'
p('P4 old count', kn.count(o4), 'non-ascii in known.rs', any(ord(c) > 127 for c in kn))
t4 = ("the owner decides); no reason line and no refused class of its own, so a mode allows it for a bound session "
      + G_rs + '.')
n4l = wrap(t4, 113, '    /// ')
n4 = '\n'.join(n4l) + '\n'
p('P4 new lines', len(n4l), 'widths', [len(l) for l in n4l])
knew = kn.replace(o4, n4)
p('new known.rs bytes', len(knew.encode()), 'sha1', sha1(knew.encode()))
p('known old phrase', norm(kn).count(OLDP), norm(knew).count(OLDP), 'new phrase', norm(knew).count(norm(G_rs)))

# BACKLOG block
L1 = ('- Correction (KNOWN-TOOLS fix round 2, 2026-12-12; the independent check\'s N5, by the coordinator\'s ruling), on '
      'the correction above that begins "Correction (KNOWN-TOOLS fix round, 2026-12-12; the independent check\'s F-3": '
      'its list "(a sandbox flag, a relative working directory, an excluded name)" was said of both mode views and holds as '
      'written for the owner\'s ALLOW alone. As built, the two peer reads are allowed in the mode views for a bound session '
      'with the link open ' + G_bl + ' (docs/POLICY.md, its §3 row, §3a and §11, and the doc of `Strict::OwnPeerRead` in '
      'crates/coagent-policy/src/known.rs now say so).')
L2 = ['- [ ] coagent-policy tests (KNOWN-TOOLS fix round 2): four rows of `t30` (i) are held by mutants applied by hand, not by red-control rows',
      '  - Where: crates/coagent-policy/tests/t30_own_inbox_tools.rs (`CREDENTIAL_GLOBS` rows `{src,lib}/.env` and `.env/..`; `OTHER_GLOBS` rows `.env{,.local}` and `/src/main.rs`); crates/coagent-policy/src/action.rs `glob_credential_name`; crates/coagent-policy/red-controls.sh',
      '  - Symptom: each row was shown red under one mutant of the fallback for a `glob` the pattern splitter refuses (the guard read on the whole `glob`; `.` and `..` parts not skipped; the last-part guard removed; the credential test skipped), applied by its text in a scratch copy, and green without it; no `cfg` variant and no row of the red script names them, so a whole run of the red script does not show their red',
      '  - Why deferred: the coordinator\'s ruling: a red variant is a product line, and this round adds none for these rows',
      '  - Discovered: 2026-12-12, the second independent check of lane KNOWN-TOOLS (its mutants of the fallback survived the lane\'s tests)']
L3 = ['- [ ] coagent-daemon tests: `gb_c_another_sessions_witness_is_not_consumed` compares the whole session status, clock fields included, so it can go red when a second passes between its two reads',
      '  - Where: crates/coagent-daemon/tests/gb_call_bound.rs (the `assert_eq!` with the message "(c) nothing handed out", against the status read before it); crates/coagent-daemon/src/engine.rs (the status fields `not_connected_since`, `last_proven_frame_s` and `oldest_unacked_s`, whole seconds elapsed, worked out at each status read)',
      '  - Symptom: red once at `fc59c31` in the KNOWN-TOOLS fix round (its daemon suite), the two status objects differing in `last_proven_frame_s` alone (1 against 0); green when re-run alone; not reproduced in 17 runs of the independent check on four trees',
      '  - Why deferred: the daemon crate is outside lane KNOWN-TOOLS (the coordinator\'s ruling); a fix (compare the status without the three elapsed-seconds fields, as the file\'s own `counts()` helper leaves them out) is for the daemon\'s owner',
      '  - Discovered: 2026-12-12, lane KNOWN-TOOLS\'s fix round and its second independent check']
block = '\n'.join([L1] + L2 + L3) + '\n'
bb = block.encode()
p('block bytes', len(bb), 'lines', block.count('\n'), 'sha1', sha1(bb), 'open entries', block.count('\n- [ ] ') + block.startswith('- [ ] '))
p('block absolutes', re.findall(r'(?i)\b(never|every|only|always|all)\b', block))
p('block non-ascii chars', sorted(set(c for c in block if ord(c) > 127)), 'BACKLOG has §', '§' in bMN.decode())
bl_new = res + bb
p('BACKLOG after block bytes', len(bl_new), 'lines', bl_new.count(b'\n'), 'sha1', sha1(bl_new))
p('BACKLOG old phrase H', norm(bH.decode()).count(OLDP), 'after', norm(bl_new.decode()).count(OLDP), 'new phrase after', norm(bl_new.decode()).count(norm(G_bl)))
p('BACKLOG ends with newline', res.endswith(b'\n'))
for nm in ('n1', 'n2', 'n3', 'n4'):
    pass
p('G absolutes', re.findall(r'(?i)\b(never|every|only|always|all)\b', G))
# write texts for the order
with open(OUT + '.texts', 'w') as f:
    f.write('=====P1 OLD\n' + o1 + '\n=====P1 NEW\n' + n1 + '\n')
    f.write('=====P2 OLD\n' + o2 + '=====P2 NEW\n' + n2)
    f.write('=====P3 OLD\n' + o3 + '=====P3 NEW\n' + n3)
    f.write('=====P4 OLD\n' + o4 + '=====P4 NEW\n' + n4)
    f.write('=====BLOCK\n' + block + '=====END\n')

# ---------- t30 edit (before rustfmt)
t30 = blob(H, 'crates/coagent-policy/tests/t30_own_inbox_tools.rs').decode()
e = [
 ('const CREDENTIAL_GLOBS: [&str; 15] = [\n', 'const CREDENTIAL_GLOBS: [&str; 17] = [\n'),
 ('    "../.env",\n', '    "../.env",\n    "{src,lib}/.env",\n    ".env/..",\n'),
 ('        for g in &CREDENTIAL_GLOBS[..13] {\n', '        for g in &CREDENTIAL_GLOBS[..15] {\n'),
 ('const OTHER_GLOBS: [&str; 6] = ["*", "*.rs", "*.env", "{.env,x}", "env*", ".e[n]v*"];\n',
  '/// `.env{,.local}` holds a brace in its last part, so it gets no target (a limit, recorded in BACKLOG); `/src/main.rs`\n'
  '/// is refused by the pattern splitter and its last part names no credential file.\n'
  'const OTHER_GLOBS: [&str; 8] = [\n    "*",\n    "*.rs",\n    "*.env",\n    "{.env,x}",\n    "env*",\n    ".e[n]v*",\n    ".env{,.local}",\n    "/src/main.rs",\n];\n'),
]
t = t30
for o, n in e:
    p('t30 anchor count before', repr(o[:40]), t.count(o), 'new before', t30.count(n))
    t = t.replace(o, n)
for o, n in e:
    p('t30 after old', repr(o[:40]), t.count(o), 'new', t.count(n))
tl = t.split('\n')
for i, l in enumerate(tl, 1):
    if 'assert!(ok, "T30-I: Grep glob' in l or 'T30-I targets: glob' in l or 'T30-I excluded: Grep glob' in l or 'eprintln!("REACH T30-I' in l or '"T30-I other glob' in l:
        p('t30 new line', i, l.strip()[:80])
for i, l in enumerate(t30.split('\n'), 1):
    if 'assert!(ok, "T30-I: Grep glob' in l or 'T30-I targets: glob' in l:
        p('t30 H line', i, l.strip()[:60])
p('t30 new widest', max(len(l) for l in tl), 'sha1 pre-fmt', sha1(t.encode()))
for g in ['"{src,lib}/.env"', '".env/.."', '".env{,.local}"', '"/src/main.rs"']:
    p('t30 H count', g, t30.count(g))

# ---------- mutants on action.rs
act = blob(H, 'crates/coagent-policy/src/action.rs').decode()
MUT = {
 'yd': ('.find(|c| !c.is_empty() && *c != "." && *c != "..")?;', '.find(|c| !c.is_empty())?;'),
 'yw': ("            if part.contains(['\\\\', '[', ']', '{', '}']) {\n", "            if glob.contains(['\\\\', '[', ']', '{', '}']) {\n"),
 'yg': ("            if part.contains(['\\\\', '[', ']', '{', '}']) {\n                return None;\n            }\n            part.to_string()\n",
        "            part.to_string()\n"),
 'my3': ("            part.to_string()\n        }\n    };\n", "            return Some(part.to_string());\n        }\n    };\n"),
}
for k, (o, n) in MUT.items():
    a2 = act.replace(o, n, 1)
    p('mutant', k, 'before old', act.count(o), 'new', act.count(n), 'after old', a2.count(o), 'new', a2.count(n), 'bytes delta', len(a2.encode()) - len(act.encode()))
with open(OUT + '.mut', 'w') as f:
    f.write(json.dumps(MUT, indent=1))
with open(OUT, 'w') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
