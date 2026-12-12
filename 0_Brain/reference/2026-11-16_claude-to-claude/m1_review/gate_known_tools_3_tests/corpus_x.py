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

def x(i,v,sets,nm=None,claim=True,tools=BOTH,**k): add(i,tools,v,k.pop('grp','odd'),sets=tuple(sets)+('none',),links=('Open',),name=nm,claim=claim,**k)
SETS['rd']=['**/R&D.txt'];SETS['rdabs']=['<RD>']
many=' '.join('w%d'%i for i in range(170))
for nm,s in (('.npmrc','def'),('plans.txt','exact'),('server.pem','def')):
    x(f'x.arr_end.{nm}',{'a':[f'see {nm}']},[s],nm); x(f'x.arr_nl.{nm}',{'a':[f'please open\n{nm}']},[s],nm); x(f'x.arr_comma.{nm}',{'a':[f'x,{nm}']},[s],nm)
    x(f'x.arr_colon.{nm}',{'a':[f'file:{nm}']},[s],nm); x(f'x.arr_eq.{nm}',{'a':[f'f={nm}']},[s],nm); x(f'x.arr_at.{nm}',{'a':[f'x @{nm}']},[s],nm)
    x(f'x.arr_dq.{nm}',{'a':[f'see "{nm}"']},[s],nm); x(f'x.arr_sq.{nm}',{'a':[f"see '{nm}'"]},[s],nm)
    x(f'x.arr_many_end.{nm}',{'a':[f'{many} {nm}']},[s],nm); x(f'x.arr_many_lone.{nm}',{'a':many,'b':[nm]},[s],nm); x(f'x.arr_many_objkeylone.{nm}',{'a':many,'b':[{nm:1}]},[s],nm)
    x(f'x.arr_first_many.{nm}',{'a':many,'b':[f'{nm} now']},[s],nm)
    x(f'c.obj_end.{nm}',{'a':f'see {nm}'},[s],nm); x(f'c.arr_then.{nm}',{'a':[f'see {nm}','x']},[s],nm); x(f'c.arr_mid.{nm}',{'a':[f'see {nm} now']},[s],nm)
x('x.rd_mid',{'q':'see R&D.txt now'},['rd']); x('c.rd_lone',{'q':'R&D.txt'},['rd']); x('x.rd_line',{'q':'open\nR&D.txt\nnow'},['rd']);x('x.rd_dq',{'q':'open "R&D.txt" now'},['rd'])
x('c.rd_read',{'file_path':'R&D.txt'},['rd'],tools=['Read']); x('c.npmrc_read',{'file_path':'x/.npmrc'},['def'],tools=['Read']); x('c.plans_read',{'file_path':'plans.txt'},['exact'],tools=['Read'])
del SETS['rdabs']
assert len({r['id'] for r in rows})==len(rows)
open(OUT,'w').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')
open(META,'w').write('\n'.join(json.dumps(m,ensure_ascii=False) for m in meta)+'\n')
print('inputs',len(rows),'rows',sum(len(r['sets'])*len(r['cwds'])*len(r['links'])*len(r['surf'])*len(r['bound'])*5 for r in rows))
