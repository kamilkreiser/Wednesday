# usage: python3 -I mutate.py <copy-root> <m26|mse|mn7|m27>
import sys
root, which = sys.argv[1], sys.argv[2]
p = root + '/apps/desktop/src-tauri/src/service/mod.rs'
t = open(p).read()
FA = '                self.log("File away the log refused: the daemon answering was not started by this app; nothing was sent to it");\n'
EN = '                self.log("End refused: the daemon answering was not started by this app; nothing was sent to it");\n'
FOUND = '                self.found(st, s);\n'
G = '            Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => {\n'
H = '            if !Service::held(st, &s) {\n                if matches!(st.owner, Owner::Foreign) {\n'
if which == 'm26':
    a, b = FA + FOUND, FA
elif which == 'mse':
    a, b = EN + FOUND, EN
elif which == 'mn7':
    a, b = G + FA, G.replace('if !self.ours(', 'if false && !self.ours(') + FA
elif which == 'm27':
    a, b = H, H.replace('            if !Service::held(', '            if false && !Service::held(', 1)
else:
    sys.exit('unknown')
n = t.count(a)
assert n == 1, (which, n)
open(p, 'w').write(t.replace(a, b, 1))
print(which, 'anchor found once; applied')
