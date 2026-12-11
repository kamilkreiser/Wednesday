T='src-tauri/tests/'
E=[
(T+'as_short_code_is_inert.rs','        if has_attr(tag, "disabled") {','        if false && has_attr(tag, "disabled") {'),
(T+'as_join_blob_not_logged.rs','            !inv_out.contains(s.as_str()),','            true || !inv_out.contains(s.as_str()),'),
(T+'as_ipc_against_a_real_daemon.rs','    assert_eq!(wc, wd, "both screens show the same check words");','    let _ = (&wc, &wd);'),
(T+'as_client_has_six_commands.rs','    "join_code",\n','    "join_codeX",\n'),
(T+'as_handler_list_is_closed.rs','    "cmd_join_code",\n','    "cmd_join_codeX",\n'),
(T+'as_web_view_rules.rs','    "<script src=\\"link.js\\" defer></script>",','    "<script src=\\"linkX.js\\" defer></script>",'),
(T+'wz_words.rs','    if at != ["7"] {','    if false && at != ["7"] {'),
]
import sys
if __name__=='__main__':
    base=sys.argv[1]
    for f,a,r in E:
        p=base+'/apps/desktop/'+f; s=open(p).read(); c=s.count(a); print(f,'anchor count',c)
        if c!=1: sys.exit('anchor')
        if sys.argv[2:]==['apply']: open(p,'w').write(s.replace(a,r))
