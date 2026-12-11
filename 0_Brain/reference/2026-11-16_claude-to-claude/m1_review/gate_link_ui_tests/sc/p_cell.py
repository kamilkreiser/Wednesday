# (P) cell scenarios through the lane's harness Q/h/.../tests/lk_support/page.js. Status views are
# built by THIS script's copy of views::status_view (views.rs:51-64 at H, read): session_live =
# session is an object and ended == false; connected = object and connected == true;
# invitation_waiting = pairing.state == "waiting"; the rest false/null.
import json, subprocess, sys, os, itertools
Q='/private/tmp/qlk-113217d'; APP=Q+'/h/apps/desktop'; HARN=APP+'/src-tauri/tests/lk_support/page.js'
NODE='/opt/homebrew/bin/node'; OUT=Q+'/pc'
html=open(APP+'/ui/index.html').read()
order=[x.split('"')[0] for x in html.split('<script src="')[1:]]
SCRIPTS=[APP+'/ui/'+n for n in order]
def hidden_ids(h):
    out=[]; i=0
    while True:
        i=h.find(' id="',i)
        if i<0: break
        s=h.rfind('<',0,i); e=h.find('>',i); tag=h[s:e]; idv=tag.split(' id="')[1].split('"')[0]
        if 'hidden' in tag.split(): out.append(idv)
        i+=1
    return out
HID=hidden_ids(html)
def view(state, session):  # session: None | 'live' | 'ended', plus connected flag
    st, conn = state
    on = session is not None
    return {"ok":{"session_live": on and session=='live', "connected": on and conn,
            "invitation_waiting": st=='waiting', "words":None, "peer_asks_to_verify":False,
            "verified":False, "hard_stop":False}}
def V(st,sess,conn=False): return view((st,conn),sess)
def run(name, ua, answers, steps, scripts=None):
    answers=dict(answers); answers.setdefault("cmd_setup_state",{"err":"not in this test"})
    sc={"userAgent":ua,"answers":answers,"steps":steps,"hidden":HID}
    p=subprocess.run([NODE,HARN]+(scripts or SCRIPTS)+[json.dumps(sc)],capture_output=True,text=True)
    rec={"name":name,"scenario":sc,"exit":p.returncode,"stderr":p.stderr[-2000:]}
    try: rec["out"]=json.loads(p.stdout)
    except Exception as e: rec["out"]=None; rec["parse_error"]=str(e)
    json.dump(rec,open(f"{OUT}/{name}.json","w"),indent=1)
    return rec
def texts(o,i): return (o["els"].get(i) or {}).get("texts",[])
def hid(o,i): e=o["els"].get(i); return None if e is None else e["hidden"]
def val(o,i): return (o["els"].get(i) or {}).get("value","")
def calls(o,n): return [c for c in o["calls"] if c[0]==n]
INV={"ok":{"code":"QXPCODE","address":"192.0.2.10","local_only":False,"expires_in_s":600}}
FAILED="The link did not complete. Make a new code."; ANSW="The PC answered. Now compare the check words on both screens."
FIN="The PC is finishing the link. Wait here."; DNF="The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code."
which=sys.argv[1] if len(sys.argv)>1 else 'all'
res={}
if which in('all','table'):
    rows=[]
    for st in ['waiting','done','failed','confirming',None]:
        for sess in [None,'live','ended']:
            for conn in [False,True]:
                held=V(st,sess,conn); seq=[held]*10+[V('done','live',True)]
                r=run(f"table_{st}_{sess}_{conn}","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":seq}},
                      [["go",6],["click","code-start"],["tick",20000],["mark"],["tick",10000]])
                o=r["out"]; t=texts(o,"code-result") if o else ["HARNESS FAIL "+r["stderr"][:200]]
                rows.append({"state":st,"session":sess,"connected":conn,"lines":[x for x in t if x],
                    "failure_shown":FAILED in t,"answered_shown":ANSW in t,
                    "answered_before_connected": (ANSW in t and conn is False and not (st or sess)) ,
                    "code_new_hidden_end":hid(o,"code-new") if o else None,
                    "status_polls":len(calls(o,"cmd_status")) if o else None})
    res["table"]=rows
