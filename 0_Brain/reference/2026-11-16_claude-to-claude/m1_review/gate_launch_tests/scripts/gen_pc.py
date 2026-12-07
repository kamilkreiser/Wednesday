import json
Q='/private/tmp/ql2-68cd610'
H=["@ECHO off","GOTO start",":find_dp0","SET dp0=%~dp0","EXIT /b",":start","SETLOCAL","CALL :find_dp0"]
PROG='"%dp0%\\node_modules\\@anthropic-ai\\claude-code\\bin\\claude.exe"   %*'
def shim(prog=PROG, crlf=True, extra=None):
    ls=H+([extra] if extra else [])+[prog]; e='\r\n' if crlf else '\n'
    return (e.join(ls)+e).encode()
assert len(shim())==160, len(shim())   # the WO-16 record: 160 bytes
NPM='C:\\Users\\Ab\\AppData\\Roaming\\npm'; DESK='C:\\Users\\Ab\\AppData\\Roaming\\Claude\\claude-code\\2.1.76'
BIN=NPM+'\\node_modules\\@anthropic-ai\\claude-code\\bin\\claude.exe'
F=lambda **k: dict(kind='file',**k)
def cmdp(b): return F(text_hex=b.hex())
def wo15(cmd=shim(), exe=F()):
    return {NPM+'\\claude.ps1':F(), NPM+'\\claude.cmd':cmdp(cmd), NPM+'\\claude':F(), BIN:exe, DESK+'\\claude.exe':F()}
P15='C:\\Windows\\system32;'+NPM+';'+DESK
UP='C:\\Users\\Ab'
rows=[]
def r(name, path, probes, up=UP, **k): rows.append(dict(name=name,path=path,userprofile=up,probes=probes,**k))
r('W1',P15,wo15())
r('W2','C:\\Windows\\system32;'+DESK+';'+NPM,wo15())
r('W3','C:\\Tools',{'C:\\Tools\\claude.exe':F(),'C:\\Tools\\claude.cmd':cmdp(shim()),'C:\\Tools\\node_modules\\@anthropic-ai\\claude-code\\bin\\claude.exe':F()})
r('W4',P15,wo15(cmd=shim(crlf=False)))
r('W5',P15,wo15(cmd=shim(prog='"%dp0%\\node.exe"  "%dp0%\\node_modules\\@anthropic-ai\\claude-code\\cli.js" %*')))
r('W6',P15,wo15(cmd=shim(extra='IF EXIST "%dp0%\\node.exe" ( SET "_prog=%dp0%\\node.exe" )')))
r('W7',P15,wo15(cmd=shim(prog='"%dp0%\\..\\evil\\claude.exe"   %*')))
r('W8',P15,wo15(cmd=shim(prog='"%dp0%\\%EVIL%\\claude.exe"   %*')))
r('W9',P15,wo15(exe=F(reparse=True)))
r('W10',';"'+NPM+'";rel\\dir;%APPDATA%\\npm;'+DESK,wo15())
r('W11','',{})
r('W12','C:\\Tools',{'C:\\Tools\\claude.bat':F(),'C:\\Tools\\claude.ps1':F(),'C:\\Tools\\claude.com':F(),'C:\\Tools\\claude':F()})
QN={'q1':'a b','q2':"it's",'q3':'say "hi"','q4':'$HOME','q5':'`id`','q6':'a;b','q7':'$(id)','q8':'-rf','q9':'\u00e9','q10':'e\u0301','q11':'\U0001F600','q12':'back\\slash','q13':'!bang','q14':'*star','q15':'a|b&c','q16':'x'*200,'q17':'%PATH%','q18':'a\nb','q19':'a\tb','q20':'a\x7fb'}
PCENV=[('SystemRoot','C:\\Windows'),('PATH',P15),('USERPROFILE',UP),('APPDATA',UP+'\\AppData\\Roaming'),('LOCALAPPDATA',UP+'\\AppData\\Local'),('TEMP',UP+'\\AppData\\Local\\Temp'),
       ('HOME','C:\\Users\\Ab'),('TERM','xterm-256color'),('CLAUDE_CONFIG_DIR','C:\\x\\ccd'),('CLAUDECODE','1'),('CLAUDE_CODE_ENTRYPOINT','cli'),('ANTHROPIC_API_KEY','qa-not-a-key'),
       ('ANTHROPIC_BASE_URL','http://127.0.0.1:9'),('ANTHROPIC_QA','x'),('QA_KEEP','1'),('Claude_Config_Dir','C:\\y'),('anthropic_api_key','qa2'),('ClaudeCode','1'),('ComSpec','C:\\Windows\\system32\\cmd.exe'),('PATHEXT','.COM;.EXE;.BAT;.CMD')]
for k,v in QN.items(): r('PC-'+k,P15,wo15(),work=UP+'\\'+v,env=[list(x) for x in PCENV])
r('E2',P15,wo15(),env=[list(x) for x in PCENV])
json.dump({'rows':rows},open(Q+'/rows/pc/spec.json','w'))
print(len(rows),'rows')
