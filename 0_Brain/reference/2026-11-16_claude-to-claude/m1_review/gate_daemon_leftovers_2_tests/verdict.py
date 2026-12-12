import subprocess,re,os
Q='/private/tmp/qdl2-58ef160'; P='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent'; R=P+'/2_Project_Files'
REV='/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review'
H='58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3'; X='78e12ef57da6061af95b11f9e4f0ac4b457415ab'
S=open(P+'/5_Project_History/STATUS_QA_DAEMON_LEFTOVERS_2.md').read()
dash=open(REV+'/gate_DAEMON_LEFTOVERS_verdict.md','rb').readline().split(b' ')[3]; assert dash==b'\xe2\x80\x94',dash
line1='VERDICT: NO GO '+dash.decode()+' head '+H
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout.decode()
def esc(t): return t.replace('|','\\|')
# runs
rows=[]
for l in open(Q+'/work/runs.tsv'):
    f=l.rstrip('\n').split('|')
    if len(f)<8: continue
    v='VOID (my overlap)' if '13:15:31'<=f[2]<='13:17:10' else ''
    rows.append('| %s | %s | %s | %s | %s | %s | %s / %s | %s |'%(f[0],f[1],f[2],f[3],f[4],f[5],f[6],f[7],v))
runs='\n'.join(['| run | kind | start | end | s | wrapper exit | load reads | |','|---|---|---|---|---|---|---|---|']+rows)
a=S.index('## BLIND LIST'); b=S.index('## (D) Scope'); blind=S[a:b].replace('## BLIND LIST','### The list as written in STATUS').replace('## Section 2 readings done','### Comparison lists: section 2 readings done').strip()
ff=S[S.index('| n | tree | start |'):]; ff=ff[:ff.index('\n\n')]
# verbatim words
def added(*paths): return [l[1:] for l in git('diff','-U0',X,H,'--',*paths).splitlines() if l.startswith('+') and not l.startswith('+++')]
bl='\n'.join(added('BACKLOG.md')); ent=['- [ ] '+e.strip() for e in bl.split('- [ ] ')[1:]]; assert len(ent)==8
bg=[('figures (3 of 20, 1 of 20, 1 of 5, p = 0.30) are the first verdict\'s; my series 0 of 10 and 0 of 10 does not contradict "flaky at both trees"','true'),
('rests on the first verdict\'s X-2, X-3, X-10 (not re-run here). "None is plantable or measurable as a test today" is wider than any test of it: what is shown is that the first check found none','wider: Minor, the coordinator\'s words'),
('(1) my item1 zombie rows; (2) relay_child.rs:488-489 against :437-439; (3) session.rs:125 reads ended == true only, and the app test compares the whole answer at :62-65','true'),
('the first verdict\'s probe (its finding 7); not re-run','true on that record'),
('the first verdict\'s (P) in both roles; "reads only waiting": views.rs:58 at H','true'),
('my (M): each red on the named line under its mutant; no row names them (row count by program)','true'),
('"a mutant that gives the on_tick call alone the 3 s retry survives it": my Y-1. "which no test plants today": true. "no input found to plant a failed start on port 0": true of the round\'s search, overtaken by my probe, which is such an input','true when written; must be replaced (Note)'),
('my (A): the test was run now and is red at :226','true; its last clause ("was not run") is overtaken')]
words=['| # | sentence, verbatim | evidence | judgement |','|---|---|---|---|']
W=[('engine.rs:3083-3084','Design 06\'s text is logged once per change (the flag clears on a successful attach and at a Down of another cause); the reconnect rule itself is unchanged.','engine.rs:3061 and :3087; item9 at H 2 lines / 2 texts','true'),
('DAEMON.md 1','`dl1` also holds a relay that had already exited while its guard was stopped (a zombie of that guard): its pid is still signalled before the guard is killed, and the stop line ends "; its relay was stopped by pid".','relay_child.rs:433-446; item1 zombie rows. `dl1` sees the suffix (the decision), not the moment of the signal: Y-2 survives','true of the code; Note: `dl1` does not hold the order of the signal'),
('DAEMON.md 2a','While the tries run the daemon answers no request (the restore comes before it answers).','item7: IPC ready after 2.65 s and 3.17 s','true'),
('DAEMON.md 2b','`dl7`: the port held until 3.75 s after the first failed try → a new port and the line; a relay child that exits in a session while another listener holds its port → one try, a new port and the line, and each `status` meanwhile answered within 2 s.','(T1); x8 at H 0.036 s. "one try" is the code (engine.rs:3502, :1095); the test counts no tries, so any retry shorter than about 2 s passes it','true; Note on "one try"'),
('DAEMON.md 3','A Down of another cause in between (the host down, the guest\'s attempts refused) ends a change: a second change after it logs the line and design 06\'s text once more (`dl9`: two changes, two lines and two texts).','engine.rs:3085-3100; item9','true')]
for n,s,e,j in W: words.append('| %s | %s | %s | %s |'%(n,esc(s),esc(e),esc(j)))
for i,(e,(ev,j)) in enumerate(zip(ent,bg)):
    t=re.sub(r'\s*\n\s*- ',' / ',e); words.append('| BACKLOG (%s) | %s | %s | %s |'%('abcdefgh'[i],esc(t),esc(ev),esc(j)))
docs=[]
for f in ['dl_saved_port','dl_orphan','dl_cert_line']:
    cur=[]
    for l in added('crates/coagent-daemon/tests/%s.rs'%f):
        if l.startswith('///'): cur.append(l[3:].strip())
        elif cur:
            if not l.startswith('#['): docs.append((f,l.split('(')[0].replace('fn ',''),' '.join(cur))); cur=[]
J={'dl7_a_relay_child_restart_on_a_busy_port_tries_once_and_status_stays_answered':('Y-3 and X-8 red at :134; H green','true of on_relay_exited; the quoted rule also names on_tick, which this test does not reach (the NO GO reason)'),
'dl7_a_saved_port_busy_past_3_s_after_the_first_failure_gives_a_new_port':('X-7 red at :205. "A window wider than 3.75 s would take the saved port back" needs a try to start between the release and the window\'s end','the last sentence is wider (a window of 3.8 s may not): Minor, the coordinator\'s words'),
'dl1_stuck_guard_with_an_exited_relay_signals_it_before_the_guard_is_killed':('X-1 red 3 of 3 at :198; Y-2 green','holds the decision, not the signal: Major M-1'),
'dl9_a_second_change_after_refused_attempts_is_logged_again':('X-9 red at :119','true')}
for f,n,t in docs:
    e,j=J.get(n,('read against the code at H','true')); words.append('| %s.rs, %s | %s | %s | %s |'%(f,esc(n.split(':')[0]),esc(t),e,j))
T=open(Q+'/work/verdict_body.md').read()
for k,v in dict(LINE1=line1,RUNS=runs,BLIND=blind,FF=ff,WORDS='\n'.join(words)).items():
    assert T.count('@@'+k+'@@')==1,k; T=T.replace('@@'+k+'@@',v)
assert '@@' not in T
open(REV+'/gate_DAEMON_LEFTOVERS_2_verdict.md','w').write(T); print(line1); print(len(T.splitlines()),len(docs),[d[1] for d in docs]); print(runs[:6000])
