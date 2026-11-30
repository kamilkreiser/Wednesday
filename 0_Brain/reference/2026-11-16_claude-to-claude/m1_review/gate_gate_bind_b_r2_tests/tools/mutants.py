# Make the mutant trees (copies of d37f2d1 by git archive), keep each diff, build and run the two guard
# tests, each in its own target. usage: python3 -B mutants.py m8 m9 m8u m9u mall
import difflib, os, subprocess, sys

C = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'
T = C + '/tools/target/qgbbr2-b4af4a'
W = C + '/tools/tmp/qgbbr2/b4af4a'
HEAD = 'd37f2d1bda28884a4d9f9b1d5f91bc01e70eafe7'
GATE = 'crates/coagent-daemon/src/gate.rs'
ANCHOR = '        let v = verdict(&d);\n'


def after_verdict(cond):
    # The override sits AFTER the policy's decision, so the witness is recorded as before.
    return ANCHOR + '''        let v = if %s {
            Verdict {
                decision: "allow",
                reason: "coagent: qgbbr2 plant".into(),
                halt: false,
            }
        } else {
            v
        };
''' % cond


MINE = {
    'm8u': '!tainted',
    'm9u': '!tainted && input.tool_name == "Bash"',
    'mall': 'true',
    # a Note only: the never-tainted session passed through only while a CoAgent session is ACTIVE
    'm8a': '!tainted && !self.tainted.is_empty() && peer.is_some()',
}

for name in sys.argv[1:]:
    tree = T + '/' + name
    path = tree + '/' + GATE
    old = open(T + '/head/' + GATE).read()
    if not os.path.exists(tree):
        os.mkdir(tree)
        tar = T + '/' + name + '.tar'
        subprocess.run(['git', '-C', T + '/gho', 'archive', '--format=tar', '-o', tar, HEAD], check=True)
        subprocess.run(['tar', '-xf', tar, '-C', tree], check=True)
        if name in ('m8', 'm9'):
            subprocess.run(['patch', '--no-backup-if-mismatch', path, W + '/copied/%s.diff' % name], check=True)
        else:
            assert old.count(ANCHOR) == 1
            open(path, 'w').write(old.replace(ANCHOR, after_verdict(MINE[name])))
    new = open(path).read()
    assert new != old
    d = ''.join(difflib.unified_diff(old.splitlines(1), new.splitlines(1), 'd37f2d1/' + GATE, name + '/' + GATE))
    open(W + '/logs/%s.diff' % name, 'w').write(d)
    changed = subprocess.run(['diff', '-rq', T + '/head', tree], capture_output=True, text=True).stdout.splitlines()
    print(name, 'files differing from head/:', len(changed), changed, flush=True)
    run = [sys.executable, '-B', W + '/scratch/run.py', tree, 't-' + name]
    if subprocess.run(run + [name + '_build', 'cargo', 'build', '--workspace', '--bins', '--locked']).returncode:
        sys.exit('build failed: ' + name)
    subprocess.run(run + [name + '_tests', 'cargo', 'test', '--locked', '--no-fail-fast', '-p', 'coagent-daemon',
                          '--test', 'p1p_taint_persists', '--test', 'la_every_decision']
                   + (['--test', 'gbb_gate'] if name == 'm8a' else []))
