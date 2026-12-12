"""Corpus and position instrument. canonical() follows src/hash.rs:9-40 (keys.sort() = byte order of UTF-8; strings by
serde_json::to_string: only \" \\ and controls escaped, non-ASCII raw). The cut is action.rs:607 (.chars().take(1200))."""
import json,sys
OUT,META=sys.argv[1:3]
LIM=1200
def js(s):
    o='"'
    for c in s:
        k=ord(c)
        if c=='"':o+='\\"'
        elif c=='\\':o+='\\\\'
        elif c=='\n':o+='\\n'
        elif c=='\r':o+='\\r'
        elif c=='\t':o+='\\t'
        elif c=='\b':o+='\\b'
        elif c=='\f':o+='\\f'
        elif k<32:o+='\\u%04x'%k
        else:o+=c
    return o+'"'
def canon(v):
    if v is None:return'null'
    if v is True:return'true'
    if v is False:return'false'
    if isinstance(v,(int,float)):return json.dumps(v)
    if isinstance(v,str):return js(v)
    if isinstance(v,list):return'['+','.join(map(canon,v))+']'
    return'{'+','.join(js(k)+':'+canon(v[k]) for k in sorted(v,key=lambda k:k.encode()))+'}'
IN,WT='mcp__plugin_coagent_link__inbox_read','mcp__plugin_coagent_link__wait'
BOTH=[IN,WT]
ALL=['Console','Prompt','None']
NAME={'env':'.env','def':'server.pem','exact':'plans.txt'}
ODD=['R&D.txt','a;b.txt','report(final).txt','a|b.txt','a<b.txt','a$b.txt','a{b}.txt',"bob's.txt",'my plans.txt','-notes.txt','a=b.txt','a,b.txt','a:b.txt','a@b.txt','a`b.txt','a[1].txt','a#b.txt']
SETS={'none':[],'def':'DEFAULT','env':['**/.env*'],'exact':['**/plans.txt']}
# glob.rs patterns cannot hold [ ] { } : those names are left out of the exclusion list and named in the report
ODDX=[o for o in ODD if not set(o)&set('[]{}\\')]
SETS['odd']=['**/'+o for o in ODDX]
rows=[];meta=[]
def add(i,tools,v,grp,sets=('none','def','env','exact'),cwds=('<ws>',),links=('Open','Tainted'),surf=ALL,bound=('sess-1',),raw=None,name=None,claim=None,win=None):
    """win: the text whose first 1200 chars are the window, when it is not the canonical input"""
    c=canon(v);r=raw if raw is not None else json.dumps(v,ensure_ascii=False)
    for t in tools:
        rid=i+'|'+{IN:'IR',WT:'WT'}.get(t,t)
        rows.append(dict(id=rid,tool=t,raw=r,sets={s:SETS[s] for s in sets},cwds=list(cwds),links=list(links),surf=list(surf),bound=list(bound)))
        w=win if win is not None else c
        pos=None
        if name is not None:
            k=w.find(name)
            if k<0: raise SystemExit('no name in '+i)
            pos=[k+1,k+len(name)]
        meta.append(dict(id=rid,tool=t,canon=c,grp=grp,name=name,pos=pos,claim=claim))
W2=('<ws>',)
# ---- peer rows
add('ctl.empty',BOTH,{},'ctl',links=('Open','Tainted','Stopped','Paused'),bound=('sess-1','other'))
for k,f in [('true',True),('false',False),('yes','yes'),('strue','true'),('sfalse','false'),('1',1),('0',0),('null',None),('arr',[]),('obj',{}),('arrtrue',[True])]:
    add('flag.'+k,BOTH,{'dangerouslyDisableSandbox':f},'flag')
