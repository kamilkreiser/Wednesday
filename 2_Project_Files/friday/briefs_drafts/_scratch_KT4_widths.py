import subprocess, sys
R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
H = '88fd7ba855d8a0b8364c385ab66a68178a434e87'
def blob(rev, path):
    return subprocess.run(['git', '-C', R, 'show', rev + ':' + path], capture_output=True, check=True).stdout
pol = blob(H, 'docs/POLICY.md').decode().split('\n')
for a, b in [(255, 271), (860, 876)]:
    print('POLICY', a, b, [(i, len(pol[i - 1])) for i in range(a, b + 1)])
print('POLICY widest', max(len(l) for l in pol))
kn = blob(H, 'crates/coagent-policy/src/known.rs').decode().split('\n')
print('known widest', max(len(l) for l in kn), 'doc widest', max(len(l) for l in kn if l.lstrip().startswith('///')))
print('known 100-110', [(i, len(kn[i - 1])) for i in range(100, 111)])
t30 = blob(H, 'crates/coagent-policy/tests/t30_own_inbox_tools.rs').decode().split('\n')
print('t30 widest', max(len(l) for l in t30), '803-805', [(i, len(t30[i - 1])) for i in range(803, 806)])
act = blob(H, 'crates/coagent-policy/src/action.rs').decode()
anchors = {
 'Y-D old': '.find(|c| !c.is_empty() && *c != "." && *c != "..")?;',
 'Y-D new': '.find(|c| !c.is_empty())?;',
 'Y-W old': "            if part.contains(['\\\\', '[', ']', '{', '}']) {\n",
 'Y-W new': "            if glob.contains(['\\\\', '[', ']', '{', '}']) {\n",
 'Y-G old': "            if part.contains(['\\\\', '[', ']', '{', '}']) {\n                return None;\n            }\n",
 'MY-3 old': "            part.to_string()\n        }\n    };\n",
 'MY-3 new': "            return Some(part.to_string());\n        }\n    };\n",
 'P1 fallback match': 'let last = match crate::glob::split_pattern(glob) {',
}
for k, v in anchors.items():
    print('action.rs count', k, act.count(v))
