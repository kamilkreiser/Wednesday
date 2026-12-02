import zipfile,sys,re,shutil
p=sys.argv[1]; tmp=p+'.tmp'
zi=zipfile.ZipFile(p); zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
def shade(tc,fill,hdr):
    tc=tc.replace('<w:tcPr />',f'<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}" /></w:tcPr>',1)
    if hdr:
        tc=re.sub(r'<w:r>(<w:rPr>)?',lambda m:'<w:r><w:rPr><w:b /><w:color w:val="FFFFFF" /></w:rPr>' if not m.group(1) else '<w:r><w:rPr><w:b /><w:color w:val="FFFFFF" />',tc)
    return tc
def fix_tbl(t):
    t=t.replace('<w:tblStyle w:val="Table" />','<w:tblStyle w:val="TableGrid" />')
    rows=re.split(r'(<w:tr>.*?</w:tr>)',t,flags=re.S); i=0
    for k,r in enumerate(rows):
        if not r.startswith('<w:tr>'): continue
        hdr='<w:tblHeader' in r
        fill='11345F' if hdr else ('F4F7FA' if i%2==0 else 'FFFFFF')
        if not hdr: i+=1
        rows[k]=re.sub(r'<w:tc>.*?</w:tc>',lambda m:shade(m.group(0),fill,hdr),r,flags=re.S)
    return ''.join(rows)
n=0
for it in zi.infolist():
    d=zi.read(it.filename)
    if it.filename=='word/document.xml':
        s=d.decode(); s,n=re.subn(r'<w:tbl>.*?</w:tbl>',lambda m:fix_tbl(m.group(0)),s,flags=re.S); d=s.encode()
    zo.writestr(it,d)
zo.close(); shutil.move(tmp,p); print('tables styled',n)
# set core title, verify app.xml carries no stale counts
z=zipfile.ZipFile(p); zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
for it in z.infolist():
    d=z.read(it.filename)
    if it.filename=='docProps/core.xml':
        s=d.decode(); s=re.sub(r'<dc:title>[^<]*</dc:title>|<dc:title\s*/>','',s)
        s=s.replace('</cp:coreProperties>','<dc:title>Datasec OXPd Suite Server: Security Architecture and Reference Design</dc:title></cp:coreProperties>'); d=s.encode()
    if it.filename=='docProps/app.xml': assert b'<Pages>' not in d
    zo.writestr(it,d)
zo.close(); z.close(); shutil.move(tmp,p); print('core title set')
