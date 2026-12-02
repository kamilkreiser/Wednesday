import re,sys,json,html
src=open(sys.argv[1]).read(); out=sys.argv[2]
blocks=re.findall(r'^#{2,3} (WF-\d\d[ab]?)\. ([^\n]*)\n(?:(?!#)[^\n]*\n)*?```mermaid\n(.*?)```',src,re.S|re.M)
print(len(re.findall(r'```mermaid',src)),'mermaid blocks;',len(blocks),'matched')
tpl='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{margin:0;background:#fff;font-family:Calibri,Arial,sans-serif}#t{font:bold 22px Calibri,Arial,sans-serif;color:#1F3864;padding:14px 18px 0 18px}#d{padding:6px 18px 18px 18px;display:inline-block}</style>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script></head><body><div id="w" style="display:inline-block"><div id="t">%s</div><div id="d"><pre class="mermaid">%s</pre></div></div>
<script>mermaid.initialize({startOnLoad:false,theme:'base',securityLevel:'strict',themeVariables:{primaryColor:'#1F3864',primaryTextColor:'#ffffff',primaryBorderColor:'#1F3864',actorBkg:'#1F3864',actorTextColor:'#ffffff',actorBorder:'#1F3864',actorLineColor:'#8EA9DB',signalColor:'#2F5597',signalTextColor:'#1a1a1a',noteBkgColor:'#FFF2CC',noteBorderColor:'#BF9000',labelBoxBkgColor:'#DEEAF6',labelBoxBorderColor:'#2F5597',labelTextColor:'#1F3864',loopTextColor:'#1F3864',activationBkgColor:'#DEEAF6',sequenceNumberColor:'#ffffff',fontFamily:'Calibri, Arial, sans-serif',fontSize:'16px'},sequence:{useMaxWidth:false,mirrorActors:true,actorMargin:60,messageFontSize:15,wrap:false}});
mermaid.run({querySelector:'.mermaid'}).then(()=>{const r=document.getElementById('w').getBoundingClientRect();document.title='SIZE '+Math.ceil(r.width)+'x'+Math.ceil(r.height);}).catch(e=>{document.title='ERR '+e;});</script></body></html>'''
for wf,name,code in blocks:
    open(f'{out}/{wf}.html','w').write(tpl%(html.escape(f'{wf}  {name}'),html.escape(code)))
    print(wf,name)
