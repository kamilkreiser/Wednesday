# Each mutant: (tree, file under apps/desktop, anchor, replacement). Anchor must occur exactly once.
S='src-tauri/src/'
M={
'x1':(S+'link.rs','    start()?;\n    let req = Request::JoinCode { code, relay_url };','    start()?;\n    eprintln!("QAX1 {}", code.as_str());\n    let req = Request::JoinCode { code, relay_url };'),
'x2a':(S+'link.rs','    Ok(InviteView {\n        code: code.to_string(),','    println!("QAX2A {code}");\n    Ok(InviteView {\n        code: code.to_string(),'),
'x2b':(S+'link.rs','        Ok(reply) => invite_view(&reply, &session_url),','        Ok(reply) => invite_view(&reply, &session_url).inspect(|v| println!("QAX2B {}", v.code)),'),
'x3a':('ui/link.js','  $("code-show").value = v.code;\n','  $("code-show").value = v.code;\n  localStorage.setItem("lk", v.code);\n'),
'x3b':('ui/link.js','  $("code-show").value = v.code;\n','  $("code-show").value = v.code;\n  document.title = v.code;\n'),
'x4':(S+'client.rs','"JoinCode {{ code: <{} bytes, not shown>, relay_url: {relay_url} }}",\n                code.len()','"JoinCode {{ code: {}, relay_url: {relay_url} }}",\n                code.as_str()'),
'x5':(S+'client.rs','Request::JoinCode { code, relay_url } => code.len() + relay_url.len(),','Request::JoinCode { code, .. } => code.len(),'),
'x6':('ui/link.js','  if (s.connected) {\n','  if (s.connected || s.session_live) {\n'),
'x7':('ui/link.js','  if (s.session_live) {\n','  if (false && s.session_live) {\n'),
'x8a':('ui/link.js','  const run = linkRun;\n  $("code-start").hidden = true;\n','  const run = linkRun;\n'),
'x8b':('ui/link.js','  $("code-link").hidden = true;\n',''),
'x9a':('ui/index.html','id="code-entry" class="code" aria-labelledby="code-entry-head" autocomplete="off" spellcheck="false">','id="code-entry" class="code" aria-labelledby="code-entry-head" autocomplete="off" spellcheck="false" disabled>'),
'x9b':('ui/index.html','<button type="button" id="code-link">Link</button>','<button type="button" id="code-link" disabled>Link</button>'),
'x10':('ui/app.js','    say("program", "CoAgent\'s program is running (placeholder)");','    say("program", s && s.connected ? "Linked" : "CoAgent\'s program is running (placeholder)");'),
}
import sys, json
if __name__=='__main__':
    Q='/private/tmp/qlk-113217d'
    for n in sys.argv[1:]:
        f,a,r=M[n]; p=f'{Q}/{n}/apps/desktop/{f}'; s=open(p).read(); c=s.count(a)
        print(n,f,'anchor count',c)
        if c!=1: sys.exit(f'{n}: anchor count {c}')
        open(p,'w').write(s.replace(a,r))