if which in('all','race'):
    # waiting for every poll up to page time 598 s, done+live from the next poll, connected later
    seq=[V('waiting',None)]*299+[V('done','live')]*5+[V('done','live',True)]
    r=run("race_0s","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":seq},"cmd_end":{"ok":True}},
          [["go",6],["click","code-start"],["tick",600000],["mark"],["tick",12000],["click","code-new"]])
    o=r["out"]
    res["race"]={"lines":[x for x in texts(o,"code-result") if x],"status_polls":len(calls(o,"cmd_status")),
        "code_new_hidden_before_click":"see json","cmd_end_calls":len(calls(o,"cmd_end")),
        "invite_calls":len(calls(o,"cmd_invite_code")),"calls_tail":o["calls"][-6:]}
    seq2=[V('waiting',None)]*298+[V('done','live')]*8+[V('done','live',True)]
    o=run("race_control_done_at_598","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":seq2}},
          [["go",6],["click","code-start"],["tick",620000]])["out"]
    res["race_control"]={"lines":[x for x in texts(o,"code-result") if x]}
    # all status reads fail: countdown ends with the failure line whatever the daemon did
    o=run("status_errors","Macintosh",{"cmd_invite_code":{"ok":dict(INV["ok"],expires_in_s=10)},"cmd_status":{"err":"STATUS ERR"}},
          [["go",6],["click","code-start"],["tick",14000]])["out"]
    res["status_errors"]={"lines":[x for x in texts(o,"code-result") if x],"code_new_hidden":hid(o,"code-new")}
if which in('all','wait'):
    out={}
    for ms in [30000,59000,61000,66000]:
        o=run(f"wait_{ms}","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":[V('waiting',None),V('done','live')]}},
              [["go",6],["click","code-start"],["tick",2000+ms]])["out"]
        out[ms]={"last":texts(o,"code-result")[-1:],"code_new_hidden":hid(o,"code-new")}
    res["wait"]=out
if which in('all','press'):
    P={}
    o=run("mac_double_click_pending","Macintosh",{"cmd_invite_code":{"pending":True},"cmd_status":V('waiting',None)},
          [["go",6],["click","code-start"],["click","code-start"],["resolve","cmd_invite_code",INV],["click","code-start"]])["out"]
    P["mac_two_clicks_pending_then_click_after_success"]={"invite_calls":len(calls(o,"cmd_invite_code")),"code_start_hidden":hid(o,"code-start")}
    o=run("mac_click_after_refusal","Macintosh",{"cmd_invite_code":{"seq":[{"err":"REFUSED"},INV]},"cmd_status":V('waiting',None)},
          [["go",6],["click","code-start"],["click","code-start"]])["out"]
    P["mac_click_after_refusal"]={"invite_calls":len(calls(o,"cmd_invite_code")),"lines":texts(o,"code-result")}
    o=run("pc_double_click_pending","Windows NT 10.0",{"cmd_join_code":{"pending":True}},
          [["go",6],["type","code-entry","1-a-b-c"],["type","address-entry","192.0.2.10"],["click","code-link"],["type","code-entry","1-a-b-c"],["click","code-link"],["resolve","cmd_join_code",{"ok":True}],["click","code-link"]])["out"]
    P["pc_two_clicks_pending_then_after_success"]={"join_calls":calls(o,"cmd_join_code"),"code_link_hidden":hid(o,"code-link"),"lines":texts(o,"code-result")}
    o=run("pc_click_after_refusal","Windows NT 10.0",{"cmd_join_code":{"seq":[{"err":"REFUSED LINE"},{"ok":False}]}},
          [["go",6],["type","code-entry","1-a-b-c"],["type","address-entry","x"],["click","code-link"],["type","code-entry","2-a-b-c"],["click","code-link"]])["out"]
    P["pc_click_after_refusal"]={"join_calls":calls(o,"cmd_join_code"),"lines":texts(o,"code-result")}
    for nm,code,addr in [("empty_code","","192.0.2.10"),("blank_code","   \t","192.0.2.10"),("empty_address","1-a-b-c","")]:
        o=run("pc_"+nm,"Windows NT 10.0",{"cmd_join_code":{"err":"Type the address exactly as the Mac shows it."}},
              [["go",6],["type","code-entry",code],["type","address-entry",addr],["click","code-link"]])["out"]
        P[nm]={"join_calls":calls(o,"cmd_join_code"),"lines":texts(o,"code-result"),"code_entry_value":val(o,"code-entry")}
    res["press"]=P
if which in('all','check'):
    C={}
    for ua in ["Macintosh","Windows NT 10.0"]:
        o=run("check_before_join_"+ua[:3],ua,{"cmd_verify_start":{"err":"VERIFY REFUSED"}},[["go",6],["click","verify-start"]])["out"]
        C[ua]={"verify_start_hidden_initially":hid(o,"verify-start"),"verify_calls":len(calls(o,"cmd_verify_start")),"link_result":texts(o,"link-result")}
    for lo in [True,False]:
        o=run(f"local_only_{lo}","Macintosh",{"cmd_invite_code":{"ok":dict(INV["ok"],local_only=lo)},"cmd_status":V('waiting',None)},
              [["go",6],["click","code-start"],["tick",2000]])["out"]
        C[f"local_only_{lo}"]={"local_only_hidden":hid(o,"local-only")}
    res["check"]=C
json.dump(res,open(OUT+f"/summary_{which}.json","w"),indent=1)
print(json.dumps(res,indent=1)[:12000])
