#!/usr/bin/env python3
# sv17_fill.py - fills the four placeholders of the SERVICES landing order (ADDENDUM-17) from the app check's own
# output file. Modelled on pr5_fill.py. One-off, 2026-12-07.
# Usage: sv17_fill.py <final order path (no _DRAFT)> <HH:MM of a fresh ls-remote that showed main d0da59ae and services 3f800cde> [<app check output file>]
# The output file defaults to /private/tmp/ac-sv16.out (the third argument exists for the scratch proof only).
# Refuses (exit 1, message) unless the output file is exactly the 12 lines coagent_app_check.sh prints on success for
# services 3f800cde against base d0da59ae, then MERGE_CHECK_EXIT 0. Writes the order in place.
import sys, re

L = '3f800cdefc9b9287e6bbd5dd44cbba045fde52fa'
M = 'd0da59aec5c374bf5ac842114ee28b52375f5e95'

def refuse(msg):
    sys.stderr.write('sv17_fill: REFUSED: ' + msg + '\n'); sys.exit(1)

if len(sys.argv) not in (3, 4): refuse('usage: sv17_fill.py <final order path> <HH:MM> [<app check output>]')
p, t = sys.argv[1], sys.argv[2]
outp = sys.argv[3] if len(sys.argv) == 4 else '/private/tmp/ac-sv16.out'
if '_DRAFT' in p or not p.endswith('_ADDENDUM-17_landing-d0da59a.md'): refuse('not the final order path: ' + p)
if not re.fullmatch(r'\d\d:\d\d', t): refuse('time is not HH:MM: ' + t)

try: out = [l for l in open(outp).read().splitlines() if l.strip()]
except OSError as e: refuse('cannot read %s: %s' % (outp, e))
if len(out) != 12: refuse('expected 12 non-empty lines, found %d; last lines: %r' % (len(out), out[-3:]))
exp = [
    re.compile(r'branch=services head=%s want=%s base=%s \d{4}-\d\d-\d\d \d\d:\d\d' % (L, L, M)),
    re.compile(r'changed paths: \d+'),
    re.compile(r'BACKLOG\.md: base \(\d+ bytes\) is a byte prefix of head'),
    re.compile(r'scope OK'),
    re.compile(r'root programs build exit 0'),
    re.compile(r'app tests exit 0; ok lines (\d+); failed lines 0'),
    re.compile(r'deny aarch64-apple-darwin exit 0'),
    re.compile(r'deny x86_64-apple-darwin exit 0'),
    re.compile(r'deny x86_64-pc-windows-msvc exit 0'),
    re.compile(r'deny aarch64-pc-windows-msvc exit 0'),
    re.compile(r'APP CHECK OK services %s' % L),
    re.compile(r'MERGE_CHECK_EXIT 0'),
]
for i, (rx, line) in enumerate(zip(exp, out), 1):
    if not rx.fullmatch(line): refuse('line %d is %r, wanted /%s/' % (i, line, rx.pattern))
okc = exp[5].fullmatch(out[5]).group(1)

s = open(p).read()
subs = (('{{AC_LINES}}', '; '.join('`%s`' % l for l in out[:11])),
        ('{{AC_EXIT_LINE}}', out[11]),
        ('{{AC_OK_COUNT}}', okc),
        ('{{LSREMOTE_TIME}}', t))
for k, v in subs:
    if s.count(k) != 1: refuse('placeholder %s found %d times, wanted 1' % (k, s.count(k)))
    s = s.replace(k, v)
if '{{' in s or '}}' in s: refuse('a placeholder is left after filling')
open(p, 'w').write(s); print('filled', p, '; bytes', len(s.encode()), '; ok lines', okc)
