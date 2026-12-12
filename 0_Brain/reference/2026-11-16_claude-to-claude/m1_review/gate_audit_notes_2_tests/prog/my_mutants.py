# the three mutants of my blind list: (name, file, old, new). Anchors counted in N by git show.
MY = {
 'y1': ('crates/coagent-audit/src/redact.rs',
        "                while i < parts.len() && parts[i].1 <= at {\n",
        "                if i < parts.len() && parts[i].1 <= at {\n"),
 'y2': ('crates/coagent-audit/src/redact.rs',
        "                    .any(|o| o.as_bytes() == &lower[s..e])\n",
        "                    .any(|o| lower[s..e].starts_with(o.as_bytes()))\n"),
 'y3': ('crates/coagent-audit/src/redact.rs',
        "            if (c != b'=' && c != b':') || p < masked_to {\n",
        "            if (c != b'=' && c != b':') || p < masked_to || (c == b'=' && p < slash_to) {\n"),
}
if __name__=='__main__':
    import subprocess
    repo='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
    N='77bac8fe342578f5c97a4aa2c2ad16d639d9a031'; X='7cacbcfd41d53a6f151aad16a73a9f774667f0a1'
    d=subprocess.run(['git','-C',repo,'diff','-U0',X,N,'--','crates/coagent-audit/src'],capture_output=True,check=True).stdout.decode()
    added=[l[1:] for l in d.split('\n') if l.startswith('+') and not l.startswith('+++')]
    for k,(f,o,n) in MY.items():
        s=subprocess.run(['git','-C',repo,'show',N+':'+f],capture_output=True,check=True).stdout.decode()
        print(k,'old',s.count(o),'new',s.count(n),'old line is an added line of X..N:',o.rstrip('\n') in added)
