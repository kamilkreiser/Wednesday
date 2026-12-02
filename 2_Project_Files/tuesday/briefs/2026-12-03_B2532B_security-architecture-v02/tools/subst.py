import re,sys
src=open(sys.argv[1]).read(); mode=sys.argv[3]; base=sys.argv[4]
def rep(m):
    wf,name=m.group(1),m.group(2)
    p=f'{base}diagrams/{wf}.png'
    img=f'![{wf}. {name}]({p})'+('{width=100%}' if mode=='docx' else '')
    return m.group(0).split('```mermaid')[0]+img+'\n'
out,n=re.subn(r'^#{2,3} (WF-\d\d[ab]?)\. ([^\n]*)\n(?:(?!#)[^\n]*\n)*?```mermaid\n.*?```\n',rep,src,flags=re.S|re.M)
if mode=='pdf': out=re.sub(r'\A---\n.*?\n---\n','',out,flags=re.S)
assert '```mermaid' not in out; print(n,'replaced')
open(sys.argv[2],'w').write(out)
