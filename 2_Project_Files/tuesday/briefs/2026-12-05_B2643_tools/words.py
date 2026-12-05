#!/usr/bin/env python3
"""The word counts of kit B1813 over a text that goes into the repository (a commit message, the added lines of a diff).

usage: python3 -I words.py <file> [<file> ...]      |      python3 -I words.py --control

Counts, case-insensitive and underscore-aware, the same classes the second review counted over the head (its item 7):
ban-list names, B-numbers, clarification ids, ticket keys, seat ids, card ids, the words product owner, coordinator,
review, gate, ruling, the verbs decided / ruled / approved / instructed, finding and round numbers; and bytes outside
printable ASCII and tabs. Prints one line per file and `WORDS: clean (<n> files)` with exit 0 when every count is 0,
else `WORDS: <n> hits` with exit 1. --control plants one line per class and must print `CONTROL FIRED: 13 of 13`.
"""
import re, sys

BAN = ['Kam', 'Kamil', 'Kreiser', 'Steve', 'Peter', 'Paul', 'Blanchard', 'Inch', 'Waite', 'Tuesday', 'Wednesday', 'Friday']
PATS = [
    ('ban-list names', '|'.join(r'(?<![A-Za-z])%s(?![a-z])' % x for x in BAN)),
    ('B-numbers', r'(?<![A-Za-z0-9])B1[0-9]{3}(?![0-9])'),
    ('clarification ids', r'(?<![A-Za-z0-9])C-[0-9]{1,2}(?![0-9])'),
    ('ticket keys', r'OXPD[12]-[0-9]+'),
    ('seat ids', r'(?<![A-Za-z0-9])(SEAT-X[0-9]+|X[1-9][0-9]?(?![0-9A-Za-z])|s[23][0-9]{2}(?![0-9A-Za-z]))'),
    ('card ids', r'datasec-oxpd-[a-z0-9-]+'),
    ('product owner', r'product[ _-]owner'),
    ('coordinator', r'(?<![A-Za-z])coordinator'),
    ('review', r'(?<![A-Za-z])review'),
    ('gate', r'(?<![A-Za-z])gate(?![a-z])'),
    ('ruling', r'(?<![A-Za-z])ruling(?![a-z])'),
    ('decided, ruled, approved, instructed', r'(?<![A-Za-z])(decided|ruled|approved|instruct[a-z]*)(?![a-z])'),
    ('finding or round numbers', r'(?<![A-Za-z])(finding|round)[ _-]?[0-9]'),
]
CONTROL = ['x_by_Kreiser_y', 'see B1813', 'entry C-45', 'OXPD2-15', 'SEAT-X12 did it', 'datasec-oxpd-logging-x', 'the product owner',
           'the coordinator', 'after the review', 'the gate said', 'by the ruling', 'he approved it', 'finding 1 of round 3']


def count(text):
    return [(name, len(re.findall(p, text, re.I))) for name, p in PATS]


if sys.argv[1] == '--control':
    fired = 0
    for (name, p), line in zip(PATS, CONTROL):
        n = len(re.findall(p, line, re.I))
        fired += n >= 1
        print('  control %-40s %-28r -> %d' % (name, line, n))
    quiet = sum(n for _, n in count('Use the key word Passphrase; the delegate aggregates a preview of rounds and findings'))
    print('CONTROL FIRED: %d of %d | a harmless line (delegate, aggregates, preview, rounds, findings) counts %d' % (fired, len(PATS), quiet))
    sys.exit(0 if fired == len(PATS) and quiet == 0 else 1)
hits = 0
for f in sys.argv[1:]:
    data = open(f, 'rb').read()
    text = data.decode('utf-8', 'replace')
    c = count(text)
    bad = sum(1 for b in data if b > 126 or (b < 32 and b != 10))
    hits += sum(n for _, n in c) + bad
    print('%s | %d bytes, %d lines | bytes outside printable ASCII and line feed %d | %s' % (f, len(data), data.count(b'\n'), bad, '; '.join('%s %d' % kv for kv in c)))
print('WORDS: clean (%d files)' % (len(sys.argv) - 1) if hits == 0 else 'WORDS: %d hits' % hits)
sys.exit(0 if hits == 0 else 1)
