#!/usr/bin/env python3
"""The mutants of kit B2153 (lane OX-C kit 2 part 2: the Server tests' step bound and its helper).
The tool of kit B2138 (mutants_c2.py, itself kit B2134's mutants_c1.py) byte for byte below its first two lines but for its file names.
The shape of kit B2128's mutants_b1.py with three changes: the rows are FROZEN by the kit (the product edits are frozen,
so every OLD text is known before the seat starts) and given in this folder's mutants_c2.json; each row names its SUITE
(the test project it builds and the executable it runs whole); and a cell label is `<Class>.<one or two letters and
two digits>` when the method starts so (`DA18_` -> `DA18`), else `<Class>.<method>`. A mutant MATCHES when every
expected cell is red AND no red cell lies outside its suite's listed cells ("at least these, nothing outside").

usage: python3 -I mutants_c3.py <rows.json> --list
       python3 -I mutants_c3.py <rows.json> <clone> <keep folder> apply <name>  |  ... undo <name>
       python3 -I mutants_c3.py <rows.json> <clone> <keep folder> run <lane folder> <owner word> [name ...]

<rows.json>: {"suites": {"<suite>": {"project": <csproj>, "exe": <test executable>, "prefix": <src path prefix>,
              "cells": [<label>, ...]}}, "rows": [[name, suite, path, old, new, "<label> ..."], ...]}
       name: [A-Za-z0-9]+; path: relative to <clone>, under its suite's prefix; old not empty and not equal to new;
       expected: at least one label, each in its suite's cells. --list refuses (exit 1) a row breaking any of these.
apply: refuses (exit 1) unless the OLD text occurs exactly once in its file; copies the file to <keep folder>/pre-<name>/
       first (refuses if that folder exists), writes the edit, prints `MUTANT <name> applied: <path> sha256 <a> -> <b>`.
undo:  copies the kept file back with shutil.copyfile, prints `MUTANT <name> undone: <path> equal True` only when the
       bytes and the sha256 equal the kept copy.
run:   for each name (all when none is given), in order: apply; ONE heavy job through <lane folder>/gate/heavy.py
       building its suite's test project; ONE heavy job running that suite's executable whole (`-noColor`, no
       selector); undo (always, also after a failed build). Prints per mutant
       `MUTANT <name> | <suite> | Total <n> Failed <n> | red <cells> | expected <cells> MATCH|DIFFER | undone equal True|False`
       and last `MUTANTS: <m> of <n> MATCH, <u> of <n> undone equal` (exit 0 only when every one matched and was undone).
       A theory's rows count once (the label is the cell). A Total of 0 or a missing Total line is DIFFER.
       Logs: <lane folder>/logs/mb-<name>.log and mt-<name>.log.
"""
import hashlib, json, os, re, shutil, subprocess, sys


def sha(b):
    return hashlib.sha256(b).hexdigest()


def label(cls, name):
    m = re.match(r'([A-Za-z]{1,2}[0-9]{2})_', name)
    return cls + '.' + (m.group(1) if m else name)


spec = json.load(open(sys.argv[1], encoding='utf-8'))
SUITES = spec['suites']
M = spec['rows']
bad = []
for row in M:
    ok = len(row) == 6 and re.fullmatch(r'[A-Za-z0-9]+', str(row[0])) is not None and row[1] in SUITES
    if ok:
        name, suite, path, old, new, cells = row
        ok = path.startswith(SUITES[suite]['prefix']) and bool(old) and old != new and bool(cells.split()) \
            and set(cells.split()) <= set(SUITES[suite]['cells'])
    if not ok:
        bad.append(str(row[0]))
names_all = [m[0] for m in M]
if len(set(names_all)) != len(names_all):
    bad.append('duplicate names')
BY = {m[0]: m for m in M}


def apply(clone, keep, name):
    _, _, path, old, new, _ = BY[name]
    full = os.path.join(clone, path)
    kept = os.path.join(keep, 'pre-' + name, os.path.basename(path))
    data = open(full, 'rb').read()
    n = data.count(old.encode())
    if n != 1:
        print('MUTANT %s refused: OLD text occurs %d times in %s' % (name, n, path))
        return False
    os.makedirs(os.path.dirname(kept), exist_ok=False)
    shutil.copyfile(full, kept)
    open(kept + '.sha256', 'w').write(sha(data) + '\n')
    out = data.replace(old.encode(), new.encode())
    open(full, 'wb').write(out)
    print('MUTANT %s applied: %s sha256 %s -> %s' % (name, path, sha(data), sha(out)))
    return True


