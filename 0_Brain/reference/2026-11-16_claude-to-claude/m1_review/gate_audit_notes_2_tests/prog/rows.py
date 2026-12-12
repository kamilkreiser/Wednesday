import sys,re,subprocess
repo='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'
for sha in sys.argv[1:]:
    s=subprocess.run(['git','-C',repo,'show',sha+':scripts/red-controls-audit.sh'],capture_output=True,check=True).stdout.decode()
    def arr(name):
        i=s.index('\n'+name+'=(')+len(name)+3; j=s.index('\n)',i)
        return [l.strip().strip('"').split('|') for l in s[i:j].split('\n') if l.strip().startswith('"')]
    R,Mu=arr('ROWS'),arr('MUTANTS')
    print(sha[:7],'cfg rows',len(R),'mutant rows',len(Mu),'total',len(R)+len(Mu),'targets',len({r[1] for r in R}),'names',len({r[0] for r in R}))
    for r in R:
        if r[0]=='name_pass_substring': print('  row',r)
    print('  rows on aun targets',sum(r[1].startswith('aun') for r in R))
    for t in ['aun_r1_one_mask','aun_r2_an_ordinary','aun_r5_a_name','aun_r7_a_window','aun_evidence_write_failing','long_names_of']:
        print('  names new test',t,sum(t in r[2] for r in R))
