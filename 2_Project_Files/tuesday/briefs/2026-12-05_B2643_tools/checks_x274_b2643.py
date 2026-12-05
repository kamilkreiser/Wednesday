#!/usr/bin/env python3
"""The added-line checks of kit B2643 (seat X274), written by the drafter. Read-only: it reads the files it is given.

usage: python3 -I -B checks_x274_b2643.py <unified diff> [<name-status file>] [<message file>]
       python3 -I -B checks_x274_b2643.py --control

<unified diff>: `git diff <BASE>` (or `--cached`) of the lane, `a/` and `b/` paths; <name-status file>: the output of
`git diff --name-status --no-renames <BASE>`; <message file>: the commit message file. Prints one `CHECK <n> <name>: ...`
line per check and last `CHECKS: <p> of <n> PASS` (exit 0 only when every check passed). --control plants one breaking
input per check and prints `CONTROL <n> <name>: FIRED|SILENT`, last `CONTROLS: <f> of <n> FIRED` (exit 0 only when all fired).

The checks (frame: the added and removed lines of the diff, file header lines excluded; the message when given):
 C1 property      the name-status rows are exactly `M\t<ROUTES>` and `M\t<CELLS>` (skipped when no file is given)
 C2 comment-only  <ROUTES> has exactly 2 changed lines (one removed, one added), each a `///` comment line (m1 only)
 C3 calls         no Thread.Sleep, Task.Delay, Console.Write, Enum.Parse, StreamWriter, File.Append, File.Write, .Log
 C4 ids           no B-number or seat id: `(?<![A-Za-z0-9])(B2[0-9]{3}|X[12][0-9]{2})(?![0-9A-Za-z])` after splitting on `_`,
                  and `b` plus four digits in any case; over the added lines and the message
 C5 word          `oxpd2` in any case: 0 over the added lines and the message
 C6 ascii         every added line is printable ASCII (no tab, no carriage return)
 C7 raw           no C# raw string opener (three quote characters) in an added line
"""
import re, sys

ROUTES = 'src/Datasec.Suite.Server/Panel/MailflowRoutes.cs'
CELLS = 'tests/Datasec.Suite.Server.Tests/PanelMailComposeCellTests.cs'
CALLS = ['Thread.Sleep', 'Task.Delay', 'Console.Write', 'Enum.Parse', 'StreamWriter', 'File.Append', 'File.Write', '.Log']
ID = re.compile(r'(?<![A-Za-z0-9])(B2[0-9]{3}|X[12][0-9]{2})(?![0-9A-Za-z])')
BNUM = re.compile(r'(?<![A-Za-z0-9])b[0-9]{4}(?![0-9])', re.I)


def lines_of(diff):
    """(path, sign, text) for every added or removed line; file header lines are not lines of a file."""
    out, path = [], None
    for line in diff.split('\n'):
        if line.startswith('+++ '):
            path = line[4:].split('\t')[0]
            path = path[2:] if path.startswith('b/') else path
            continue
        if line.startswith('--- ') or line.startswith('diff ') or line.startswith('index ') or line.startswith('@@'):
            continue
        if line[:1] in ('+', '-') and path is not None:
            out.append((path, line[0], line[1:]))
    return out


def run(diff, names, message):
    rows = lines_of(diff)
    added = [t for p, s, t in rows if s == '+']
    texts = added + ([message] if message is not None else [])
    res = []
    if names is None:
        res.append(('C1 property', True, 'skipped (no name-status file)'))
    else:
        got = sorted(l for l in names.split('\n') if l.strip())
        want = sorted(['M\t' + ROUTES, 'M\t' + CELLS])
        res.append(('C1 property', got == want, 'rows %d %s' % (len(got), got)))
    bad = [t for p, s, t in rows if p == ROUTES and not t.lstrip(' ').startswith('///')]
    n_routes = sum(1 for p, _, _ in rows if p == ROUTES)
    res.append(('C2 comment-only', not bad and n_routes == 2, 'ROUTES lines %d (want 2: one removed, one added), not a /// comment %d' % (n_routes, len(bad))))
    hits = {c: sum(t.count(c) for t in added) for c in CALLS}
    res.append(('C3 calls', sum(hits.values()) == 0, ' '.join('%s=%d' % kv for kv in hits.items())))
    ids = sum(len(ID.findall(part)) for t in texts for part in re.split(r'_', t)) + sum(len(BNUM.findall(t)) for t in texts)
    res.append(('C4 ids', ids == 0, 'count %d' % ids))
    word = sum(len(re.findall('oxpd2', t, re.I)) for t in texts)
    res.append(('C5 word', word == 0, 'count %d' % word))
    nonascii = sum(1 for t in added for ch in t if not (32 <= ord(ch) < 127))
    res.append(('C6 ascii', nonascii == 0, 'characters outside printable ASCII %d (added lines %d)' % (nonascii, len(added))))
    raw = sum(t.count('"' * 3) for t in added)
    res.append(('C7 raw', raw == 0, 'count %d' % raw))
    return res


if __name__ == '__main__':
    if sys.argv[1:] == ['--control']:
        good = ('--- a/%s\n+++ b/%s\n@@ -1 +1 @@\n-/// old words\n+/// new words\n'
                '--- a/%s\n+++ b/%s\n@@ -1 +1,2 @@\n+    int x = 1;\n' % (ROUTES, ROUTES, CELLS, CELLS))
        names = 'M\t%s\nM\t%s\n' % (ROUTES, CELLS)
        base = {n: ok for n, ok, _ in run(good, names, 'Mailflow: words')}
        planted = [
            ('C1 property', good, names + 'A\tsrc/x.cs\n', 'm'),
            ('C2 comment-only', good.replace('+/// new words', '+    int y = 2;'), names, 'm'),
            ('C3 calls', good + '+    await Task.Delay(1);\n', names, 'm'),
            ('C4 ids', good, names, 'note _X274_ and _B2643_'),
            ('C5 word', good + '+// OXPD2-6\n', names, 'm'),
            ('C6 ascii', good + '+// é\n', names, 'm'),
            ('C7 raw', good + '+    string s = ' + '"' * 3 + 'x' + '"' * 3 + ';\n', names, 'm'),
        ]
        fired = 0
        for name, d, n, msg in planted:
            r = {k: ok for k, ok, _ in run(d, n, msg)}
            f = base[name] and not r[name]
            fired += f
            print('CONTROL %s: %s' % (name, 'FIRED' if f else 'SILENT'))
        print('CONTROLS: %d of %d FIRED' % (fired, len(planted)))
        sys.exit(0 if fired == len(planted) else 1)
    diff = open(sys.argv[1], encoding='utf-8').read()
    names = open(sys.argv[2], encoding='utf-8').read() if len(sys.argv) > 2 else None
    message = open(sys.argv[3], encoding='utf-8').read() if len(sys.argv) > 3 else None
    res = run(diff, names, message)
    for n, ok, info in res:
        print('CHECK %s: %s | %s' % (n, 'PASS' if ok else 'FAIL', info))
    p = sum(1 for _, ok, _ in res if ok)
    print('CHECKS: %d of %d PASS' % (p, len(res)))
    sys.exit(0 if p == len(res) else 1)
