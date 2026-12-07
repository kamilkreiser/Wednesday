# mx.py : make the six QA-LAUNCH-3 mutant copies Q/m<n> from H (git archive), apply each exact edit with its
# anchor asserted (count == 1), and print the hunk. Never removes anything; refuses an existing folder.
import os, subprocess, sys
Q = '/private/tmp/ql3-2f27833'
H = '2f27833b8dd41664eade264d394c16c65604819e'
PLAN = 'apps/desktop/src-tauri/src/launch/plan.rs'
MOD = 'apps/desktop/src-tauri/src/launch/mod.rs'
TEST = 'apps/desktop/src-tauri/tests/ln_mac_script.rs'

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

def once(s, a):
    c = s.count(a)
    assert c == 1, (a, c)
    return s.index(a)

# MX-1 in plan.rs: the four refusal lines (Rust escapes \n) cut out of MAC_REMOVE
def cut_plan(s):
    i = once(s, 'set --\\nif [ -n ') + len('set --\\n')
    k = s.index('\\nfi\\n', i)
    assert s.count('\\nfi\\n') == 1
    return s[:i] + s[k + len('\\nfi\\n'):]
# MX-1p's test copy: REMOVE holds real newlines
def cut_test(s):
    i = once(s, 'set --\nif [ -n \\"$(') + len('set --\n')
    k = s.index('\nfi\n', i)
    return s[:i] + s[k + len('\nfi\n'):]
# MX-2: the refusal's exit 1 (inside MAC_REMOVE) -> exit 0; NOT the cd line's `|| exit 1`
def exit0_plan(s):
    a = '\\n  exit 1\\nfi\\n'
    once(s, a)
    return s.replace(a, '\\n  exit 0\\nfi\\n')
def exit0_test(s):
    a = '\n  exit 1\nfi\n'
    once(s, a)
    return s.replace(a, '\n  exit 0\nfi\n')
# MX-3 / MX-4: combine's body between `-> ClaudeCheck {` and its matching `}`
MX3 = ('    let others = claude.ok && work_folder.ok && addon.ok && program.ok;\n'
       '    let plan = if others { plan } else { Part::blocked(vec![words::PLAN_WAITS_TEXT.into()]) };\n'
       '    let ready = others && plan.ok;\n'
       '    ClaudeCheck { ready, claude, work_folder, addon, program, plan }\n')
MX4 = ('    let ready = claude.ok && work_folder.ok && addon.ok && program.ok && plan.ok;\n'
       '    ClaudeCheck { ready, claude, work_folder, addon, program, plan }\n')
def body(new):
    def f(s):
        i = once(s, 'pub fn combine(')
        j = s.index(') -> ClaudeCheck {\n', i) + len(') -> ClaudeCheck {\n')
        # the matching close: the first line that is exactly '}' after j
        k = s.index('\n}\n', j) + 1
        old = s[j:k]
        assert old.count('{') == old.count('}') + 0 or True
        print('--- combine body replaced (old):\n' + old + '--- new:\n' + new)
        return s[:j] + new + s[k:]
    return f

MUT = {
    'm1': [(PLAN, cut_plan)],
    'm1p': [(PLAN, cut_plan), (TEST, cut_test)],
    'm2': [(PLAN, exit0_plan)],
    'm2p': [(PLAN, exit0_plan), (TEST, exit0_test)],
    'm3': [(MOD, body(MX3))],
    'm4': [(MOD, body(MX4))],
}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        d = tree(n)
        for rel, fn in MUT[n]:
            edit(d, rel, fn)
        r = subprocess.run(['diff', '-r', '-U0', '-x', 'gate', f'{Q}/h', d], capture_output=True)
        print(f'===== {n}: diff -r Q/h Q/{n} (exit {r.returncode})')
        print(r.stdout.decode(errors='replace'))
