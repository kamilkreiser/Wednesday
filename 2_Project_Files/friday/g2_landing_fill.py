#!/usr/bin/env python3
# g2_landing_fill.py - fills the five placeholders of the PC-UNINSTALL-GUARD-2 landing order (ADDENDUM-2) from the
# ROOT check's and the APP check's own output files. Modelled on sv17_fill.py. One-off, 2026-12-07.
# Usage: g2_landing_fill.py <final order path (no _DRAFT)> <HH:MM of a fresh ls-remote that showed main 3f800cde and
#        pc-uninstall-guard-2 3266ab97> [<root check output> <app check output>]
# The outputs default to /private/tmp/mc-g2a1.out and /private/tmp/ac-g2a1.out (the optional pair exists for the
# scratch proof only). Refuses (exit 1, message) unless:
#   root: exactly the 4 lines coagent_merge_check.sh prints on success for pc-uninstall-guard-2 at L (no runner
#         scripts), then MERGE_CHECK_EXIT 0;
#   app:  exactly the 15 lines coagent_app_check.sh prints on success for pc-uninstall-guard-2 at L against base M,
#         with APP_CHECK_SCOPE_ANY set (the one outside path is crates/coagent-daemon/tests/redirect_check.rs), then
#         MERGE_CHECK_EXIT 0.
# Writes the order in place.
import sys, re

L = '3266ab971e28b7827e26e761f420d412b02b1a5c'
M = '3f800cdefc9b9287e6bbd5dd44cbba045fde52fa'
BR = 'pc-uninstall-guard-2'
M_BACKLOG_BYTES = 425982   # git show 3f800cde:BACKLOG.md | wc -c, read 2026-12-07

def refuse(msg):
    sys.stderr.write('g2_landing_fill: REFUSED: ' + msg + '\n'); sys.exit(1)

if len(sys.argv) not in (3, 5): refuse('usage: g2_landing_fill.py <final order path> <HH:MM> [<root out> <app out>]')
p, t = sys.argv[1], sys.argv[2]
mcp = sys.argv[3] if len(sys.argv) == 5 else '/private/tmp/mc-g2a1.out'
acp = sys.argv[4] if len(sys.argv) == 5 else '/private/tmp/ac-g2a1.out'
if '_DRAFT' in p or not p.endswith('_PC-UNINSTALL-GUARD-2_ADDENDUM-2_landing-3f800cd.md'):
    refuse('not the final order path: ' + p)
if not re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d', t): refuse('time is not HH:MM: ' + t)

def lines(path):
    try: return [l for l in open(path).read().splitlines() if l.strip()]
    except OSError as e: refuse('cannot read %s: %s' % (path, e))

def match(name, out, exp):
    if len(out) != len(exp):
        refuse('%s: expected %d non-empty lines, found %d; last lines: %r' % (name, len(exp), len(out), out[-3:]))
    for i, (rx, line) in enumerate(zip(exp, out), 1):
        if not re.fullmatch(rx, line): refuse('%s line %d is %r, wanted /%s/' % (name, i, line, rx))

D = r'\d{4}-\d\d-\d\d \d\d:\d\d'
mc = lines(mcp)
match('root check', mc, [
    r'branch=%s head=%s want=%s %s' % (BR, L, L, D),
    r'check\.sh exit 0',
    r'MERGE CHECK OK %s %s' % (BR, L),
    r'MERGE_CHECK_EXIT 0',
])
ac = lines(acp)
match('app check', ac, [
    r'branch=%s head=%s want=%s base=%s %s' % (BR, L, L, M, D),
    r'changed paths: 4',
    r'scope: OUTSIDE apps/desktop and BACKLOG\.md:',
    r'crates/coagent-daemon/tests/redirect_check\.rs',
    r'scope: NOT ENFORCED by APP_CHECK_SCOPE_ANY: .+',
    r'BACKLOG\.md: base \(%d bytes\) is a byte prefix of head' % M_BACKLOG_BYTES,
    r'scope NOT ENFORCED \(see above\)',
    r'root programs build exit 0',
    r'app tests exit 0; ok lines [1-9]\d*; failed lines 0',
    r'deny aarch64-apple-darwin exit 0',
    r'deny x86_64-apple-darwin exit 0',
    r'deny x86_64-pc-windows-msvc exit 0',
    r'deny aarch64-pc-windows-msvc exit 0',
    r'APP CHECK OK %s %s' % (BR, L),
    r'MERGE_CHECK_EXIT 0',
])

try: s = open(p).read()
except OSError as e: refuse('cannot read the order %s: %s' % (p, e))
q = lambda ls: '; '.join('`%s`' % l for l in ls)
subs = (('{{MC_LINES}}', q(mc[:-1])),
        ('{{MC_EXIT_LINE}}', mc[-1]),
        ('{{AC_LINES}}', q(ac[:-1])),
        ('{{AC_EXIT_LINE}}', ac[-1]),
        ('{{LSREMOTE_TIME}}', t))
for k, v in subs:
    if s.count(k) != 1: refuse('placeholder %s found %d times, wanted 1' % (k, s.count(k)))
    s = s.replace(k, v)
if '{{' in s or '}}' in s: refuse('a placeholder is left after filling')
open(p, 'w').write(s)
print('filled', p, '; bytes', len(s.encode()), '; root lines', len(mc), '; app lines', len(ac))
