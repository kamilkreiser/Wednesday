import re, glob, sys
H, B = sys.argv[1], sys.argv[2]
def code_only(t): return '\n'.join(l[:l.find('//')] if '//' in l else l for l in t.split('\n'))
cb = code_only(open(f'{B}/apps/desktop/src-tauri/src/client.rs').read()); ch = code_only(open(f'{H}/apps/desktop/src-tauri/src/client.rs').read())
print('client.rs code_only equal B/H:', cb == ch, ' control (one char changed) equal:', cb == ch.replace('fn wire', 'fn wirx', 1))
ALLOWED = {'ipc::IPC_VERSION','ipc::MAX_RESPONSE_LINE','datadir::ipc_path','watch::render','watch::NOTICE','watch::HEADER','watch::GATE_OFF_TEXT','watch::RESTARTED_TEXT','watch::dropped_text','watch::NOTICE_EVERY','watch::POLL'}
def scan(files, extra=''):
    used = {}; bad = []
    for f in files:
        t = open(f).read() + extra
        for m in re.finditer(r'coagent_daemon::([A-Za-z_][A-Za-z0-9_]*(?:::[A-Za-z_][A-Za-z0-9_]*)*)', t):
            used.setdefault(m.group(1), []).append(f.split('/src/')[-1])
        for pat in ['use coagent_daemon', 'coagent_daemon::{', 'coagent_daemon as']:
            if pat in t: bad.append((f, pat))
    return used, bad
files = sorted(glob.glob(f'{H}/apps/desktop/src-tauri/src/**/*.rs', recursive=True))
used, bad = scan(files)
print('files:', [f.split('/src-tauri/')[-1] for f in files])
for k, v in sorted(used.items()): print(f'  {"OK " if k in ALLOWED else "NOT ALLOWED"} coagent_daemon::{k}  x{len(v)} {sorted(set(v))}')
print('names outside the eleven:', sorted(set(used) - ALLOWED), ' forbidden forms:', bad)
u2, b2 = scan(files[:1], '\nuse coagent_daemon::watch;\nlet x = coagent_daemon::watch::ANSWER_TIMEOUT;\n')
print('control (planted text): forbidden forms', b2, ' extra names', sorted(set(u2) - ALLOWED))
v = open(f'{H}/apps/desktop/src-tauri/src/views.rs').read().split('#[cfg(test)]')[0]
print('arithmetic lines naming shown/after in views.rs (code part):')
for n, l in enumerate(v.split('\n'), 1):
    if re.search(r'\b(shown|after)\b', l) and re.search(r'(\+|\*|-(?!>)|saturating|max|min|<|>)', l) and not l.strip().startswith('//'):
        print(f'  views.rs:{n}: {l.strip()}')
c = open(f'{H}/apps/desktop/src-tauri/src/commands.rs').read()
i = c.index('pub async fn cmd_activity('); j = c.index('\n}\n', i); body = c[i:j]
print('cmd_activity body names cursor.start:', 'cursor.start' in body, ' cursor.shown:', 'cursor.shown' in body, ' cursor fields used:', sorted(set(re.findall(r'cursor\.(\w+)', body))))
l1 = open(f'{B}/apps/desktop/src-tauri/src/lib.rs').read(); l2 = open(f'{H}/apps/desktop/src-tauri/src/lib.rs').read()
print('lib.rs equal:', l1 == l2, ' commands registered:', re.findall(r'commands::(cmd_\w+)', l2))
