"""Make copy Q/<name> from git archive H with ONE closed edit; write its diff -r against Q/h."""
import os, subprocess, sys
Q = '/private/tmp/qa-af-4ae4e3'; H = '83e5387ac1c2c98828e7aae3e4702ae4b44c3b05'; A = 'apps/desktop/'
V = A + 'src-tauri/src/views.rs'; J = A + 'ui/app.js'
M8 = 'for (const el of document.querySelectorAll("[disabled]")) el.disabled = !1;\n'  # mk_mutant.py EDITS["8"], verbatim
EDITS = {
 'g1': [(J, None, M8)],
 'g2': [(J, None, 'for (const el of document.getElementsByTagName("input")) el.disabled = false;\n')],
 'g3': [(J, None, 'document.forms[0].elements[0].disabled = false;\n')],
 'g4': [(J, None, 'document.body.firstElementChild.setAttribute("aria-x", ""); document.body.firstElementChild["dis" + "abled"] = false;\n')],
 'g5': [(J, None, '$("back").disabled = false; $("code-entry");\n')],
 'm1': [(V, '                after: 0,\n                start: this,\n                shown: cur.shown,', '                after: cur.after,\n                start: this,\n                shown: cur.shown,')],
 'm2': [(V, 'if (prev.is_some() && this != prev) || last < cur.after {', 'if prev.is_some() && this != prev {')],
 'm3': [(V, 'let dropped = r["dropped"].as_u64().unwrap_or(0);', 'let dropped = 0u64;')],
 'm4': [(V, 'if shown > 0 && shown.is_multiple_of(coagent_daemon::watch::NOTICE_EVERY) {', 'if false && shown > 0 && shown.is_multiple_of(coagent_daemon::watch::NOTICE_EVERY) {')],
 'm5': [(V, 's.bytes().all(|b| b.is_ascii_alphanumeric())', 's.bytes().all(|b| b.is_ascii_hexdigit())')],
 'm6': [(J, '        const v = await invoke("cmd_activity", { cursor });\n', '        const v = await invoke("cmd_activity", { cursor });\n        list.replaceChildren();\n')],
 'm7': [(J, 'setTimeout(tick, wait);', 'setTimeout(tick, 500);')],
}
n = sys.argv[1]; src = sys.argv[2] if len(sys.argv) > 2 else None
d = f'{Q}/{n}'; os.makedirs(d)
a = subprocess.run(['git', '-C', Q + '/gho', 'archive', H], capture_output=True, check=True).stdout
subprocess.run(['tar', '-x', '-C', d], input=a, check=True)
for path, old, new in EDITS[n.rstrip('w')]:
    p = os.path.join(d, path); s = open(p, encoding='utf-8').read()
    if old is None:
        assert s.endswith('\n'); s2 = s + new
    else:
        assert s.count(old) == 1, (path, s.count(old)); s2 = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s2)
if n.endswith('w'):  # driver copy of a mutant: add the driver file too
    import shutil; shutil.copy(f'{Q}/src/qa_af_window.rs', f'{d}/{A}src-tauri/tests/qa_af_window.rs')
r = subprocess.run(['diff', '-r', '-x', 'gen', Q + '/h', d], capture_output=True, text=True)
out = '\n'.join(l for l in r.stdout.split('\n') if 'Directory loop' not in l)
open(f'{Q}/logs/{n.upper()}_diff.txt', 'w').write(out); print(out)
