import os, json, subprocess, secrets
C='/private/tmp/ql2-68cd610/hm/p1/Library/Application Support/CoAgent'; D=os.path.join(C,'data'); ws='/private/tmp/ql2-68cd610/ws/p1/w'; R='/private/tmp/ql2-68cd610/rows/p1'
def sid():
    h=secrets.token_hex(16); return '%s-%s-%s-%s-%s'%(h[:8],h[8:12],h[12:16],h[16:20],h[20:])
ps=subprocess.run(['/bin/ps','-axww','-o','pid=,args='],capture_output=True).stdout.decode()
vec=[l.strip() for l in ps.splitlines() if '/tr/debug/coagentd' in l and D in l]
out={'ps':vec,'requests':[]}
for name,path in (('F(home)',os.path.join(C,'launch/start-claude.command')),('work folder file',os.path.join(ws,'f.txt')),('C/launchX/f',os.path.join(C,'launchX/f'))):
    s=sid()
    ev={"session_id":s,"transcript_path":os.path.join(ws,s+'.jsonl'),"cwd":ws,"prompt_id":sid(),"permission_mode":"default",
        "effort":{"level":"medium"},"hook_event_name":"PreToolUse","tool_name":"Write",
        "tool_input":{"file_path":path,"content":"x"},"tool_use_id":"toolu_"+secrets.token_hex(6)}
    line=json.dumps({"v":1,"id":1,"cmd":"gate","args":{"event":ev}})
    r=subprocess.run(['/private/tmp/ql2-68cd610/tr/debug/coagentd','ctl','--data-dir',D,line],capture_output=True,env={'PATH':'/usr/bin:/bin'},timeout=60)
    out['requests'].append({'name':name,'path':path,'line':line,'exit':r.returncode,'stdout':r.stdout.decode(),'stderr':r.stderr.decode()})
json.dump(out,open(os.path.join(R,'p_out.json'),'w'),indent=1)
