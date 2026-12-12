"""mkcopy.py <name> [edit...]: an archive copy of N3 in Q/<name>, laid against Q/ref before and after its edits.
Edits: bm1 bm3 (blocks of ADDENDUM-3), ab1 ab2 ab3 (AFTER-BLIND section 7), qo1 qo2 qo3 (mine), probe (zz_qa2.rs)."""
import os, subprocess, sys
Q = '/private/tmp/qa2n'; R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'; N = 'e87103bedca836c86cdde01270a19e0cfeabe861'
S = 'apps/desktop/src-tauri/'; WF, CK, MD = S + 'src/service/workfolder.rs', S + 'src/plugin/checks.rs', S + 'src/service/mod.rs'
A3 = '/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_APP-NOTES_ADDENDUM-3_fix-round-after-no-go.md'
t = open(A3, encoding='utf-8').read().splitlines(keepends=True)
def blk(n):
    i = [k for k, l in enumerate(t) if l == f'~~~ {n}\n']; assert len(i) == 1; j = k = i[0] + 1
    while t[k] != '~~~\n': k += 1
    return ''.join(t[j:k])
L173 = '    if checks::forbidden(work, env).is_err() || claude.iter().any(|c| inside(c)) {\n'
E = {
 'bm1': lambda: (WF, blk('BM1-OLD'), blk('BM1-NEW')),
 'bm3': lambda: (MD, blk('BM3-OLD'), blk('BM3-NEW')),
 'ab1': lambda: (CK, '    let forms = spellings(plugin_dir);\n', '    let forms = vec![fold(&plugin_dir.to_string_lossy())];\n'),
 'ab2': lambda: (CK, "    let mut s = p.replace('\\\\', \"/\").to_lowercase();\n", "    let mut s = p.replace('\\\\', \"/\");\n"),
 'ab3': lambda: (CK, "        if f.split('/').any(|n| n == \".claude\") {\n", "        if f.rsplit_once('/').is_some_and(|(a, _)| a.split('/').any(|n| n == \".claude\")) {\n"),
 'qo1': lambda: (WF, L173, '''    let near = |p: &Path| {
        p.ancestors().take(2).any(|a| {
            a.file_name()
                .is_some_and(|n| n.to_string_lossy().to_lowercase() == ".claude")
        })
    };
    let by_name = checks::forbidden(work, env).is_err()
        && (near(work) || std::fs::canonicalize(work).is_ok_and(|r| near(&r)));
    if by_name || claude.iter().any(|c| inside(c)) {
'''),
 'qo2': lambda: (CK, "        if f.split('/').any(|n| n == \".claude\") {\n", "        if f.split('/').any(|n| n.starts_with(\".claude\")) {\n"),
 'qo3': lambda: (MD, blk('BM3-OLD'), '''                                let rec: Option<DaemonRecord> =
                                    record::read(&self.sd(), record::DAEMON).ok().flatten();
                                if let Some(r) = rec.filter(|r| r.pid == s.pid) {
                                    self.adopt(st, s, r, false);
                                } else if !self.found(st, s) {
                                    return Ok(done.ended);
                                }
'''),
}
name, edits = sys.argv[1], sys.argv[2:]; d = f'{Q}/{name}'
os.mkdir(d); print(f"git -C '<repo>' archive {N} | tar -x -C {d}")
a = subprocess.Popen(['git', '-C', R, 'archive', N], stdout=subprocess.PIPE); x = subprocess.run(['tar', '-x', '-C', d], stdin=a.stdout); a.stdout.close(); assert a.wait() == 0 and x.returncode == 0
def cmp(when): print(when); r = subprocess.run(['/usr/bin/python3', '-B', f'{Q}/prog/trees.py', f'{Q}/ref', d], capture_output=True, text=True); print(r.stdout, end=''); return [l[9:] for l in r.stdout.splitlines() if l.startswith('differs: ')], 'links compared equal 3' in r.stdout
b, l = cmp('BEFORE'); assert not b and l
want = set()
for e in edits:
    if e == 'probe':
        p = S + 'tests/zz_qa2.rs'; open(f'{d}/{p}', 'xb').write(open(f'{Q}/prog/zz_qa2.rs', 'rb').read()); print('probe added')
    else:
        p, o, n = E[e](); f = f'{d}/{p}'; s = open(f, encoding='utf-8', newline='').read(); r = (s.count(o), s.count(n))
        if r != (1, 0): print('REFUSED', e, r); sys.exit(1)
        ln = s[:s.index(o)].count('\n') + 1; s2 = s.replace(o, n); open(f, 'w', encoding='utf-8', newline='').write(s2); print(f'{e}: {p}:{ln} old before 1 new before 0 new after {s2.count(n)} old after {s2.count(o)}')
    want.add(p)
b, l = cmp('AFTER'); assert set(b) == want and l, (b, want); print('RESULT: exactly the edited file(s)')
