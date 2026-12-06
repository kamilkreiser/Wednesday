import sys,importlib.util,re
sp=importlib.util.spec_from_file_location('m',sys.argv[1]); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
base=sys.argv[2]
rd=lambda s: open(base+s+'.md',encoding='ascii').read()
live,pre,b4=rd(''),rd('.pre-1207'),rd('.pre-1206b')
print('live',[x if i else len(x) or 0 for i,x in enumerate(m.check_matrix(live,None,None))])
print('pre',[x if i else len(x) or 0 for i,x in enumerate(m.check_matrix(pre,None,None))])
bad=live.replace('| ruled: C-143 answer 8 | OXPD2-84 |','| ruled: C-143 answer 8; see section 6 | OXPD2-84 |',1)
print('control: a pointer put in row 97 cell gives',m.check_matrix(bad,None,None)[0])
L,P,B=live.split('\n'),pre.split('\n'),b4.split('\n')
print('changed lines',[i+1 for i in range(len(P)-1) if L[i]!=P[i]],'lines',len(P),len(L))
print('line14 prefix kept',L[13].startswith(P[13]))
a,b=[x.strip() for x in L[257].strip('|').split('|')],[x.strip() for x in P[257].strip('|').split('|')]
print('DR-12 cells differing',[i for i in range(len(b)) if a[i]!=b[i]],len(a),len(b),'prefix',a[3].startswith(b[3]))
old97=[x.strip() for x in B[117].strip('|').split('|')][10]; oldD=[x.strip() for x in B[257].strip('|').split('|')][8]
print('section 6 quotes old row 97 whole',('"'+old97+'"') in L[283],'; old DR-12 status whole',('"'+oldD+'"') in L[283])
print('rows with answer 8:',[(i+1,x.split('|')[1].strip(),x.split('|')[2].strip()) for i,x in enumerate(L) if x.startswith('|') and re.search(r'C-143 answer 8\b',x)])
print('D19 lines',[i+1 for i,x in enumerate(L) if 'D19' in x],'C7 lines',[i+1 for i,x in enumerate(L) if re.search(r'\| C7 \|',x)])
