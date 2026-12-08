# mx.py : make the four QA-LAUNCH-4 mutant copies Q/m<n> from H (git archive), apply each exact edit with its
# anchor asserted (count == 1), and print the hunk. Never removes anything; refuses an existing folder.
import os, subprocess, sys
Q = '/private/tmp/ql4-d3f9f3f'
H = 'd3f9f3fcc06c6a77828f3a506d6f3674ecfc266c'
WORDS = 'apps/desktop/src-tauri/src/launch/words.rs'
MOD = 'apps/desktop/src-tauri/src/launch/mod.rs'

def tree(name):
    d = f'{Q}/{name}'
    assert not os.path.exists(d), d
    os.mkdir(d)
    a = subprocess.run(['git', '-C', Q + '/gho', 'archive', H], capture_output=True, check=True).stdout
    subprocess.run(['tar', '-x', '-C', d], input=a, check=True)
    return d

def edit(d, rel, fn):
    p = f'{d}/{rel}'
    s = open(p).read()
    t = fn(s)
    assert t != s, (d, rel)
    open(p, 'w').write(t)

def rep(a, b):
    def f(s):
        c = s.count(a)
        assert c == 1, (a, c)
        return s.replace(a, b)
    return f

ARMS = ("        ProgramState::Blocked(l) if l.ends_with(['.', '!', '?']) => Part::blocked(vec![l.clone()]),\n"
        "        ProgramState::Blocked(l) => Part::blocked(vec![format!(\"{l}.\")]),\n")
MS2 = "        ProgramState::Blocked(l) => Part::blocked(vec![l.clone()]),\n"
MS3 = "        ProgramState::Blocked(l) => Part::blocked(vec![format!(\"{l}.\")]),\n"
MUT = {
    # MS-1: inside TRUST_TEXT's value, ` and files.` -> `.`
    'm1': [(WORDS, rep(' and may update its own settings and files.";', ' and may update its own settings.";'))],
    # MS-2: the two Blocked arms -> H0's one arm
    'm2': [(MOD, rep(ARMS, MS2))],
    # MS-3: the two Blocked arms -> a stop added to EVERY blocked line
    'm3': [(MOD, rep(ARMS, MS3))],
    # MS-4: words PREPENDED to TRUST_TEXT's value (R1 "exactly"; the answer no longer prefix + sentence)
    'm4': [(WORDS, rep('pub const TRUST_TEXT: &str = "CoAgent starts your own Claude Code',
                       'pub const TRUST_TEXT: &str = "Your Claude Code settings are left untouched. CoAgent starts your own Claude Code'))],
}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        d = tree(n)
        for rel, fn in MUT[n]:
            edit(d, rel, fn)
        r = subprocess.run(['diff', '-r', '-U0', f'{Q}/h', d], capture_output=True)
        print(f'===== {n}: diff -r Q/h Q/{n} (exit {r.returncode})')
        print(r.stdout.decode(errors='replace'))
