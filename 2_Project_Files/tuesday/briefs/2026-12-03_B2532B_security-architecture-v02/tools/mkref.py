import zipfile,sys,re
src,dst=sys.argv[1],sys.argv[2]
zi=zipfile.ZipFile(src); zo=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
rep={'word/header1.xml':[('<w:t>HP AUTHENTICATION SUITE</w:t>','<w:t>DATASEC OXPd SUITE SERVER</w:t>')],
     'word/footer1.xml':[('<w:t xml:space="preserve">Customer technical review | </w:t>','<w:t xml:space="preserve">Internal review draft | </w:t>'),
                         ('<w:t>v1.2  |</w:t>','<w:t>v0.1  |</w:t>'),('<w:t xml:space="preserve">  REF-</w:t>','<w:t xml:space="preserve">  DS-OXPD-SEC-ARCH-</w:t>')]}
for it in zi.infolist():
    if it.filename.startswith('word/media/'): continue
    d=zi.read(it.filename)
    if it.filename in rep:
        s=d.decode()
        for a,b in rep[it.filename]:
            assert s.count(a)==1,(it.filename,a); s=s.replace(a,b)
        d=s.encode()
    if it.filename=='word/_rels/document.xml.rels':
        s=d.decode(); s,n=re.subn(r'<Relationship [^>]*Target="media/[^"]*"\s*/>','',s); print('dropped image rels',n); d=s.encode()
    if it.filename=='docProps/app.xml':
        d=b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Template>Normal</Template><Application>Microsoft Office Word</Application><DocSecurity>0</DocSecurity><LinksUpToDate>false</LinksUpToDate><SharedDoc>false</SharedDoc><HyperlinksChanged>false</HyperlinksChanged><AppVersion>16.0000</AppVersion></Properties>'
    if it.filename in ('docProps/core.xml',):
        s=d.decode(); s=re.sub(r'<dc:(title|subject|creator|description)>[^<]*</dc:\1>','',s); s=re.sub(r'<cp:lastModifiedBy>[^<]*</cp:lastModifiedBy>','',s); s=re.sub(r'<Company>[^<]*</Company>','',s); d=s.encode()
    zo.writestr(it,d)
zo.close()