def undo(clone, keep, name, quiet=False):
    _, _, path, _, _, _ = BY[name]
    full = os.path.join(clone, path)
    kept = os.path.join(keep, 'pre-' + name, os.path.basename(path))
    before = open(kept + '.sha256').read().strip()
    shutil.copyfile(kept, full)
    now = open(full, 'rb').read()
    ok = now == open(kept, 'rb').read() and sha(now) == before
    if not quiet:
        print('MUTANT %s undone: %s equal %s' % (name, path, ok))
    return ok


if sys.argv[2:] == ['--list']:
    for name, suite, path, old, new, cells in M:
        print('%s %s %s old %d bytes new %d bytes red at least %s' % (name, suite, path, len(old), len(new), cells))
    if bad:
        print('LIST REFUSED: rows %s' % ' '.join(bad))
        sys.exit(1)
    print('LIST: %d mutants, %d suites, %d cells' % (len(M), len(SUITES), sum(len(s['cells']) for s in SUITES.values())))
    sys.exit(0)
if bad:
    sys.exit('rows refused: ' + ' '.join(bad))
clone, keep, verb = sys.argv[2:5]
if verb == 'apply':
    sys.exit(0 if apply(clone, keep, sys.argv[5]) else 1)
if verb == 'undo':
    sys.exit(0 if undo(clone, keep, sys.argv[5]) else 1)
if verb != 'run':
    sys.exit('verb must be apply, undo or run')
lane, owner = sys.argv[5], sys.argv[6]
names = sys.argv[7:] or names_all
heavy = [sys.executable, '-I', os.path.join(lane, 'gate', 'heavy.py'), lane, owner]
matched = undone = 0
for name in names:
    suite = BY[name][1]
    S = SUITES[suite]
    expected = set(BY[name][5].split())
    if not apply(clone, keep, name):
        print('MUTANT %s | %s | REFUSED | expected %s DIFFER | undone equal n/a' % (name, suite, ' '.join(sorted(expected))))
        continue
    total, failed, reds, built, seen_total = 0, 0, set(), True, True
    try:
        b = subprocess.run(heavy + ['mb-' + name, clone, '--', 'dotnet', 'build', S['project'], '-c', 'Release', '--no-restore', '-p:NuGetAudit=false'],
                           capture_output=True, text=True)
        built = b.returncode == 0
        if built:
            tag = 'mt-' + name
            subprocess.run(heavy + [tag, clone, 'TIMEOUT=600', '--', os.path.join(clone, S['exe']), '-noColor'], capture_output=True, text=True)
            log = open(os.path.join(lane, 'logs', tag + '.log'), encoding='utf-8', errors='replace').read()
            t = re.search(r'Total: (\d+), Errors: (\d+), Failed: (\d+)', log)
            if t and t.group(1) != '0':
                total, failed = int(t.group(1)), int(t.group(3))
            else:
                seen_total = False
            for cls, n in re.findall(r'^\s*Datasec\.Suite\.[\w.]*?(\w+)\.(\w+)(?:\(|\s).*\[FAIL\]', log, re.M):
                reds.add(label(cls, n))
    finally:
        ok = undo(clone, keep, name, quiet=True)
    red = ' '.join(sorted(reds)) or 'NONE'
    if not built:
        red = 'BUILD-FAILED'
    verdict = 'MATCH' if built and seen_total and total > 0 and expected <= reds and reds <= set(S['cells']) else 'DIFFER'
    matched += verdict == 'MATCH'
    undone += ok
    print('MUTANT %s | %s | Total %s Failed %s | red %s | expected %s %s | undone equal %s' % (name, suite, total, failed, red, ' '.join(sorted(expected)), verdict, ok), flush=True)
print('MUTANTS: %d of %d MATCH, %d of %d undone equal' % (matched, len(names), undone, len(names)))
sys.exit(0 if matched == len(names) and undone == len(names) else 1)
