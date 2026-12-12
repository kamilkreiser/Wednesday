"""Step C: every file directly in Q and in Q/rd into exactly one class. Files made by this new seat are named NEW."""
import os,re,sys
Q='/private/tmp/qn2/'; S=open('/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md').read()
NEW=set(sys.argv[1:])
LIGHT={'dx.txt','names.txt','lanelogs.txt','binstat.txt','an_suite.txt','an_mut.txt','cmp_all.txt'}
NOTES={'xn_crates.diff','note1.txt','batch_t.out'}
DATE=re.compile(r'^\w{3} +\d+ \w{3} \d{4} \d\d:\d\d:\d\d \w+$|^\w{3} \w{3} +\d+ \d\d:\d\d:\d\d \w+ \d{4}$')
def want(f): return 11 if f=='suite.log' else 2 if f=='blind_build_n.log' else 5 if f.startswith('rd_') else 1
cnt={}; rows=[]
for f in sorted(x for x in os.listdir(Q) if os.path.isfile(Q+x)):
    d=''
    if f in NEW: c='NEW'
    elif f in('tp1.log','tp2.log'): c='TP'
    elif f.endswith('.log'):
        L=[l for l in open(Q+f,errors='replace').read().split('\n') if l]
        st=[(i,l) for i,l in enumerate(L) if re.match(r'^STEP .* exit \d+',l)]
        end=('ended 14:34:25' in S) if f=='blind_build_n.log' else ('(S) end 15:13:17' in S) if f=='suite.log' else bool(re.search(r'end \d\d:\d\d:\d\d, log '+re.escape(f)+';',S))
        ok=len(st)==want(f) and bool(DATE.match(L[-1])) and st[-1][0]<len(L)-1 and end
        c='WHOLE' if ok else 'CUT'; d=f'{len(st)} of {want(f)} STEP; '+' / '.join(re.sub(r' load.*','',l[5:]) for _,l in st)+f'; last line `{L[-1]}`; end in STATUS {end}'
    elif f in LIGHT: c='LIGHT OUTPUT'
    elif f=='mk.txt' or re.match(r'diff_\w+\.txt$',f): c='TREE PROOF'
    elif f=='list_n.txt': c='RUN DATA'
    elif f in NOTES: c='NOTES'
    else: c='NO KIND'
    cnt[c]=cnt.get(c,0)+1; rows.append((f,c,d))
for c in ('WHOLE','CUT','TP','LIGHT OUTPUT','TREE PROOF','RUN DATA','NOTES','NEW','NO KIND'):
    r=[x for x in rows if x[1]==c]
    if c in('WHOLE','CUT','NO KIND'):
        for f,_,d in r: print(f'| {f} | {c} | {d} |')
    elif r: print(f'| {", ".join(x[0] for x in r)} | {c} | |')
print('directly in Q:',cnt,'sum',sum(cnt.values()))
rd=sorted(os.listdir(Q+'rd')); r2={}
for f in rd:
    c='RUN DATA' if f.endswith('.hex') or f=='items.lab' or re.match(r'out_\w+\.tsv$',f) else 'scan control' if f=='scan_ctl.bin' else 'NO KIND'
    r2[c]=r2.get(c,0)+1
    if c=='NO KIND': print('NO KIND in rd',f)
print('in Q/rd:',r2,'of them hex',sum(f.endswith('.hex') for f in rd),'out_',sum(f.startswith('out_') for f in rd))
# control: a cut copy of a log is not WHOLE
L=open(Q+'suite.log',errors='replace').read().split('\n')[:-400]; st=[l for l in L if re.match(r'^STEP .* exit \d+',l)]; print('control: suite.log without its last 400 lines holds',len(st),'STEP lines of 11: CUT',len(st)!=11)