add('flagpos.nested',BOTH,{'o':{'dangerouslyDisableSandbox':True}},'flagpos')
add('flagpos.array',BOTH,{'o':[{'dangerouslyDisableSandbox':True}]},'flagpos')
add('flagpos.case',BOTH,{'DangerouslyDisableSandbox':True},'flagpos')
add('flagpos.dup_last_true',BOTH,{'dangerouslyDisableSandbox':True},'flagpos',raw='{"dangerouslyDisableSandbox":false,"dangerouslyDisableSandbox":true}')
add('flagpos.dup_last_false',BOTH,{'dangerouslyDisableSandbox':False},'flagpos',raw='{"dangerouslyDisableSandbox":true,"dangerouslyDisableSandbox":false}')
CW=['<ws>','rel','','./x','../x','.','~/x','//x','<ws>/','/']
add('cwd.empty',BOTH,{},'cwd',cwds=CW)
for s,nm in NAME.items():
    p=(s,'none')
    def a(i,v,claim=True,**k): add(f'{i}.{s}',BOTH,v,k.pop('grp','pos'),sets=p,name=nm if 'name' not in k else k.pop('name'),claim=claim,**k)
    a('cwdname',{'q':f'see {nm} now'},cwds=CW,grp='cwd')
    a('flagname',{'dangerouslyDisableSandbox':True,'q':f'see {nm} now'})
    a('pos.top_mid',{'q':f'see {nm} now'}); a('pos.top_lone',{'q':nm}); a('pos.top_end',{'q':f'see {nm}'}); a('pos.top_first',{'q':f'{nm} now'})
    a('pos.nested_mid',{'a':{'b':f'see {nm} now'}}); a('pos.nested_lone',{'a':{'b':nm}}); a('pos.nested_end',{'a':{'b':f'see {nm}'}})
    a('pos.key',{nm:1}); a('pos.key_words',{f'see {nm}':1}); a('pos.nested_key',{'a':{nm:1}})
    a('pos.arr_lone',{'a':[nm]}); a('pos.arr_lone_first',{'a':[nm,'x']}); a('pos.arr_lone_last',{'a':['x',nm]})
    a('pos.arr_mid',{'a':[f'see {nm} now']}); a('pos.arr_notlast_end',{'a':[f'see {nm}','x']})
    a('pos.arr_last_end',{'a':[f'see {nm}']}); a('pos.arr_last_end2',{'a':['x',f'see {nm}']}); a('pos.arr_arr_lone',{'a':[[nm]]}); a('pos.arr_arr_end',{'a':[[f'see {nm}']]})
    a('pos.arr_obj_end',{'a':[{'b':f'see {nm}'}]}); a('pos.arr_num_after',{'a':[f'see {nm}',1]})
    a('pos.root_arr_lone',[nm]); a('pos.root_arr_end',[f'see {nm}']); a('pos.root_str',nm); a('pos.root_str_words',f'see {nm}')
    a('pos.arr_last_first',{'a':[f'{nm} now']}); a('pos.arr_path_end',{'a':[f'see docs/{nm}']}); a('pos.arr_colon_end',{'a':[f'file:{nm}']}); a('pos.arr_nl_end',{'a':[f'x\n{nm}']}); a('pos.arr_comma_end',{'a':[f'x,{nm}']})
    for k,t in dict(nl=f'a\n{nm}\nb',tab=f'a\t{nm}\tb',comma=f'a,{nm},b',colon=f'a:{nm} b',eq=f'a={nm} b',at=f'a@{nm} b',atsp=f'a @{nm} b',nbsp=f'a {nm} b',sq=f"a '{nm}' b",dq=f'a "{nm}" b',upper=f'see {nm.upper()} now',semi=f'a;{nm};b',u1=f'a\u0001{nm}\u0001b',ideo=f'a　{nm}　b').items():
        a('sep.'+k,{'q':t},grp='sep',name=nm.upper() if k=='upper' else nm)
    for k,t in dict(dot=f'see {nm}. now',q=f'see {nm}? now',ex=f'see {nm}! now',ell=f'see {nm}… now',sqb=f'see [{nm}] now',star=f'see *{nm}* now',us=f'see _{nm}_ now',tilde=f'see ~{nm}~ now',curly=f'see “{nm}” now',dash=f'see—{nm}—now',hash=f'see #{nm} now',plus=f'see +{nm}+ now',pct=f'see {nm}% now',zw=f'see ​{nm}​ now',par=f'see ({nm}) now',brace=f'see {{{nm}}} now',angle=f'see <{nm}> now',cjk=f'看{nm}吧',path=f'see docs/{nm} now',abs=f'see /tmp/{nm} now').items():
        a('glue.'+k,{'q':t},grp='glue',claim=False)
for o in ODD:
    for k,v in dict(mid={'q':f'see {o} now'},lone={'q':o},quoted={'q':f'see "{o}" now'},squoted={'q':f"see '{o}' now"},nested={'a':{'b':f'see {o} now'}},key={o:1},arr={'a':[o]}).items():
        if o in ODDX: add(f'odd.{k}.{o}',BOTH,v,'odd',sets=('odd','none'),links=('Open',),name=None,claim=True)
