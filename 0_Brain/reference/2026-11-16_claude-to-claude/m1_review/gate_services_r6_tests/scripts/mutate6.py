# usage: python3 -I mutate6.py <copy-root> <m6r|m6s|m6e|m6pc|m6el|m6d|m6a>  (anchors from H6 4251016)
import sys
root, which = sys.argv[1], sys.argv[2]
p = root + '/apps/desktop/src-tauri/src/service/mod.rs'
t = open(p).read()
S8 = ' ' * 8; S12 = ' ' * 12; S16 = ' ' * 16; S20 = ' ' * 20; S24 = ' ' * 24; S28 = ' ' * 28
R = (S20 + 'if rec.is_none() || self.adoptable(&s, rec.as_ref()).is_err() {\n'
     + S24 + 'if self.line() != Line::RunningOutsideUnchecked {\n'
     + S28 + 'self.set_line(Line::RunningOutsideUnchecked);\n'
     + S24 + '}\n')
SS = S12 + "// no signal either; left running, as 4b's tail, still held and probed.\n" + S12 + 'Probe::NoAnswer => {\n'
EA = (S12 + 'Probe::NoAnswer => {\n' + S16 + 'self.set_line(Line::NoAnswer);\n'
      + S16 + 'return Err(Line::NoAnswer.text().into());\n')
EF = EA + S12 + '}\n' + S12 + '_ => 0,\n'
DA = (S12 + '// Something holds the name without answering: never a start over it (T1 1d).\n'
      + S12 + 'Probe::NoAnswer => {\n' + S16 + 'st.gen += 1;\n' + S16 + 'st.owner = Owner::Silent;\n'
      + S16 + 'self.log("the daemon this app held is gone or does not answer, and something holds its connection without answering; nothing started");\n'
      + S16 + 'self.set_line(Line::NoAnswer);\n' + S16 + 'self.probe_silent(st.gen);\n' + S16 + 'return;\n' + S12 + '}\n')
AA = (S12 + 'self.log("a relay left by an earlier run of the app was stopped (RULING 7)");\n'
      + S12 + 'if self.line() != Line::RunningOutsideUnchecked {\n')
M = {
 'm6r': (R, S20 + 'if rec.is_none() || self.adoptable(&s, rec.as_ref()).is_err() {\n'),
 'm6s': (SS, SS.replace('Probe::NoAnswer => {', 'Probe::NoAnswer if false => {')),
 'm6e': (EF, S12 + '_ => 0,\n'),
 'm6pc': (EA, EA.replace('Probe::NoAnswer => {', 'Probe::NoAnswer if mac => {')),
 'm6el': (EA, EA.replace(S16 + 'self.set_line(Line::NoAnswer);\n', '')),
 'm6d': (DA, ''),
 'm6a': (AA, AA.replace('if self.line() != Line::RunningOutsideUnchecked {', 'if false {')),
}
a, b = M[which]
n = t.count(a)
assert n == 1, (which, n)
open(p, 'w').write(t.replace(a, b, 1))
print(which, 'anchor found once; applied')
