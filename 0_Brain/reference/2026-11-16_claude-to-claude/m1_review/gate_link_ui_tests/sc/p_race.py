import json, sys
sys.path.insert(0,'/private/tmp/qlk-113217d/sc')
sys.argv=['x','none']
exec(open('/private/tmp/qlk-113217d/sc/p_cell.py').read())
R={}
W=V('waiting',None); DL=V('done','live'); CN=V('done','live',True)
# The page's code answered at click time T; daemon waiting until page time T+598.5 s, then done+live (the
# Mac's side complete, PC finishing), connected from T+606 s.
steps=[["go",6],["click","code-start"],["tick",598000],["answer","cmd_status",DL],["tick",3000],["mark"],
       ["tick",5000],["answer","cmd_status",CN],["tick",10000],["click","code-new"]]
r=run("race_0s_timed","Macintosh",{"cmd_invite_code":INV,"cmd_status":W,"cmd_end":{"ok":True}},steps)
o=r["out"]
R["race"]={"lines":[x for x in texts(o,"code-result") if x],"code_show_now":val(o,"code-show"),
  "status_calls_after_mark":sum(1 for c in o["calls"][[i for i,c in enumerate(o["calls"]) if c[0]=="mark"][0]:] if c[0]=="cmd_status"),
  "cmd_end_calls":[c for c in o["calls"] if c[0]=="cmd_end"],"invite_calls":len(calls(o,"cmd_invite_code")),
  "code_new_hidden":hid(o,"code-new")}
# control: done+live from T+596.5 (seen by the poll at T+598): finishing, then answered
steps2=[["go",6],["click","code-start"],["tick",596000],["answer","cmd_status",DL],["tick",10000],["answer","cmd_status",CN],["tick",6000]]
o=run("race_control_timed","Macintosh",{"cmd_invite_code":INV,"cmd_status":W},steps2)["out"]
R["control"]={"lines":[x for x in texts(o,"code-result") if x]}
json.dump(R,open(OUT+"/summary_race_timed.json","w"),indent=1); print(json.dumps(R,indent=1))
