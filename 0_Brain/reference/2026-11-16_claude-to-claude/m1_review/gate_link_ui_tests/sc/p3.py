import json, subprocess
Q='/private/tmp/qlk-113217d'; APP=Q+'/p3/apps/desktop'; HARN=APP+'/src-tauri/tests/lk_support/page.js'; NODE='/opt/homebrew/bin/node'
html=open(APP+'/ui/index.html').read(); order=[x.split('"')[0] for x in html.split('<script src="')[1:]]
SCR=[APP+'/ui/'+n for n in order]
exec(open(Q+'/sc/p_cell.py').read().split("which=sys.argv")[0].split("HID=hidden_ids(html)")[0].split("import json")[1].join(["import json",""]) if False else "")
def hidden_ids(h):
    out=[]; i=0
    while True:
        i=h.find(' id="',i)
        if i<0: break
        s=h.rfind('<',0,i); e=h.find('>',i); tag=h[s:e]
        if 'hidden' in tag.split(): out.append(tag.split(' id="')[1].split('"')[0])
        i+=1
    return out
HID=hidden_ids(html)
def V(st,sess,conn=False):
    on=sess is not None
    return {"ok":{"session_live":on and sess=='live',"connected":on and conn,"invitation_waiting":st=='waiting',"words":None,"peer_asks_to_verify":False,"verified":False,"hard_stop":False}}
CODE="7-qxpthree-qxcode-qxmark"
def run(name,ua,answers,steps):
    answers.setdefault("cmd_setup_state",{"err":"x"})
    sc={"userAgent":ua,"answers":answers,"steps":steps,"hidden":HID}
    p=subprocess.run([NODE,HARN]+SCR+[json.dumps(sc)],capture_output=True,text=True)
    o=json.loads(p.stdout); json.dump({"scenario":sc,"out":o},open(Q+f'/pc/p3_{name}.json','w'),indent=1)
    where={"element_values_now":[i for i,e in o["els"].items() if CODE in e["value"]],
           "element_texts_now":[i for i,e in o["els"].items() if CODE in e["text"]],
           "element_value_history":[i for i,e in o["els"].items() if any(CODE in v for v in e["values"])],
           "element_text_history":[i for i,e in o["els"].items() if any(CODE in v for v in e["texts"])],
           "globals_holding":[n for n,v in o["globals"].items() if isinstance(v,str) and CODE in v],
           "invoke_args_holding":[c[0] for c in o["calls"] if CODE in json.dumps(c[1])],
           "n_globals":len(o["globals"])}
    return where
INV={"ok":{"code":CODE,"address":"192.0.2.10","local_only":False,"expires_in_s":600}}
R={}
R["mac_after_press_waiting"]=run("mac1","Macintosh",{"cmd_invite_code":INV,"cmd_status":V('waiting',None)},[["go",6],["click","code-start"],["tick",4000]])
R["mac_after_connected"]=run("mac2","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":[V('waiting',None),V('done','live',True)]}},[["go",6],["click","code-start"],["tick",8000]])
R["mac_after_finishing"]=run("mac3","Macintosh",{"cmd_invite_code":INV,"cmd_status":{"seq":[V('waiting',None),V('done','live')]}},[["go",6],["click","code-start"],["tick",8000]])
R["mac_after_expiry"]=run("mac4","Macintosh",{"cmd_invite_code":{"ok":dict(INV["ok"],expires_in_s=4)},"cmd_status":V('waiting',None)},[["go",6],["click","code-start"],["tick",8000]])
R["pc_join_pending"]=run("pc1","Windows NT 10.0",{"cmd_join_code":{"pending":True}},[["go",6],["type","code-entry",CODE],["type","address-entry","192.0.2.10"],["click","code-link"]])
R["pc_after_paired"]=run("pc2","Windows NT 10.0",{"cmd_join_code":{"ok":True}},[["go",6],["type","code-entry",CODE],["type","address-entry","192.0.2.10"],["click","code-link"]])
R["pc_after_refusal"]=run("pc3","Windows NT 10.0",{"cmd_join_code":{"err":"The code or the address was not accepted."}},[["go",6],["type","code-entry",CODE],["type","address-entry","192.0.2.10"],["click","code-link"]])
json.dump(R,open(Q+'/pc/summary_p3.json','w'),indent=1); print(json.dumps(R,indent=1))
