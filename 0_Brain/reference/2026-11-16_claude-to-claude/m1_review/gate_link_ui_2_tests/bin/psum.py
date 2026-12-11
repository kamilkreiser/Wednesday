import json,glob,os,sys
P='/private/tmp/ql2-179f738/p/'
FAIL="The link did not complete. Make a new code."; ANS="The PC answered. Now compare the check words on both screens."; FIN="The PC is finishing the link. Wait here."; DNF="The PC did not finish the link."
rows=[]
for f in sorted(glob.glob(P+'*.out')):
    n=os.path.basename(f)[:-4]
    try: o=json.load(open(f))
    except Exception as e: print(n,'UNREADABLE',open(P+n+'.err').read()[:300]); continue
    calls=o['calls']; els=o['els']
    def after(m):
        i=next((k for k,c in enumerate(calls) if c[0]=='mark' and c[1]==m),None)
        return None if i is None else sum(1 for c in calls[i:] if c[0]=='cmd_status')
    cr=els.get('code-result',{}); texts=cr.get('texts',[])
    short=[('FAIL' if t==FAIL else 'ANS' if t==ANS else 'FIN' if t==FIN else 'DNF' if t.startswith(DNF) else ('CODE' if 'QXPCODE' in t else t[:22])) for t in texts]
    cn=els.get('code-new',{})
    print(n,'| result:',short[-1] if short else '', '| texts:',short,'| code-new shown:',False in cn.get('hiddens',[]),'final hidden',cn.get('hidden'),'| cmd_end:',sum(1 for c in calls if c[0]=='cmd_end'),'| invites:',sum(1 for c in calls if c[0]=='cmd_invite_code'),'| status after sw/conn/t7/t8:',after('sw'),after('conn'),after('t7'),after('t8'),'| code-show:',repr(els.get('code-show',{}).get('value')),'| code-left:',repr(els.get('code-left',{}).get('text')))