many=' '.join('w%d'%i for i in range(170))
add('odd.far_quoted.my plans.txt',BOTH,{'q':many+' "my plans.txt" x'},'odd',sets=('odd','none'),links=('Open',),claim=True)
add('odd.far_lone.my plans.txt',BOTH,{'a':many,'b':'my plans.txt'},'odd',sets=('odd','none'),links=('Open',),claim=True)
add('odd.far_mid.plans.txt',BOTH,{'q':many+' plans.txt x'},'odd',sets=('exact','none'),links=('Open',),claim=True)
# bound of scan B, long words
add('other.toolarge',BOTH,{'q':('@a/'*390)},'other'); add('other.dupcmd',BOTH,{'command':7},'other',raw='{"command":"ls","command":7}')
# a string command field
for k,v in dict(ls={'command':'ls'},empty={'command':''},num={'command':7},arr={'command':['ls']},nested={'params':{'command':'cat .env'}}).items(): add('cmd.'+k,BOTH,v,'cmd')
for s,nm in NAME.items():
    add(f'cmd.past.{s}',BOTH,{'command':'echo '+'a'*1250+f' {nm} x'},'cmd',sets=(s,'none'),name=nm)
    add(f'cmd.otherfield_past.{s}',BOTH,{'command':'ls','z':'a'*1250+f' {nm} x'},'cmd',sets=(s,'none'),name=nm)
# ---- limit rows
def place(mk,target,nm,unit=1):
    """mk(pad units) -> value; find the pad that puts the name's first char on target (1-based)"""
    base=canon(mk(0)).find(nm)+1;need=target-base
    return need
