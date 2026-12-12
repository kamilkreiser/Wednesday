# makes the folders of cells F and L under Q (no removal) and writes the rows' env file for the probe
import os,json,unicodedata
Q='/private/tmp/qapn-6c2db79'; J=os.path.join
home=Q+'/home'; co=home+'/Library/Application Support/CoAgent'
def mk(p):
    os.makedirs(p,exist_ok=True)
for p in [co+'/data',home+'/.claude/p',Q+'/cfgp/cfg/p',Q+'/ord/sub',Q+'/ord/.claude/w',Q+'/ord/.CLAUDE2',home+'/Documents',Q+'/cs/A',Q+'/lf',Q+'/sp/Work dir',Q+'/sp/'+'café',Q+'/sp/'+'thé',Q+'/sp/real/w',Q+"/sp/it's $HOME `x`"]: mk(p)
open(Q+'/ord/file','w').write('x')
def ln(t,p):
    if not os.path.lexists(p): os.symlink(t,p)
ln(Q,Q+'/lnk'); ln(Q+'/ord',Q+'/ordlink'); ln(Q+'/sp/real',Q+'/sp/viareal')
ci=os.path.exists(Q+'/cs/a'); print('disk folds letter case (Q/cs/A asked as Q/cs/a):',ci)
D='/System/Volumes/Data'
F=[# name, what, path, expected reason
('home','class',home,'Home'),('Q','class',Q,'AboveHome'),('tmp','class','/private/tmp','AboveHome'),
('private','class','/private','System'),('root','class','/','System'),('System','class','/System','System'),('Users','class','/Users','System'),('Volumes','class','/Volumes','System'),
('usr','class','/usr','System'),('bin','class','/bin','System'),('sbin','class','/sbin','System'),('Library','class','/Library','System'),('Applications','class','/Applications','System'),
('etc','class','/etc','NotAFolder'),('private-etc','class','/private/etc','System'),
('coagent','class',co,'CoAgent'),('coagent-data','class',co+'/data','CoAgent'),('appsupport','class',home+'/Library/Application Support','AboveCoAgent'),('homelibrary','class',home+'/Library','AboveCoAgent'),
('claude','class',home+'/.claude','Claude'),('claude-in','class',home+'/.claude/p','Claude'),
('cfg','classcfg',Q+'/cfgp/cfg','Claude'),('cfg-in','classcfg',Q+'/cfgp/cfg/p','Claude'),('cfg-above','classcfg',Q+'/cfgp','AboveClaude'),('cfg-above-unset','class',Q+'/cfgp','None'),
('ord','classcfg',Q+'/ord','None'),('ord-sub','classcfg',Q+'/ord/sub','None'),('documents','classcfg',home+'/Documents','None'),('usr-local','class','/usr/local','None'),('users-shared','class','/Users/Shared','None'),
('data-home','class',D+home,'Home'),('data-root','class',D,'AboveHome'),('sys-volumes','class','/System/Volumes','AboveHome'),('data-coagent','class',D+co,'CoAgent'),('data-cfg','classcfg',D+Q+'/cfgp/cfg','Claude'),
('link-home','class',Q+'/lnk/home','Home'),('link-claude','class',Q+'/lnk/home/.claude/p','Claude'),('link-coagent','class',Q+'/lnk/home/Library/Application Support/CoAgent','CoAgent'),
('named-claude','class',Q+'/ord/.claude/w','Claude'),('named-claude2','class',Q+'/ord/.CLAUDE2','None'),
('missing','class',Q+'/none','NotAFolder'),('file','class',Q+'/ord/file','NotAFolder'),('last-link','class',Q+'/ordlink','NotAFolder')]
if ci: F+=[('case-home','class',Q+'/HOME','Home'),('case-cfg','classcfg',Q+'/CFGP/CFG','Claude')]
w=Q+'/sp/Work dir'; nfd='café'; nfc='thé'
S=[('s-real',w,'OK','runs'),('s-quote',Q+"/sp/it's $HOME `x`",'OK','runs'),('s-link',Q+'/sp/viareal/w','refused','exit1'),('s-tmp','/tmp/qapn-6c2db79/sp/Work dir','refused','exit1'),
('s-data',D+w,'refused','exit1'),('s-slash',w+'/','refused','exit1'),('s-double',Q+'/sp//Work dir','refused','exit1'),
('s-nfd-as-made',Q+'/sp/'+nfd,'OK','runs'),('s-nfc-for-nfd',Q+'/sp/'+unicodedata.normalize('NFC',nfd),'either','not OK+exit1'),
('s-nfc-as-made',Q+'/sp/'+nfc,'OK','runs'),('s-nfd-for-nfc',Q+'/sp/'+unicodedata.normalize('NFD',nfc),'either','not OK+exit1')]
if ci: S+=[('s-case',Q+'/sp/WORK DIR','refused','exit1')]
rows=[f'{n}\t{k}\t{p}' for n,k,p,_ in F]
for n,p,_,_ in S: rows+=[f'{n}\temit\t{p}',f'{n}\tpanel\t{p}',f'{n}\tclass\t{p}']
rows+=[f'base\temit\t{Q}/ord']
json.dump({'F':F,'S':S,'ci':ci,'env':{'QA_ROWS':'\n'.join(rows),'QA_OUT':Q+'/lf','QA_CLAUDE':Q+'/lf/claude','QA_PLUGIN':'/x/CoAgent/plugin','QA_HOME':home,'QA_CFG':Q+'/cfgp/cfg','QA_COAGENT':co}},open(Q+'/probe_rows.json','w'),ensure_ascii=False,indent=0)
st='#!/bin/sh\n# the check\'s stand-in: records its environment and folder, exits 0\n/usr/bin/env -0 > "'+Q+'/lf/rec_env"\n/bin/pwd -P > "'+Q+'/lf/rec_pwd"\nexit 0\n'
open(Q+'/lf/claude','w').write(st); os.chmod(Q+'/lf/claude',0o755)
print(len(F),'class rows,',len(S),'spellings');
for r in F: print('  expect',r[0],r[1],r[2],'->',r[3])
for r in S: print('  expect',r[0],r[1],'-> panel',r[2],'file',r[3])
