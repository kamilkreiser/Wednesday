# python3 -I mutants.py <n> [x]  -> makes Q/m<n> (or Q/m<n>x with the harness file) from H plus the edit
import subprocess, sys, os, shutil
Q = '/private/tmp/qa-sv-4d3cea'; H = '255e622c90cc886876d01ad4b195184914ad8aa3'
S = 'apps/desktop/src-tauri/src/service/'
E = {
 1: (S + 'daemon.rs', '        "--gate-dir".into(),\n        l.coagent.clone().into(),\n        "--gate-dir".into(),\n        l.bin.clone().into(),\n', '        "--gate-dir".into(),\n        l.coagent.clone().into(),\n'),
 2: (S + 'daemon.rs', '        "--idle-exit-secs".into(),\n        "never".into(),\n    ]);', '        "--idle-exit-secs".into(),\n        "600".into(),\n    ]);'),
 3: (S + 'mod.rs', '                if rec.as_ref().map(|r| r.pid) == Some(s.pid) {\n                    let r = rec.unwrap_or_else(|| unreachable!());',
     '                if true {\n                    let r = rec.unwrap_or(DaemonRecord { v: 1, pid: s.pid, args: vec![], relay_url: None, relay_pin: None, started_ms: 0 });'),
 4: (S + 'mod.rs', '        let stopped = match self.inner.client.ask(&Request::Shutdown) {', '        let _ = self.inner.client.ask(&Request::Shutdown);\n        let stopped = match self.inner.client.ask(&Request::Shutdown) {'),
 5: (S + 'session.rs', '    };\n    if mac {\n        if skip_seal {', '    };\n    let _ = ask.ask(&Request::End);\n    if mac {\n        if skip_seal {'),
 6: (S + 'mod.rs', '                // 9g.\n                self.stop_relay(st);\n', '                // 9g.\n'),
 7: (S + 'mod.rs', '        if st.restarts.len() >= max {', '        if false && st.restarts.len() >= max {'),
 8: (S + 'relay.rs', '            if is_ours(&a, l) {', '            if is_ours(&a, l) || true {'),
 10: (S + 'login.rs', '\t<key>ProcessType</key>', '\t<key>KeepAlive</key>\n\t<true/>\n\t<key>ProcessType</key>'),
}
n = int(sys.argv[1]); x = len(sys.argv) > 2
d = f'{Q}/m{n}' + ('x' if x else '')
os.mkdir(d)
subprocess.run(f'git -C {Q}/gho archive {H} | tar -x -C {d}', shell=True, check=True)
f = f'{d}/' + (E[n][0] if n != 11 else S + 'mod.rs')
t = open(f).read()
if n == 11:
    a = t.index('                self.inner.quitting.store(false, Ordering::SeqCst);\n                self.log("Quit refused')
    b = t.index('return QuitOutcome::Refused(if s.live { QUIT_LIVE } else { QUIT_WAITING });', a)
    b = t.index('\n', b) + 1
    old = t[a:b]; new = '                let _ = session::end_sequence(&self.inner.client, self.inner.cfg.mac, false);\n'
else:
    old, new = E[n][1], E[n][2]
    if n == 10:
        old = old.replace('\t', '\\t') if old not in t else old
        new = new.replace('\t', '\\t').replace('\n', '\n') if '\\t<key>ProcessType' in t else new
assert t.count(old) == 1, (n, t.count(old))
t = t.replace(old, new); open(f, 'w').write(t)
if x: shutil.copy(f'{Q}/w/qa_sv_run.rs', f'{d}/apps/desktop/src-tauri/tests/qa_sv_run.rs')
print('made', d, 'edit in', f[len(d)+1:])
