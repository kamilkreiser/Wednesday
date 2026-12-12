import re,subprocess,os
L='/private/tmp/rn2-fd22d1/logs/'; repo=os.environ['repo']
def gg(s,*p): return subprocess.run(['git','-C',repo,'show',f'{s}:{p[0]}'],capture_output=True,text=True).stdout
T=os.environ['T'];N=os.environ['N']
t=open(L+'p1_rn_removed_keys_T.log').read()
names=re.findall(r'#\[test\]\nfn (\w+)',gg(T,'crates/coagent-roster/tests/rn_removed_keys.rs'))
for f in ['p1_rn_removed_keys_T.log','p2_x9_rn_removed_keys.log']:
    t=open(L+f).read(); got=re.findall(r'^test (\w+) \.\.\.',t,re.M)
    print(f,'names',len(got),'== commit',sorted(got)==sorted(names),'RN-H lines',len(re.findall(r'RN-H',t)))
    print('\n'.join(re.findall(r'^.*(?:came back|test result|Finished|Running).*$',t,re.M)))
t=open(L+'c_suite_N.log').read()
got=re.findall(r'^test (\S+)(?: - .*)? \.\.\. (\w+)',t,re.M); print('c tests',len(got),'rn_h present',any('rn_h_one' in g[0] for g in got))
l=open(L+'b_list_N.txt').read(); ln=sorted(re.findall(r'^(.*): test$',l,re.M)); print('lane list',len(ln))
e=open(os.environ['R']+'/gate_roster_notes_tests/list_h.txt').read(); eh=sorted(re.findall(r'^(.*): test$',e,re.M)); print('list_h',len(eh),'N-H',set(ln)-set(eh),'H-N',set(eh)-set(ln))
t=open(L+'d_red_whole_N.log').read(); print('d',len(re.findall(r'\bRED\b  |\bRED  ',t)),re.findall(r'^(?:rows|equivalence rows|GREEN|ROSTER RED).*$',t,re.M),'NOT-RED',t.count('NOT-RED'))
print(t[-900:]); print(t[:900])
print(open(L+'b_fmt_clippy_list_N.log').read()[-250:])