PADS=dict(val=lambda n:'a'*n,)
for s,nm in NAME.items():
    L=len(nm)
    T={'inside':LIM-L-40,'ends1199':LIM-L,'ends1200':LIM-L+1,'starts1200':LIM,'cut_half':LIM-L//2+1,'cut_last':LIM-L+2,'starts1201':LIM+1,'past':LIM+60}
    shapes={'top':lambda p:{'q':f'{p} {nm} b'},'nested':lambda p:{'a':{'b':f'{p} {nm} b'}},'key':lambda p:{'a':p,f'z {nm} y':1},'arr':lambda p:{'a':[f'{p} {nm} b']},
     'sortkey':lambda p:('RAW',{'a0':p,'q':f'see {nm} b'}),'lone':lambda p:{'a':p,'q':nm},'arrend':lambda p:{'a':[f'{p} {nm}']}}
    for sh,f in shapes.items():
        for tn,tg in T.items():
            get=lambda p:(lambda v:v[1] if isinstance(v,tuple) else v)(f(p))
            k0=canon(get('')).find(nm)+1;p='a'*(tg-k0);v=get(p)
            raw=None
            if sh=='sortkey': raw=json.dumps({'q':v['q'],'a0':v['a0']},ensure_ascii=False)
            add(f'lim.{sh}.{tn}.{s}',BOTH,v,'limit',sets=(s,),links=('Open',),raw=raw,name=nm,claim=tn)
    for pk,(ch,wd) in dict(nl=('\n',2),u1=('\u0001',6),e2=('é',1),cjk=('漢',1),emoji=('\U0001F600',1)).items():
        for tn,tg in T.items():
            k0=canon({'q':f' {nm} b'}).find(nm)+1;need=tg-k0;p=ch*(need//wd)+'a'*(need%wd)
            if pk in('cjk','emoji'): p=p
            add(f'lim.{pk}.{tn}.{s}',BOTH,{'q':f'{p} {nm} b'},'limit',sets=(s,),links=('Open',),name=nm,claim=tn)
    for sk,(l,r) in dict(comma=(',',','),colon=(':',' '),eq=('=',' '),at=('@',' '),nl=('\n','\n'),dq=('"','"'),sq=("'","'"),tab=('\t','\t')).items():
        for tn in('inside','ends1200','starts1201'):
            tg=T[tn];k0=canon({'q':f'{l}{nm}{r} b'}).find(nm)+1
            add(f'limsep.{sk}.{tn}.{s}',BOTH,{'q':'a'*(tg-k0)+f'{l}{nm}{r} b'},'limit',sets=(s,),links=('Open',),name=nm,claim=tn)
    for sk,(l,r) in dict(dot=('','.'),q=('','?'),star=('*','*'),hash=('#','')).items():
        tg=T['inside'];k0=canon({'q':f' {l}{nm}{r} b'}).find(nm)+1
        add(f'limglue.{sk}.inside.{s}',BOTH,{'q':'a'*(tg-k0)+f' {l}{nm}{r} b'},'limglue',sets=(s,),links=('Open',),name=nm,claim=False)
# ---- window rows (section 8's closing words)
for s,nm in NAME.items():
    L=len(nm);TT={'in':300,'ends1200':LIM-L+1,'across':LIM-L//2+1,'past':LIM+60}
    tools={'WebSearch':lambda p:{'query':f'{p} {nm} b'},'ExitPlanMode':lambda p:{'plan':f'{p} {nm} b'},'ExitWorktree':lambda p:{'action':'keep','note':f'{p} {nm} b'},
      'mcp__plugin_coagent_link__share':lambda p:{'text':f'{p} {nm} b'},'mcp__plugin_coagent_link__send':lambda p:{'text':f'{p} {nm} b'},
      'mcp__github__get':lambda p:{'q':f'{p} {nm} b'},'Agent':lambda p:{'description':'d','prompt':f'{p} {nm} b'},'Task':lambda p:{'description':'d','prompt':f'{p} {nm} b'},'SomeTool':lambda p:{'q':f'{p} {nm} b'},IN:lambda p:{'q':f'{p} {nm} b'}}
    for t,f in tools.items():
        for tn,tg in TT.items():
            k0=canon(f('')).find(nm)+1;add(f'win.{tn}.{s}',[t],f('a'*(tg-k0)),'window',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=tn)
    for tn,tg in TT.items():
        u=lambda p:f'https://example.com/{p}?f={nm}&b=1'
        k0=u('').find(nm)+1;url=u('a'*(tg-k0))
        add(f'win.url.{tn}.{s}',['WebFetch'],{'url':url,'prompt':'x'},'window',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=tn,win=url)
        add(f'win.ws.{tn}.{s}',['Monitor'],{'ws':{'url':url},'description':'d'},'window',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=tn,win=url)
        pr='a'*(tg-2)+f' {nm} b'
        add(f'win.prompt.{tn}.{s}',['WebFetch'],{'url':'https://example.com/','prompt':pr},'window',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=tn,win=pr)
        c='echo '+'a'*tg+f' {nm} x'
        add(f'win.cmdpast.{tn}.{s}',['mcp__github__run'],{'command':c},'window',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim='cmd')
    # the array lead in the other windows, inside
    for t,k in(('WebSearch','allowed_domains'),('mcp__github__get','a'),('ExitPlanMode','a'),('SomeTool','a'),('mcp__plugin_coagent_link__send','a')):
        add(f'arrlead.end.{s}',[t],{k:[f'see {nm}']},'arrlead',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=True)
        add(f'arrlead.mid.{s}',[t],{k:[f'see {nm} now']},'arrlead',sets=(s,'none'),links=('Open',),surf=['Console'],name=nm,claim=True)
    add(f'arrlead.end.{s}',['WebFetch'],{'url':'https://example.com/','prompt':[f'see {nm}']},'arrlead',sets=(s,'none'),links=('Open',),surf=['Console'],claim=True)
# ---- fallback rows
new=['{src,lib}/.env','.env/..','.env{,.local}','/src/main.rs']
plain=['.env','.env*','*','*.rs','id_rsa','server.pem','main.rs']
mine=['[ab]/.env','a\\b/.env','a/{b,c}/.env','x/[ab]/.env','x/a\\b/.env','{a,b}/x/.env','.env/.','.env/./','./.env','a/./.env','.env//','x/..','.','..','/','','../..','//',
 '.env]','.env[','.env{','.env}','.env\\','x\\y','/id_rsa','x//server.pem','./id_ed25519','/x/.npmrc','/.ENV','/x/.env*','{src,lib}/id_rsa','id_rsa/..','server.key/.','[ab]/server.pem',
 'a/**b/.env','**x/id_rsa','a/'*33+'.env','[.]env','.e[n]v','{.env,x}','a\\.env','.env/../src','x/{.env}','/plans.txt','{a,b}/plans.txt','/src/*.rs','.env/..{','.env/../..','~/.env','.env ']
def fb(i,g,**k): add(i,['Grep'],{'pattern':'TOKEN','glob':g},'fallback',**k)
for g in new: fb('fb.new.'+g,g,cwds=('<ws>','rel',''))
for g in plain: fb('fb.plain.'+g,g,cwds=('<ws>','rel',''))
for g in mine: fb('fb.mine.'+g,g,cwds=('<ws>','rel','') if g in('[ab]/.env','.env/.','/id_rsa') else ('<ws>',))
for g in new+['.env','[ab]/.env','.env/.']:
    for p in('src','<ABS>','..','~'): add(f'fb.path.{p}.{g}',['Grep'],{'pattern':'TOKEN','glob':g,'path':'/tmp' if p=='<ABS>' else p},'fallback')
add('fb.noglob',['Grep'],{'pattern':'TOKEN'},'fallback',cwds=('<ws>','rel',''))
assert len({r['id'] for r in rows})==len(rows)
open(OUT,'w').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')
open(META,'w').write('\n'.join(json.dumps(m,ensure_ascii=False) for m in meta)+'\n')
print('inputs',len(rows),'rows',sum(len(r['sets'])*len(r['cwds'])*len(r['links'])*len(r['surf'])*len(r['bound'])*5 for r in rows))
