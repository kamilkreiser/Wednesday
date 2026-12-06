# python3 -I mutants.py <n> [x]  -> makes Q/m<n> (or Q/m<n>x with the harness file) from H plus the edit
import subprocess, sys, os, shutil
Q = '/private/tmp/qa-s3-95859e'; H = '8f2ead02c979ae54cb857a6789447be62bfbfbad'
S = 'apps/desktop/src-tauri/src/service/'
E = {
 1: (S + 'daemon.rs', '        "--gate-dir".into(),\n        l.coagent.clone().into(),\n        "--gate-dir".into(),\n        l.bin.clone().into(),\n', '        "--gate-dir".into(),\n        l.coagent.clone().into(),\n'),
 2: (S + 'daemon.rs', '        "--idle-exit-secs".into(),\n        "never".into(),\n    ]);', '        "--idle-exit-secs".into(),\n        "600".into(),\n    ]);'),
 3: (S + 'mod.rs', '                if rec.as_ref().map(|r| r.pid) == Some(s.pid) {\n                    let r = rec.unwrap_or_else(|| unreachable!());',
     '                if true {\n                    let r = rec.unwrap_or(DaemonRecord { v: 1, pid: s.pid, args: vec![], relay_url: None, relay_pin: None, started_ms: 0 });'),
 4: (S + 'mod.rs', '        let stopped = match self.send_shutdown(pid) {', '        let _ = self.inner.client.ask(&Request::Shutdown);\n        let stopped = match self.send_shutdown(pid) {'),
 12: (S + 'mod.rs', "    fn adoptable(&self, s: &Status, rec: Option<&DaemonRecord>) -> Result<(), &'static str> {\n", "    fn adoptable(&self, s: &Status, rec: Option<&DaemonRecord>) -> Result<(), &'static str> {\n        if true {\n            return Ok(());\n        }\n"),
 13: (S + 'state.rs', 'super::record::open_log(&service_dir.join(APP_LOG))', 'std::fs::OpenOptions::new().create(true).append(true).open(service_dir.join(APP_LOG))'),
 5: (S + 'session.rs', '    };\n    if mac {\n        if skip_seal {', '    };\n    let _ = ask.ask(&Request::End);\n    if mac {\n        if skip_seal {'),
 6: (S + 'mod.rs', '                // 9g.\n                self.stop_relay(st);\n', '                // 9g.\n'),
 7: (S + 'mod.rs', '        if st.restarts.len() >= max {', '        if false && st.restarts.len() >= max {'),
 8: (S + 'relay.rs', '            if is_ours(&a, l) {', '            if is_ours(&a, l) || true {'),
 '4b': (S + 'mod.rs', '                self.stop_relay(st);\n                let _ = self.stop_ours(st);\n                self.set_line(Line::CouldNotStart);', '                self.stop_relay(st);\n                let _ = self.inner.client.ask(&Request::Shutdown);\n                let _ = self.stop_ours(st);\n                self.set_line(Line::CouldNotStart);'),
 '4c': (S + 'mod.rs', '                let _ = self.send_shutdown(s.pid);\n', '                let _ = self.inner.client.ask(&Request::Shutdown);\n                let _ = self.send_shutdown(s.pid);\n'),
 10: (S + 'login.rs', '\t<key>ProcessType</key>', '\t<key>KeepAlive</key>\n\t<true/>\n\t<key>ProcessType</key>'),
}
n = sys.argv[1]; n = int(n) if n.isdigit() else n; x = len(sys.argv) > 2
E14 = [('        // ADDENDUM-3 point 4: a failed filing\'s mark belongs to the session it failed in.\n        st.seal_failed = None;\n', '        // ADDENDUM-3 point 4: a failed filing\'s mark belongs to the session it failed in.\n'), ('.map(|(t, k)| t.elapsed() < SEAL_RETRY && k != 0 && k == session)', '.map(|(t, _k)| t.elapsed() < SEAL_RETRY)')]
d = f'{Q}/m{n}' + ('x' if x else '')
os.mkdir(d)
subprocess.run(f'git -C {Q}/gho archive {H} | tar -x -C {d}', shell=True, check=True)
f = f'{d}/' + (E[n][0] if n not in (11, 14) else S + 'mod.rs')
t = open(f).read()
if n == 14:
    for o, w in E14:
        assert t.count(o) == 1, (n, o)
        t = t.replace(o, w)
    old = new = ''
elif n == 11:
    a = t.index('                self.inner.quitting.store(false, Ordering::SeqCst);\n                self.log("Quit refused')
    b = t.index('return QuitOutcome::Refused(if s.live { QUIT_LIVE } else { QUIT_WAITING });', a)
    b = t.index('\n', b) + 1
    old = t[a:b]; new = '                let _ = session::end_sequence(&self.inner.client, self.inner.cfg.mac, false);\n'
else:
    old, new = E[n][1], E[n][2]
    if n == 10:
        old = old.replace('\t', '\\t') if old not in t else old
        new = new.replace('\t', '\\t').replace('\n', '\n') if '\\t<key>ProcessType' in t else new
if n != 14:
    assert t.count(old) == 1, (n, t.count(old))
    t = t.replace(old, new)
open(f, 'w').write(t)
if x: shutil.copy(f'{Q}/w/qa_sv_run.rs', f'{d}/apps/desktop/src-tauri/tests/qa_sv_run.rs')
print('made', d, 'edit in', f[len(d)+1:])
