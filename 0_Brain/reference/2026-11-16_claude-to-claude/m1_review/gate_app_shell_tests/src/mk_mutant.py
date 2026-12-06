#!/usr/bin/env python3
"""Make mutant copy Q/m<n> from git archive H and apply its closed edit (each old text must occur once)."""
import os, subprocess, sys
Q = "/private/tmp/qa-as-b4011c"
H = "96375ada9df88c610ddf0d2c938b597bafc5784e"
n = sys.argv[1]
A = "apps/desktop/"
M4_OLD = """            match coagent_ipc::recv_json_line::<Value>(
                &mut s,
                coagent_daemon::ipc::MAX_RESPONSE_LINE,
            )
            .await
            {
                Ok(Some(v)) => Ok(v),
                _ => Err(ClientError::Unreadable),
            }
"""
M4_NEW = """            let r = match coagent_ipc::recv_json_line::<Value>(&mut s, coagent_daemon::ipc::MAX_RESPONSE_LINE).await { Ok(Some(v)) => Ok(v), _ => Err(ClientError::Unreadable) }; std::mem::forget(s); r
"""
EDITS = {
    "1": [(A + "src-tauri/src/client.rs", '            Request::End => ("end", None),', '            Request::End => ("send", None),')],
    "2": [(A + "ui/app.js", "    el.textContent = text;", "    el.innerHTML = text;")],
    "3": [(A + "src-tauri/tauri.conf.json", '"frontendDist": "../ui"', '"frontendDist": "../ui", "devUrl": "http://localhost:1420"')],
    "4": [(A + "src-tauri/src/client.rs", M4_OLD, M4_NEW)],
    "5": [(A + "src-tauri/src/commands.rs", None,
           "#[tauri::command] pub async fn cmd_raw(client: State<'_, Client>, cmd: String) -> Result<String, String> { let _ = (client, cmd); Ok(String::new()) }\n"),
          (A + "src-tauri/src/lib.rs", "            commands::cmd_verify_confirm,\n", "            commands::cmd_verify_confirm,\n            commands::cmd_raw,\n")],
    "6": [(A + "src-tauri/src/views.rs", ".map(|ls| ls.iter().map(coagent_daemon::watch::render).collect())",
           ".map(|ls| ls.iter().map(|l| l.to_string()).collect())")],
    "7": [(A + "ui/index.html", 'spellcheck="false" disabled>', 'spellcheck="false">')],
    "8": [(A + "ui/app.js", None, 'for (const el of document.querySelectorAll("[disabled]")) el.disabled = !1;\n')],
}
d = "%s/m%s" % (Q, n)
os.makedirs(d)
a = subprocess.run(["git", "-C", Q + "/gho", "archive", H], capture_output=True, check=True).stdout
subprocess.run(["tar", "-x", "-C", d], input=a, check=True)
for path, old, new in EDITS[n]:
    p = os.path.join(d, path)
    s = open(p, encoding="utf-8").read()
    if old is None:
        s2 = s + new  # append (both files end with a newline)
        assert s.endswith("\n")
    else:
        assert s.count(old) == 1, (path, s.count(old))
        s2 = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s2)
r = subprocess.run(["diff", "-r", Q + "/h", d], capture_output=True, text=True)
open("%s/logs/M%s_diff.txt" % (Q, n), "w").write(r.stdout)
print(r.stdout)
