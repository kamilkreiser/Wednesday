"""QA-SCANNER-WIRE-2 comparer (mine). usage: mycmp.py <base.jsonl> <head.jsonl> <scanhelp-binary>  -> exit 0 pass, 1 fail"""
import sys, json, subprocess, collections
SEND="mcp__plugin_coagent_link__send"; SHARE="mcp__plugin_coagent_link__share"; LINE="shares content that was flagged or not scanned"
def load(p):
    L=[json.loads(l) for l in open(p, encoding="utf-8")]
    root=L[0]["root"]; cases={}; act={}; n=None
    for o in L[1:]:
        if "i" in o: cases[o["i"]]=o
        elif "activity_chunk" in o: act[o["activity_chunk"]]=o["lines"]
        elif "cases" in o: n=o["cases"]
    return root,cases,act,n
def norm(s, root): return s.replace(root,"<ROOT>") if isinstance(s,str) else s
def T(s):
    if "(Share, T3)" not in s: return s
    s=s.replace("(Share, T3)","(Share, T2)",1)
    for a,b in [("; why: "+LINE+"; ","; "),("why: "+LINE+"; ",""),("; "+LINE,""),(LINE+"; ",""),("why: "+LINE,"")]:
        if a in s: return s.replace(a,b,1)
    return s
def strings_of(stdin):
    try: e=json.loads(stdin)
    except Exception: return None
    if not isinstance(e,dict) or e.get("hook_event_name")!="PreToolUse" or e.get("tool_name") not in (SEND,SHARE): return None
    ti=e.get("tool_input")
    if not isinstance(ti,dict): return "unscanned"
    out=[]
    for v in ti.values():
        if v is None: continue
        if isinstance(v,str): out.append(v); continue
        return "unscanned"
    return out if out else "unscanned"
def main():
    bp,hp,helper=sys.argv[1],sys.argv[2],sys.argv[3]
    rb,cb,ab,nb=load(bp); rh,ch,ah,nh=load(hp)
    fails=[]; cls=collections.Counter()
    if nb!=nh or sorted(cb)!=sorted(ch): print("NOT COMPARABLE: case counts",nb,nh); sys.exit(2)
    texts={}; allstr=[]
    for i in cb:
        b,h=cb[i],ch[i]
        sb=norm(bytes.fromhex(b["stdin_hex"]).decode("utf-8","surrogateescape"),rb); sh=norm(bytes.fromhex(h["stdin_hex"]).decode("utf-8","surrogateescape"),rh)
        if b["label"]!=h["label"] or sb!=sh: print("NOT COMPARABLE at case",i); sys.exit(2)
        st=strings_of(bytes.fromhex(b["stdin_hex"]).decode("utf-8","replace"))
        texts[i]=st
        if isinstance(st,list): allstr+=st
    uniq=list(dict.fromkeys(allstr))
    out=subprocess.run([helper],input="\n".join(s.encode().hex() for s in uniq)+"\n",capture_output=True,text=True,check=True).stdout.split()
    assert len(out)==len(uniq)
    verdict=dict(zip(uniq,out))
    allowed=set()
    for i,st in texts.items():
        if st is None: cls["non-share or other event"]+=1
        elif st=="unscanned": cls["own share, unscanned"]+=1
        elif all(verdict[s]=="clean" for s in st): cls["own share, all clean (ALLOWED)"]+=1; allowed.add(i)
        else: cls["own share, flagged"]+=1
    for i in sorted(cb):
        b,h=cb[i],ch[i]
        ob=norm(b["stdout"],rb); oh=norm(h["stdout"],rh)
        if b["code"]!=h["code"]: fails.append((i,b["label"],"exit code",b["code"],h["code"]))
        if norm(b["stderr"],rb)!=norm(h["stderr"],rh): fails.append((i,b["label"],"stderr"))
        want = T(ob) if i in allowed else ob
        if oh!=want: fails.append((i,b["label"],"stdout", ob[:160], oh[:160]))
    # activity
    allowed_reasons=collections.defaultdict(set)
    for i in allowed:
        try: r=json.loads(norm(ch[i]["stdout"],rh))["hookSpecificOutput"]["permissionDecisionReason"]
        except Exception: r=None
        if r: allowed_reasons[ch[i]["chunk"]].add(r)
    nact=0
    for k in sorted(set(ab)|set(ah)):
        lb,lh=ab.get(k,[]),ah.get(k,[])
        if len(lb)!=len(lh): fails.append(("act",k,"count",len(lb),len(lh))); continue
        for j,(x,y) in enumerate(zip(lb,lh)):
            nact+=1
            x={kk:norm(v,rb) for kk,v in x.items() if kk!="at_ms"}; y={kk:norm(v,rh) for kk,v in y.items() if kk!="at_ms"}
            if x==y: continue
            x2=dict(x); x2["reason"]=T(x.get("reason",""))
            if x2==y and y.get("reason") in allowed_reasons[k]: continue
            fails.append(("act",k,j,str(x)[:160],str(y)[:160]))
    print("cases",len(cb),"activity lines",nact); [print("  class",c,n) for c,n in sorted(cls.items())]
    changed=sum(1 for i in allowed if norm(cb[i]["stdout"],rb)!=norm(ch[i]["stdout"],rh))
    print("  allowed-class answers changed (as ruled):",changed)
    print("FAILURES",len(fails)); [print("  ",f) for f in fails[:40]]
    sys.exit(1 if fails else 0)
main()
