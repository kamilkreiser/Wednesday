import re,sys,math
V=sys.argv[1]
pages=re.split(r'<page ',open(V+'/bbox.html').read())[1:]
H=[];Vr=[]
def parse(p):
    return [(float(a),float(b),t) for a,b,t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="[\d.]+">([^<]*)<',p)]
def rulers(ws):
    h=[];v=[]
    for x,y,t in ws:
        if t!='0': continue
        same_y=[(x2,t2) for x2,y2,t2 in ws if abs(y2-y)<0.3 and x2>x]
        same_x=[(y2,t2) for x2,y2,t2 in ws if abs(x2-x)<0.3 and y2>y]
        ten=[x2 for x2,t2 in same_y if t2=='10' and abs(x2-x-28.3465)<1.5]
        if ten:
            hund=[x2 for x2,t2 in same_y if t2=='100']
            if hund: h.append(min(hund)-x)
        tenv=[y2 for y2,t2 in same_x if t2=='10' and abs(y2-y-28.3465)<1.5]
        if tenv:
            fifty=[y2 for y2,t2 in same_x if t2=='50']
            if fifty: v.append(min(fifty)-y)
    return h,v
tot_h=tot_v=bad=0; per=[]
for i,p in enumerate(pages,1):
    h,v=rulers(parse(p)); tot_h+=len(h); tot_v+=len(v)
    for s in h:
        if abs(s-283.465)>0.5: bad+=1; print('BAD H p',i,s)
    for s in v:
        if abs(s-141.732)>0.5: bad+=1; print('BAD V p',i,s)
    if h or v: per.append((i,len(h),len(v),[round(s,3) for s in h],[round(s,3) for s in v]))
for r in per: print('page',*r)
print('rulers H',tot_h,'V',tot_v,'bad',bad,'pages with rulers',len(per))
# ppi
exp={480:math.hypot(480,272)/4.3,800:125.0,1024:160.0,1280:math.hypot(1280,800)/10.1}
n=b=0
for l in open(V+'/pdfimages.txt'):
    f=l.split()
    if len(f)>13 and f[2]=='image':
        n+=1; w=int(f[3]); e=exp[w]
        if abs(int(f[12])-e)>1 or abs(int(f[13])-e)>1: b+=1; print('PPI BAD',l)
print('images',n,'ppi bad',b)
# negative control: centred label shift
ws=parse(pages[13]); ws2=[(x+(1.5 if t=='100' else 0),y,t) for x,y,t in ws]
h,v=rulers(ws2); print('NEG shifted 100 label by 1.5pt: H spans',[round(s,3) for s in h],'fail' if any(abs(s-283.465)>0.5 for s in h) else 'PASS?!')
print('NEG 2 per cent too wide image: 125*0.98 =',round(125/1.02,2),'outside 1 ppi:',abs(125/1.02-125)>1)
