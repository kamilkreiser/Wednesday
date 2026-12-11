import sys, shutil, subprocess, os
Q='/private/tmp/qkt-75805f2'
A='crates/coagent-policy/src/action.rs'; K='crates/coagent-policy/src/known.rs'; W='crates/coagent-policy/src/path/winrules.rs'
SVC='                    (Kind::Service, vec![target, raw_target])'
M={
 1:(A,'let (kind, mut t) = unknown_shell(c, cwd_path, env, norm);',
    'if name == format!("{OWN_TOOL_PREFIX}inbox_read") || name == format!("{OWN_TOOL_PREFIX}wait") { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-1 */\n                    let (kind, mut t) = unknown_shell(c, cwd_path, env, norm);'),
 2:(A,SVC,'                    if name.starts_with(OWN_TOOL_PREFIX) && (name.ends_with("inbox_read") || name.ends_with("wait")) { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-2 */\n'+SVC),
 3:(A,SVC,'                    if name.eq_ignore_ascii_case(&format!("{OWN_TOOL_PREFIX}inbox_read")) || name.eq_ignore_ascii_case(&format!("{OWN_TOOL_PREFIX}wait")) { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-3 */\n'+SVC),
 4:(A,'                            arm_strict = Some(Strict::OwnPeerRead);',
    '                            if name == format!("{OWN_TOOL_PREFIX}wait") { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-4 */'),
 5:(K,'Strict::OwnPeerRead => None,','Strict::OwnPeerRead => Some(Reason::UnknownTool), /* QKT X-5 */'),
 6:(A,SVC,'                    if name.starts_with(OWN_TOOL_PREFIX) && name != format!("{OWN_TOOL_PREFIX}share") && name != format!("{OWN_TOOL_PREFIX}send") { arm_strict = Some(Strict::OwnPeerRead); } /* QKT X-6 */\n'+SVC),
 7:(A,'        .any(|p| crate::glob::component_match(p.glob, &last, true))','        .any(|p| crate::glob::component_match(p.glob, &last, false)) /* QKT X-7 */'),
 8:(A,'        .any(|p| crate::glob::component_match(p.glob, &last, true))','        .any(|_p| true) /* QKT X-8 */'),
 9:(W,'    "CLOCK$",','    "CL0CK$", /* QKT X-9 */'),
}
for n,(f,old,new) in M.items():
    src=os.path.join(Q,'h',f); txt=open(src,encoding='utf-8').read()
    assert txt.count(old)==1, (n, txt.count(old))
    dst=os.path.join(Q,'x%d'%n)
    assert not os.path.exists(dst)
    shutil.copytree(os.path.join(Q,'h'), dst, symlinks=True)
    open(os.path.join(dst,f),'w',encoding='utf-8').write(txt.replace(old,new))
    print('X-%d made (%s)'%(n,f))
