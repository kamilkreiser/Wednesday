"""ADDENDUM-1 step C: every file of Q/logs in exactly one class. Read only."""
import os, re
L='/private/tmp/qa2n/logs'; MINE={'arrival.log','arrival_kill.log','arrival_kill2.log','stepb.log','stepc.log'}
LEFT={f'm_{k}_left.log' for k in('m1','m3','a1','a2','a3')}
DATA={'chain.txt','etable.md','g_conflicted_BACKLOG.hex','t1_df.txt','t1_done.txt','t1_lists.txt'}|{f'm_{k}_read.txt' for k in('m1','m3','a1','a2','a3')}
D=r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d AE[DS]T'; out=[]; n={}
for f in sorted(os.listdir(L)):
    if f in MINE: continue
    ls=[l for l in open(f'{L}/{f}','rb').read().decode('utf-8','replace').splitlines() if l.strip()]
    ex=[l for l in ls if re.fullmatch(r'exit=\d+',l)]
    if f in LEFT: c='LEFT' if re.fullmatch(D,ls[0]) and ls[-1]=='end' else 'NONE'
    elif not f.endswith('.log'): c='DATA' if f in DATA else 'NONE'
    elif len(ls)>1 and re.fullmatch(r'exit=\d+',ls[-2]) and re.fullmatch(D,ls[-1]): c='WHOLE'
    elif ls and re.fullmatch(D,ls[0]) and not ex: c='CUT'
    else: c='NONE'
    n[c]=n.get(c,0)+1; out.append((f,c,ex[-1] if ex and c!='DATA' else '-', f'{ls[0][11:19]} to {ls[-1][11:19]}' if c=='WHOLE' else (f'{len(ls)} lines between date and end' if c=='LEFT' else ''), len(ls)-2 if c=='LEFT' else '', [l[-90:] for l in ls[-2:]] if c=='NONE' else ''))
print('| file | class | exit | first and last `date` |\n|---|---|---|---|')
for o in out: print(f'| {o[0]} | {o[1]} | {o[2]} | {o[3] if o[1]=="WHOLE" else ("processes listed: "+str(o[4]) if o[1]=="LEFT" else o[5])} |')
print('\nTotals:',n,'of',len(out))
