# Largest ask reason the base gate answers: bounds whether a shorter reason at head could change a decision
# through the reply-line bound (limits::MAX_RESPONSE_LINE = 2074720).
import json,os,signal,subprocess,sys,time
BIN=sys.argv[1]; root='/private/tmp/qgbbr3-a09759/r/sz-'+os.urandom(3).hex(); os.mkdir(root); root=os.path.realpath(root)
for d in ('home','tmp','w'): os.mkdir(root+'/'+d)
p=subprocess.Popen([BIN+'/coagentd','--data-dir',root+'/h','--coagent',BIN+'/coagent','--gate','--workspace',root+'/w'],stdout=subprocess.DEVNULL,stderr=open(root+'/err','wb'),env={'PATH':'/usr/bin:/bin','HOME':root+'/home','TMPDIR':root+'/tmp'})
try:
    time.sleep(1.0)
    cases=[('Bash',{'command':'echo '+'\x7f'*n}) for n in (20000,50000,60000,64000)]+[('Bash',{'command':'echo '+('a'*100+'\x7f'*900+' ')*60}),('Bash',{'command':'echo '+'\n'*60000}),('Bash',{'command':'echo '+'\U000e0001'*15000})]
    for tool,inp in cases:
        ev={'session_id':'s','cwd':root+'/w','hook_event_name':'PreToolUse','permission_mode':'default','tool_name':tool,'tool_input':inp,'tool_use_id':'t','transcript_path':root+'/t','prompt_id':'p','effort':{'level':'medium'}}
        r=subprocess.run([BIN+'/coagent-hook','--data-dir',root+'/h'],input=json.dumps(ev,ensure_ascii=False).encode(),capture_output=True,env={'PATH':'/usr/bin:/bin'},timeout=60)
        j=json.loads(r.stdout)['hookSpecificOutput'] if r.stdout else {}
        print(tool,'stdin',len(json.dumps(ev,ensure_ascii=False).encode()),'exit',r.returncode,j.get('permissionDecision'),'reason bytes',len(j.get('permissionDecisionReason','').encode()),'reason JSON bytes',len(json.dumps(j.get('permissionDecisionReason',''),ensure_ascii=False).encode()))
finally:
    p.send_signal(signal.SIGTERM); p.wait(timeout=15)
