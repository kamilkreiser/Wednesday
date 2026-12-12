# zz_qa_end.rs: the helpers of tests/sv_end_restart.rs as they are, the front changed to leave a stranger at the name, one test that prints
Q='/private/tmp/qapn-6c2db79/'; T='apps/desktop/src-tauri/tests/'
s=open(Q+'h/'+T+'sv_end_restart.rs',encoding='utf8').read()
i=s.index('mod sv_support;'); j=s.index('#[test]\nfn sv_end_restart_over_an_adoptable_program')
h=s[i:j]
def sub(a,b):
    global h
    assert h.count(a)==1,a
    h=h.replace(a,b)
sub('fn front_until_end(r: &Run, pid: u32, gone: bool)','fn front_until_end(r: &Run, pid: u32, gone: bool, other: PathBuf)')
sub('std::fs::rename(&sock, sock.with_file_name("gone.sock")).unwrap();','std::fs::rename(&sock, sock.with_file_name("gone.sock")).unwrap();\n                std::fs::rename(&other, &sock).unwrap();')
sub('use coagent_app::service::record::{self, DaemonRecord};\n','')
out='''//! The check's own probe: End's restart when, after End's request, a program that is not the app's
//! answers at the name. It prints what the service says; it judges nothing.
#![allow(dead_code, unused_imports)]
'''+h+'''#[test]
fn zz_qa_end() {
    let bin = bin_or_say("zz_qa_end").expect("the programs");
    let r = Run::new(&bin, "qe");
    let (s, d) = waiting_reload(&r, "q");
    move_owner_off(&r, &s, "q");
    let (mut c, other) = stranger(&r);
    let h = front_until_end(&r, d, true, other);
    let ended = s.session_end();
    h.join().unwrap();
    println!("QA ended ok: {}", ended.is_ok());
    println!("QA line after End: {:?}", s.line());
    println!("QA the stranger answers at the name: {}", pid_of(&r) == Some(c.id()));
    println!("QA a program of the app's is held: {}; foreign: {}", s.daemon_pid().is_some(), s.foreign());
    println!("QA quit: {:?}", s.quit());
    kill(c.id(), "TERM");
    let _ = c.wait();
}
'''
import sys
open(Q+'s/zz_qa_end.rs','w',encoding='utf8').write(out)
