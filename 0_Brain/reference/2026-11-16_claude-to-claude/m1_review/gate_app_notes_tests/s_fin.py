# fin.py: fill.json for verdict.py
import json,subprocess
Q='/private/tmp/qapn-6c2db79/'
L=open(Q+'lists.txt').read().split('\n')
by='\n'.join(l for l in L if l.startswith('  tests/'))
add='\n'.join(l for l in L if l.startswith('  + '))
du=subprocess.run(['du','-sh',Q[:-1]],capture_output=True,text=True).stdout.split()[0]
F={
'BLUFM':'68 lines, 164 passed, 0 failed. No test was removed; the 21 added are the lane\'s.',
'BLUF5':'four sentences that are false in a corner (Major, small effect). One is an uninstall message that can name the wrong folder; no product code calls that uninstall yet.',
'T1M':'''| `M`, README block (build from empty targets, fmt, clippy, root, test) | 13:50:03 | 13:55:15 (312 s) | 68 | 164 | 0 | 0 |
| `M`, `--list` | 13:55:15 | 13:55:30 (15 s) | - | - | - | - |
| `M`, `--nocapture` | 13:55:30 | 13:58:44 (194 s) | 77 | 173 | 0 | 0 |''',
'T1NAMES':'''- At `M`: every `STEP` exited 0; `Compiling coagent-app v0.0.1 (/private/tmp/qapn-6c2db79/b/apps/desktop/src-tauri)` and `Compiling coagent-daemon v0.0.1 (/private/tmp/qapn-6c2db79/b/crates/coagent-daemon)` in `t1_b_1build.log`; 230 red controls fired; the same two tests not run; the same two wanted panic lines. Clippy's first run there, from an empty target, exited 0; a second with `-v` had nothing left to check, so the file-by-file proof I have for `H` I do not have for `M`.
- The two lists by program: 185 names at `H`, 164 at `M`, none removed (control: a name added to a copy of `M`'s list is reported), 21 added:

```
'''+add+'''
```

- Every test of the files the lane changed or added (README block run at `H`):

```
'''+by+'''
```''',
'LANDW':'Its base figures (68 / 164 / 0; 77 / 173 / 0 / 230) are mine too. Its settings checksums I did not repeat: this check never reads those files.',
'GTEXT':'''2026-12-12 13:59:08 AEDT: `ls-remote origin refs/heads/main` printed `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` = `M`. Main has not moved past the lane's base: the merged tree is `H` itself; its tests are (T1)'s. `merge-base --is-ancestor M H` exits 0. Nothing was built for this cell.''',
'DU':du}
json.dump(F,open(Q+'fill.json','w'))
