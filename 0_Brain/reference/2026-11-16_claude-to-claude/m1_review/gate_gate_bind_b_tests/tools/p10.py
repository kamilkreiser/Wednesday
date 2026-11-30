# P10 pointer counts and the never/every/only/always count (QA-GATE-BIND-B bd53c1)
import os, re, subprocess
G = os.environ['QB'] + '/gho'; H = '55f64a1'; B = '945087d'
def show(c, p): return subprocess.run(['git','-C',G,'show','%s:%s'%(c,p)],capture_output=True,check=True).stdout.decode()
dm = show(H, 'docs/DAEMON.md').split('\n'); bl = show(H, 'BACKLOG.md').split('\n'); gr = show(H, 'crates/coagent-daemon/src/gate.rs'); ipc = show(H, 'crates/coagent-daemon/src/ipc.rs')
s8 = [i for i, l in enumerate(dm) if l.startswith('## 8.')][0]; s9 = ([i for i, l in enumerate(dm) if l.startswith('## ') and i > s8] + [len(dm)])[0]
sec8 = dm[s8:s9]
print('DAEMON.md §8 = lines %d-%d' % (s8+1, s9))
def cnt(lines, needle, skip=None):
    return sum(l.count(needle) for i, l in enumerate(lines) if i != skip)
print('S-1 line 799 length:', len(dm[798]), repr(dm[798][:60]))
print('S-1 "below": "requested by peer key" in §8 after line 799:', cnt(dm[799:s9], 'requested by peer key'), '; "requester" after 799 in §8:', cnt(dm[799:s9], 'requester'))
print('S-3/S-22 quote prefix "; requested by peer key " in gate.rs:', gr.count('; requested by peer key '))
print('S-5/S-22 quote prefix "; peer text in this session from: " in gate.rs:', gr.count('; peer text in this session from: '))
print('S-6 term \'"no decision"\' in DAEMON.md:', sum(l.count('"no decision"') for l in dm))
cl = open('/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/1_Project_Definition/CLARIFICATIONS.md').read().split('\n')
print('S-6/S-12 heading "## C-33" in CLARIFICATIONS:', sum(1 for l in cl if l.startswith('## C-33 ')), '; "## C-34":', sum(1 for l in cl if l.startswith('## C-34 ')))
t = 'Gate mode gates every Claude Code session that loads the plugin (no session binding)'
q = [i for i, l in enumerate(bl) if t in l]
print('S-12 quoted entry title in BACKLOG at lines', [i+1 for i in q], '; outside the quoting line 1958:', cnt(bl, t, skip=1957), '; that line:', bl[q[0]][:12] if q else None)
print('S-13 "Decisions" headings in §8:', [l for l in sec8 if l.startswith('#') and 'Decisions' in l])
ia = ipc[ipc.index('"inbox_read" => {'):ipc.index('"verify_start"')]
print('S-16/S-17 "this command takes no arguments": ipc.rs whole', ipc.count('"this command takes no arguments"'), '; the inbox_read arm', ia.count('"this command takes no arguments"'))
print('S-20 "requested by peer key" in gate.rs:', gr.count('requested by peer key'))
print('S-25/S-26 "STATUS Item 0" in the head tree:', subprocess.run(['git','-C',G,'grep','-c','-F','STATUS Item 0',H],capture_output=True).stdout.decode().strip() or 0)
print('S-15 base BACKLOG line 729:', repr(show(B, 'BACKLOG.md').split('\n')[728][:80]))
print('S-9 bound set at head src (bound_sessions|bound_set|linked_session|binding):', subprocess.run(['git','-C',G,'grep','-n','-i','-E','bound_sessions|bound_set|linked_session|session_binding',H,'--','crates/coagent-daemon/src'],capture_output=True).stdout.decode() or 'none (rc 1)')
# control for pointers
print('CONTROL quote with one byte changed ("; requested bx peer key ") in gate.rs:', gr.count('; requested bx peer key '), '; title with one byte changed in BACKLOG:', cnt(bl, t.replace('Gate mode', 'Gate modf')))
# never/every/only/always in added lines
d = subprocess.run(['git','-C',G,'diff','-U0',B,H],capture_output=True).stdout.decode().split('\n')
cur = None; n = 0
for l in d:
    if l.startswith('+++ '): cur = l[6:]
    elif l.startswith('+') and not l.startswith('+++'):
        for m in re.finditer(r'\b(never|every|only|always)\b', l, re.I):
            n += 1; print('  WORD', cur, m.group(1), '|', l[1:].strip()[:150])
print('never/every/only/always in added lines:', n)
