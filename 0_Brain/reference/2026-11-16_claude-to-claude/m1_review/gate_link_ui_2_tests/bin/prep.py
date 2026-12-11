import sys
h='/private/tmp/ql2-179f738/h/apps/desktop/'
mu='/private/tmp/ql2-179f738/mu/'
LJ='ui/link.js'; IX='ui/index.html'; JB='src-tauri/tests/as_join_blob_not_logged.rs'; IP='src-tauri/tests/as_ipc_against_a_real_daemon.rs'; LR='src-tauri/src/link.rs'
SHOWN='  $("code-show").value = v.code;\n'
CE='<input type="text" id="code-entry" class="code" aria-labelledby="code-entry-head" autocomplete="off" spellcheck="false">'
FA='    if (linkExpired && linkLast !== "finishing") linkFailed();'
M=[
 ('R-3b',LJ,SHOWN,SHOWN+'  document.title = v.code;\n'),
 ('R-9b',IX,'<button type="button" id="code-link">Link</button>','<button type="button" id="code-link" disabled>Link</button>'),
 ('R-9c',IX,CE,CE[:-1]+' DISABLED>'),
 ('F-1',LJ,FA,'    if (false) linkFailed();'),
 ('F-2',LJ,FA,'    if (linkExpired) linkFailed();'),
 ('F-3',LJ,'    linkLast = "finishing";','    linkLast = "waiting";'),
 ('F-4',LJ,FA,'    if (linkLast !== "finishing") linkFailed();'),
 ('N-B',LJ,SHOWN,SHOWN+'  document.title = "x";\n'),
 ('T-1',LJ,SHOWN,SHOWN+'  say("code-result", `${v.code}`);\n'),
 ('S-1',IX,CE,CE[:-1]+' disabled/>'),
 ('D-1',LJ,'    due = true;','    due = due;'),
 ('M2',LJ,FA,'    if (linkExpired && linkLast === "waiting") linkFailed();'),
 ('R-11a',JB,'        if out.contains(s.as_str()) {','        if false && out.contains(s.as_str()) {'),
 ('R-11b',JB,'    output_clean("(iii)", &inv_out, &secret).unwrap();','    let _ = (&inv_out, &secret);'),
 ('R-11c',JB,'        if out.contains(s.as_str()) {','        if what != "(iii)" && out.contains(s.as_str()) {'),
 ('R-11d',JB,'    output_clean("(iii)", &inv_out, &secret).unwrap();','    output_clean("(iii)", "", &secret).unwrap();'),
 ('M3',JB,'        output_clean(what, &o, secrets).unwrap();','        let _ = output_clean(what, &o, secrets);'),
 ('R-10a',IP,'    same_words(&wc, &wd).expect("both screens show the same check words");','    let _ = (&wc, &wd);'),
 ('R-10b',IP,'    if a == b {','    if true || a == b {'),
 ('R-2b',LR,'        Ok(reply) => invite_view(&reply, &session_url),','        Ok(reply) => invite_view(&reply, &session_url).inspect(|v| println!("QAX2B {}", v.code)),'),
]
for name,f,a,b in M:
    s=open(h+f).read()
    n=s.count(a)
    print(name,f,'anchor count',n)
    if n!=1: continue
    open(mu+name+'.'+f.split('/')[-1],'w').write(s.replace(a,b,1))
