import json,copy
P='/private/tmp/ql2-179f738/p/'
base=json.load(open(P+'R-race-1.race_0s_timed.scenario.json'))
def st(live,conn,wait): return {"ok":{"session_live":live,"connected":conn,"invitation_waiting":wait,"words":None,"peer_asks_to_verify":False,"verified":False,"hard_stop":False}}
K={'W':st(False,False,True),'F':st(True,False,False),'N':st(False,False,False),'C':st(True,True,False),'E':{"err":"STATUS READ FAILED"}}
def sc(steps,expires=600,status='W'):
    s=copy.deepcopy(base); s['answers']['cmd_invite_code']['ok']['expires_in_s']=expires
    s['answers']['cmd_status']=K[status]; s['answers']['cmd_end']={"ok":False}
    s['steps']=[["go",6],["click","code-start"]]+steps; return s
cases={}
# moments: switch after the read at T+t0 so the read at T+t0+2 is the kind
for mom,t0 in [('before',98),('at',598),('after',602)]:
    for k in 'WFNCE':
        cases['P-%s-%s'%(mom,k)]=sc([["tick",t0*1000],["answer","cmd_status",K[k]],["tick",2000],["mark","sw"],["tick",8000],["answer","cmd_status",K['C']],["mark","conn"],["tick",20000]])
cases['P-order-race']=sc([["tick",598000],["answer","cmd_status",K['E']],["tick",2000],["answer","cmd_status",K['F']],["mark","sw"],["tick",4000],["answer","cmd_status",K['C']],["mark","conn"],["tick",20000]])
cases['P-null-allfail']=sc([["tick",604000],["mark","sw"],["tick",6000]],status='E')
cases['P-stale-error']=sc([["tick",98000],["answer","cmd_status",K['E']],["tick",2000],["answer","cmd_status",K['W']],["mark","sw"],["tick",10000]])
cases['P-odd7-N']=sc([["tick",6000],["answer","cmd_status",K['N']],["mark","sw"],["tick",1000],["mark","t7"],["tick",1000],["mark","t8"],["tick",4000]],expires=7)
cases['P-odd7-W']=sc([["tick",7000],["mark","t7"],["tick",1000],["mark","t8"],["tick",4000]],expires=7)
cases['P-T1']=sc([["tick",4000]])
cases['P-wait-past']=sc([["tick",700000],["mark","sw"],["tick",6000]])
for n,s in cases.items(): json.dump(s,open(P+n+'.scenario.json','w'))
print(len(cases))
