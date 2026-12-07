# Makes the AFTER-BLIND mutant edits in copies already extracted at H. One edit each (X7: two lines, as AFTER-BLIND's D-7 is written).
import sys
Q = "/private/tmp/qg-c8c078"
HK = "apps/desktop/src-tauri/windows/hooks.nsh"
DD = "crates/coagent-daemon/src/datadir.rs"
MN = "crates/coagent-daemon/src/main.rs"
BS = chr(92)

def edit(k, rel, ln, mode, old, new):
    p = f"{Q}/k{k}/{rel}"
    L = open(p, encoding="utf-8").read().split("\n")
    cur = L[ln - 1]
    ind = cur[: len(cur) - len(cur.lstrip())]
    if mode == "replace":
        assert cur.count(old) == 1, (k, cur, old)
        L[ln - 1] = cur.replace(old, new)
    elif mode == "after":
        assert old in cur, (k, cur, old)
        L.insert(ln, ind + new)
    elif mode == "before":
        assert old in cur, (k, cur, old)
        L.insert(ln - 1, ind + new)
    open(p, "w", encoding="utf-8").write("\n".join(L))
    print(k, rel, ln, mode)

edit("X1", DD, 1235, "replace", "unreadable.get_or_insert(p);", "")
edit("X3", MN, 344, "replace", "1", "0")
edit("X4", MN, 325, "replace", "rx.recv_timeout(datadir::REDIRECT_CHECK_BOUND)", "rx.recv()")
edit("X10", DD, 1154, "replace", "Ok((pc.len()..=dc.len())", "Ok((pc.len() + 1..=dc.len())")
edit("X6", HK, 194, "after", "!insertmacro CoAgentFolders", 'GetFullPathName $CoAgentData "$CoAgentHome"')
edit("X7", HK, 194, "after", "!insertmacro CoAgentFolders", "StrCpy $${CG} 0")
edit("X7", HK, 1, "before", "; CoAgent", "!define CG CoAgentGuard")
edit("X8", HK, 199, "after", 'RMDir "$CoAgentHome' + BS + 'plugin"', 'RMDir "/r" "$CoAgentHome' + BS + 'plugin"')
edit("X9", HK, 103, "replace", "not closed).", "not closed). " + BS)
